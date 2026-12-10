# Manage The Ansible Entra ID Management App

This runbook explains the Entra ID app registration that Ansible signs in as. That app creates and maintains the app registrations of the homelab web services. The runbook covers how the app is used, where its credentials are stored, how to renew its client secret, and how to recover when it stops working.

## Scope

This runbook covers:

- The management app's credentials in `roles/global/defaults/main/vault.yml`
- How the `entra_id_oauth2` role uses the management app to manage per-site app registrations
- Renewing, verifying, and recreating the management app

It does not cover adding Entra ID sign-in to a new web service. For that, see [Adding Entra ID OAuth2 Support for a Web Service](adding-entra-id-oauth2-support-for-a-web-service.md).

## Background

There are two kinds of app registrations in Entra ID:

| App | Created by | Credentials stored in | Used for |
| --- | --- | --- | --- |
| Management app (named `ansible` in Entra ID) | An administrator, by hand | Global vault: `global_azure_sp_client_id`, `global_azure_sp_secret` | Ansible signs in as this app to manage the site apps |
| Site apps (one per `server_name`, such as `code.refol.us`) | The `entra_id_oauth2` role, signed in as the management app | Injected into `rproxy_setup_sites` during the play; written to the service's OAuth2 or OIDC configuration | Users sign in to that web service |

The management app is the only credential that a person must maintain. Ansible creates the site apps and their secrets, renews expired site secrets, and removes the expired ones. **The management app's secret is not renewed automatically.** When it expires, Ansible cannot sign in to renew it, so an administrator must do it.

### Global Vault Variables

All of these are defined in `roles/global/defaults/main/vault.yml`:

| Variable | Contents |
| --- | --- |
| `global_azure_tenant` | Directory (tenant) ID. Also used by Grafana, Semaphore UI, and oauth2-proxy to build their sign-in URLs. |
| `global_azure_subscription_id` | Subscription ID passed to the `azure.azcollection` modules |
| `global_azure_sp_client_id` | The management app's Application (client) ID |
| `global_azure_sp_secret` | The **value** of the management app's client secret, not its secret ID |

Edit them with:

```bash
ansible-vault edit roles/global/defaults/main/vault.yml
```

The repository is public. Keep these values only in the encrypted vault. Do not put them in inventory files, commit messages, or pasted logs.

### What The Role Does With The Management App

The `entra_id_oauth2` role runs on the Ansible controller (`delegate_to: localhost`). It does the following:

1. Signs in with `az login --service-principal` using the management app's credentials. The session is cached under `~/.azure` on the controller.
2. Checks when the management app's own secret expires. It warns if that is within `entra_id_oauth2_sp_secret_warn_days` days (default 30).
3. For each site in `rproxy_setup_sites`:
   1. Finds the site app by display name (`server_name`) and creates it if it is missing. The identifier URI is `api://<server_name>`.
   2. Sets the app's redirect URI to `app_redirect_url`, or to `oauth2_callback_url` if `app_redirect_url` is not set.
   3. Deletes the site app's expired client secrets. When `entra_id_oauth2_force_secret_rotation: true`, it deletes all of them.
   4. Creates a new client secret if no unexpired secret remains, or if rotation is forced. The new secret is valid for `entra_id_oauth2_secret_expiry_offset_days` days (default 90).
   5. Returns the site's client ID and effective secret in `entra_id_oauth2_updated_sites` for the service roles that follow.

A site is processed when `use_oauth2` is true or `use_entra_id_oidc` is true. A site that does not set `use_oauth2` at all counts as true.

These playbooks call the role:

| Playbook | Consumer |
| --- | --- |
| `playbooks/oauth2_proxy/deploy_oauth2_proxy.yml` | oauth2-proxy in front of the reverse proxy sites |
| `playbooks/grafana/deploy_grafana.yml` | Grafana Entra ID sign-in |
| `playbooks/semaphoreui/deploy_semaphoreui.yml` | Semaphore UI OIDC sign-in |
| `playbooks/azure/entra_id_for_oauth2.yml` | Registers the site apps without deploying a service |

### Required Permissions

The management app uses Microsoft Graph application permissions, granted with admin consent:

| Permission | Why |
| --- | --- |
| `Application.ReadWrite.All` | Find, create, and update the site apps, and manage their client secrets. Also lets the expiry check read the management app's own secrets. |

`Application.ReadWrite.OwnedBy` is a narrower alternative. It covers only the apps that the management app owns. Apps that it creates are owned by it automatically, but site apps created by hand are not. With this permission, the expiry check also needs the management app to be an owner of its own registration.

## Prerequisites

- The Azure CLI is installed on the controller (`azure_cli_setup` role, or `playbooks/azure/deploy_azure_cli.yml`).
- An Entra ID account with the **Application Administrator** or **Cloud Application Administrator** role, to manage the management app. Granting admin consent for Graph permissions requires **Privileged Role Administrator** or **Global Administrator**.
- The vault password for `ansible-vault`. `ansible.cfg` reads it from `~/.vault_pass.txt`.

## 1) Renew The Management App's Client Secret

Renew the secret when a play prints the 30-day warning, or when a play fails with `AADSTS7000222` (secret expired).

Sign in as yourself, not as the management app:

```bash
az login --tenant <tenant_id>
```

List the management app's current secrets and note the `keyId` of the one you are replacing:

```bash
az ad app credential list --id <management_app_client_id> \
  --query "[].{keyId:keyId,hint:hint,displayName:displayName,end:endDateTime}" -o table
```

Create a new secret. `--append` keeps the existing secrets, so nothing breaks before the vault is updated:

```bash
az ad app credential reset --id <management_app_client_id> --append \
  --display-name "ansible management $(date +%F)" \
  --end-date "$(date -u -d '+1 year' +%F)" \
  --query password -o tsv
```

The command prints the secret value once. It cannot be retrieved later.

Put the value in the vault as `global_azure_sp_secret`:

```bash
ansible-vault edit roles/global/defaults/main/vault.yml
```

Then complete step 2 to verify the new secret. After it passes, delete the old secret:

```bash
az ad app credential delete --id <management_app_client_id> --key-id <old_key_id>
```

Notes:

- Choose an expiry that matches how often you want to do this. The play warns 30 days ahead; change the lead time with `entra_id_oauth2_sp_secret_warn_days`.
- Expired secrets do not work, but delete them anyway so that only one secret remains. The play's expiry check identifies the secret in use by its `hint` (the first three characters of the value). If no hint matches, it falls back to the latest expiry of all secrets.
- Do not paste the secret, or `-vvv` output from the login task, into tickets or chats. If it leaks, create a new secret and delete the leaked one.

## 2) Verify The Management App

Sign in as the management app. `read -rs` keeps the secret out of the shell history and the screen:

```bash
read -rsp "Management app secret: " AZ_SECRET; echo
az login --service-principal \
  --username <management_app_client_id> \
  --password "$AZ_SECRET" \
  --tenant <tenant_id> --allow-no-subscriptions
unset AZ_SECRET
```

Confirm that it can read app registrations, including its own secrets (the expiry check needs this):

```bash
az ad app list --display-name <an_existing_site_name> --query "[].appId" -o tsv
az ad app credential list --id <management_app_client_id> --query "[].endDateTime" -o tsv
```

Sign back out, and back in as yourself if you need to:

```bash
az logout
```

Then run a play that uses the role, for example:

```bash
ansible-playbook -i inventory/<inventory_name>/inventory.ini playbooks/azure/entra_id_for_oauth2.yml -u ansible
```

Behavior checks:

- `Login with service principal` succeeds.
- `Warn when the Ansible management app's secret expires soon` is skipped. It runs, and prints a warning, only when the secret is close to expiring or the check cannot read the credentials.
- Each site reports its app as found or created, without errors.

## 3) Recreate The Management App

Use this only when the management app was deleted, or when you are setting up a new tenant. Sign in as an administrator first (`az login --tenant <tenant_id>`).

Create the app and its service principal:

```bash
APP_ID=$(az ad app create --display-name ansible --sign-in-audience AzureADMyOrg --query appId -o tsv)
az ad sp create --id "$APP_ID"
```

Grant `Application.ReadWrite.All` on Microsoft Graph, then grant admin consent:

```bash
az ad app permission add --id "$APP_ID" \
  --api 00000003-0000-0000-c000-000000000000 \
  --api-permissions 1bfefb4e-e0b5-418b-a88f-73c46d2cc8e9=Role
az ad app permission admin-consent --id "$APP_ID"
```

The first ID is Microsoft Graph. The second is the `Application.ReadWrite.All` application permission. Confirm the permission name under **API permissions** in the Entra admin center before consenting.

Create the secret as in step 1, store both values in the vault, and verify as in step 2:

- `global_azure_sp_client_id`: `$APP_ID`
- `global_azure_sp_secret`: the secret value

Notes:

- Existing site apps keep working, because their own secrets are separate. With `Application.ReadWrite.All`, the new management app can manage them immediately. With `Application.ReadWrite.OwnedBy`, add it as an owner of each existing site app first.
- If you use `Application.ReadWrite.OwnedBy`, also make the management app an owner of itself so the expiry check works:

  ```bash
  SP_ID=$(az ad sp show --id "$APP_ID" --query id -o tsv)
  az ad app owner add --id "$APP_ID" --owner-object-id "$SP_ID"
  ```

## Troubleshooting

The role reports Azure's error text with the secret masked, so you do not need to turn off `no_log` to debug.

| Message | Cause | Fix |
| --- | --- | --- |
| `AADSTS7000222` / "client secret ... has expired" | The management app's secret expired | Step 1 |
| `AADSTS7000215` / "not a valid secret" | `global_azure_sp_secret` holds the secret ID, not the value, or a value from another app | Step 1; store the value that the reset command printed |
| `AADSTS700016` / "application ... was not found" | `global_azure_sp_client_id` or `global_azure_tenant` is wrong, or the app was deleted | Check the IDs in the vault; otherwise step 3 |
| "could not check when global_azure_sp_secret expires" | The management app cannot read its own credentials | Grant `Application.ReadWrite.All`, or make the app an owner of itself (step 3 notes) |
| `Insufficient privileges` when looking up or creating a site app | Missing Graph permission or admin consent | Check **API permissions** on the management app and grant admin consent |
| `Generating a client secret for <site> failed` | Graph propagation delay, or missing permission on that site app | Rerun; the task already retries 8 times. With `OwnedBy`, make the management app an owner of that site app |

To see the full module output for a failure, rerun the play with `-vvv`. That output can include secrets: do not paste it anywhere.
