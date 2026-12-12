# Installing code-server on an Ansible Control Node

This guide deploys code-server to an Ansible control node and makes it reachable over HTTPS, behind Microsoft Entra ID sign-in. The examples use `ansible-1`, which serves `https://code.refol.us` in `inventory/ansible`.

The host must already be a control node. If it is not, set it up first.

👉 See: [Setting Up an Ansible Control Node](setting-up-an-ansible-control-node.md)

Run every command from a control node that has this repository checked out and can reach the target, the DNS servers, the certificate host, and the reverse proxies:

```bash
cd ~/ansible
git pull origin main
source /opt/python_3.12/bin/activate
INV=inventory/ansible/inventory.ini
HOST=ansible-1
DOMAIN=code.refol.us
```

Change `HOST` and `DOMAIN` for a different host or hostname.

## 1. Add the Host to the code-server Groups

In `inventory/ansible/inventory.ini`, add the host to `[code_server]` and `[entra_id]`:

```ini
[code_server]
ansible-1

[entra_id]
ansible-1
```

`[code_server]` selects the hosts for `playbooks/deploy_code_server.yml`. The OAuth2 Proxy playbook reads its site definitions from the hosts in `[entra_id]`.

Check the result:

```bash
ansible-inventory -i "$INV" --graph code_server
ansible-inventory -i "$INV" --graph entra_id
```

## 2. Set code-server and Proxy Variables

Put service settings in `inventory/ansible/group_vars/code_server/main.yml` or in a host vars file. The existing file is a working example.

> **Security:** Require Entra ID sign-in, through OAuth2 Proxy, for any code-server that can be reached from anywhere other than the host itself. Never publish code-server without authentication. Keep the OAuth2 client secret and cookie secret in Ansible Vault.

Set `code_server_user` and `code_server_password`. The existing group vars set `code_server_auth_mode: "none"`, because the external reverse proxy enforces OAuth2. Use `none` only when the proxy enforces sign-in and the network stops clients from reaching the code-server host directly. Otherwise, keep code-server's password login as a second layer.

On the code-server host, code-server listens on `127.0.0.1:8080`, and a local Nginx frontend on port `8000` proxies to it. The external reverse proxy must therefore point at the host's address on port `8000`. Never expose port `8080`.

Add a reverse-proxy site for the hostname. Copy a neighboring site and adjust its hostname, backend, access policy, and authentication settings. The `ansible-1` site looks like this, with secrets taken from the vault:

```yaml
rproxy_setup_sites:
  - server_name: code.refol.us
    port: 8000
    proxy_pass: "http://{{ global_ip_addresses['ansible-1'] }}"
    allow_list:
      - 192.168.0.0/24
    restricted: false
    use_oauth2: true
    use_entra_id_oidc: true
    oauth2_provider: "entra-id"
    oauth2_scope: "openid profile email"
    oauth2_callback_url: "https://code.refol.us/oauth2/callback"
    oauth2_cookie_secret: "{{ vault_code_server_oauth2_cookie_secret }}"
```

The OAuth2 Proxy playbook creates or looks up the Entra ID application and creates its client secret. Set up the Azure service principal credentials and permissions it needs, following the repository's vault conventions. Do not copy client secrets or cookie secrets from another inventory.

## 3. Deploy code-server

Check the syntax, then deploy to the host:

```bash
ansible-playbook -i "$INV" playbooks/deploy_code_server.yml --limit "$HOST" --syntax-check
ansible-playbook -i "$INV" playbooks/deploy_code_server.yml --limit "$HOST"
```

This installs code-server and its local Nginx frontend. It does not configure the external reverse proxies, enforce Entra ID sign-in, publish DNS records, or get a trusted certificate. The next section does those.

## 4. Configure DNS, Certificates, and the External Proxy

For `https://code.refol.us` to work, all of the following must be in place.

1. **Public DNS.** The hostname resolves to the public address of the external reverse proxy. Set this at the authoritative DNS provider. A Pi-hole record only affects clients that use Pi-hole, and does not publish anything publicly.

2. **Optional Pi-hole record.** If internal clients need one, add a `pihole_cname_entries` item that points the hostname at the reverse proxy. `ansible-1` uses `code.refol.us` → `rproxy-0.refol.us`, set in `inventory/ansible/inventory.ini`.

3. **Certificates.** Generate and stage them:

   ```bash
   ansible-playbook -i "$INV" playbooks/certs/generate_certs.yml
   ansible-playbook -i "$INV" playbooks/certs/stage_certs.yml
   ```

   Both playbooks collect `rproxy_setup_sites` from every host in the inventory given with `-i`, remove duplicate `server_name` entries, and print the resulting list. No other variables are needed.

   **Scope:** These playbooks act on every site in the inventory, not only `$DOMAIN`. Check the printed list before you continue. The certificate role runs Certbot with `--force-renewal` for each site, so avoid repeated production runs. Make sure DNS and the ACME challenge path are ready, and set `certs_email` to an address someone reads. To test against Let's Encrypt staging, set `certs_staging: true` on the certificate hosts. Staging certificates are not trusted by browsers, so remove the setting and generate production certificates before going live.

4. **Entra ID OAuth2 Proxy:**

   ```bash
   ansible-playbook -i "$INV" playbooks/oauth2_proxy/deploy_oauth2_proxy.yml --syntax-check
   ansible-playbook -i "$INV" playbooks/oauth2_proxy/deploy_oauth2_proxy.yml
   ```

   This playbook collects the site definitions from every host in `[entra_id]`, registers or looks up their Entra ID applications, and configures OAuth2 Proxy on the host in `[oauth2_proxy]`. It covers the whole inventory. Do not use `--limit`, because the generated configuration would then leave out other sites. Review all the affected sites before running it.

5. **External reverse proxies:**

   ```bash
   ansible-playbook -i "$INV" playbooks/rproxy/config_rproxy.yml --syntax-check
   ansible-playbook -i "$INV" playbooks/rproxy/config_rproxy.yml
   ```

   This playbook collects `rproxy_setup_sites` from the inventory and configures each host in `[rproxy]`. If no certificate is staged, the role creates a self-signed one, which browsers do not trust. Make sure the real certificate is in place before you call the site ready.

## 5. Verify

Check DNS from an internal client and, if the site is public, from an outside network. Then check HTTPS:

```bash
dig +short "$DOMAIN"
curl -I "https://$DOMAIN"
```

Expect a redirect to Entra ID sign-in. Check that:

- the certificate is trusted and issued for the hostname
- a request without sign-in is redirected and cannot reach code-server
- you can sign in and reach code-server

## Checklist

- The host is a control node, and is in `[code_server]` and `[entra_id]`.
- `code_server_user`, the authentication mode, and all secrets are set, with the secrets in the vault.
- A reverse-proxy site points at the host on port `8000` and has a deliberate access policy.
- Public DNS, any Pi-hole record, and a trusted staged certificate all lead to the external reverse proxy.
- The syntax checks, the deployment, and the final HTTPS sign-in all succeed.
