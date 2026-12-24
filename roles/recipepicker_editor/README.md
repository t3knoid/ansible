# recipepicker_editor

> This README follows [docs/ansible.md](https://github.com/t3knoid/recipepicker/blob/main/docs/ansible.md) in the recipepicker repository. Change both together.

The `recipepicker_editor` role in the Ansible repository is the Ansible version of [priming](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#3-prime-azure-and-github) (`infra/prime.sh`) for the [editor on Azure Static Web Apps](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#editor-on-azure-static-web-apps). It creates everything listed in [What priming creates](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#what-priming-creates), and deploys [`infra/main.bicep`](https://github.com/t3knoid/recipepicker/blob/main/infra/main.bicep) through [`infra/main.bicepparam`](https://github.com/t3knoid/recipepicker/blob/main/infra/main.bicepparam), as the scripts do. The difference is where the values come from: role variables and an Ansible Vault file replace `.env.azure`.

> **Keep it in step.** `infra/prime.sh`, `infra/prime.ps1`, this role and [Priming by hand](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#priming-by-hand) must create the same things. When you change one, change the others.

| | Location in the Ansible repository |
| --- | --- |
| Playbook | `playbooks/azure/deploy_recipepicker_editor.yml` |
| Role | `roles/recipepicker_editor/` |
| Settings | `roles/recipepicker_editor/defaults/main/main.yml` |
| Secrets | `roles/recipepicker_editor/defaults/main/vault.yml` (Ansible Vault) |
| Derived values | `roles/recipepicker_editor/vars/main.yml` |

Like the scripts, the role sets up Azure and GitHub only. The **Deploy editor to Azure** workflow in this repository deploys the code. With `recipepicker_editor_set_github_variables` on, the role starts that workflow for you.

## What the role does

The playbook runs on the control node (`hosts: localhost`) without root. Every step is an `az`, `git` or `gh` command. It runs the `global` role first, which supplies the Azure sign-in details.

| Step | What happens | Manual equivalent in deploy.md |
| --- | --- | --- |
| 1. Check settings | Stops if `recipepicker_editor_app_name` is empty, `recipepicker_editor_github_repo` isn't `owner/name`, `recipepicker_editor_github_token` is empty or `CHANGE_ME`, the region isn't one Static Web Apps offers, or a sign-in provider isn't `github` or `aad`. Only a secret's name is reported, never its value. | — |
| 2. Check tools | Requires a Linux Azure CLI. The Windows `az` under `/mnt/` can't read Linux paths, so it's refused. Runs `az bicep install` if Bicep is missing. | Prerequisites |
| 3. Sign in | `az login --service-principal` as the Ansible management service principal, then `az account set` to the configured subscription. | `az login` |
| 4. Get the template | Shallow-clones this repository at `recipepicker_editor_infra_version` into a temporary folder, or uses a local folder you name. | Your checkout |
| 5. Resource group | Creates `rg-<app name>` if it doesn't exist. | [Part B](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#b-create-the-resource-group) |
| 6. Deploy identity | For `recipebox-deploy` (environment `azure-editor`): finds or creates the app registration, its service principal and the `github-azure-editor` federated credential, whose subject is the repository's `sub_claim_prefix` (from `GET /repos/{owner}/{repo}/actions/oidc/customization/sub`) plus `:environment:azure-editor`. Corrects the subject if it changed. | [Part C](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#c-create-the-deploy-identity) |
| 7. Deploy | `az deployment group create --name main --parameters main.bicepparam`, with `AZURE_STATIC_WEB_APP`, `AZURE_LOCATION` and `AZURE_DEPLOY_OBJECT_ID` in its environment. In check mode it runs `what-if` instead. | [Part D](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#d-create-the-static-web-app) |
| 7a. Custom domain | Only when `recipepicker_editor_custom_domain` is set. If the domain isn't attached and **Ready** yet, checks that it's a CNAME for the default host name, and fails with the record to add if not (before step 5 when the app already exists, so nothing changes). Then `az staticwebapp hostname set --no-wait`, and polls `az staticwebapp hostname show` until **Ready** (up to 15 minutes; on timeout it carries on with the default address and warns). Warns about attached domains that aren't set, without detaching them. | [Using your own domain](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#using-your-own-domain-for-the-editor) |
| 8. App settings | Replaces the Static Web App's settings with the list in [What priming creates](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#what-priming-creates), through `az rest --method put` with the body in a temporary file (mode 600) that is deleted afterwards. The task output is hidden. | [Part E](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#e-set-the-app-settings) |
| 9. Admin invitation | If `recipepicker_editor_admin_invite` doesn't hold the admin role yet (`az staticwebapp users list`), runs `az staticwebapp users invite` for 168 hours, for the editor's address (the custom domain once it's ready), and prints the link. The user lookup matches `userDetails` or `displayName`: for GitHub users, the name is in `displayName`. | [Part F](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#f-invite-yourself-as-admin) |
| 10. Clean up | Deletes the temporary folder, even when a step failed. | — |
| 11. GitHub | With `gh`: creates the `azure-editor` environment if it's missing, limited to `main`, then sets the Actions variables and starts **Deploy editor to Azure**. If `RECIPEBOX_EDITOR_URL` changed, it also starts **Publish recipes** (`pages.yml`). An existing environment is left alone. Without `gh`, or in check mode, it prints what to set. | [Parts G, H and I](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#g-create-the-github-environment) |
| 12. Check | Polls `<editor URL>/login/` until it answers 200. | [Step 4](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#4-use-it) |

The GitHub token ([step 1](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#1-create-a-github-token-for-the-editor)) stays a manual step: create it, then put it in the vault file.

## Running it

From the root of the Ansible repository:

```bash
ansible-playbook playbooks/azure/deploy_recipepicker_editor.yml --check   # preview with what-if
ansible-playbook -k playbooks/azure/deploy_recipepicker_editor.yml           # deploy
```

The preview only runs `what-if` when the resource group exists. On a first run it reports that the group would be created and skips the rest of the preview.

After the first deploy, open the invitation link the role printed, signed in as the invited user. Then run **Deploy editor to Azure** if the role didn't start it, and **Publish recipes**. Until the code has been deployed, the check in step 12 fails. The role then reports this and doesn't treat it as an error.

## Prerequisites

* A Linux Azure CLI on the control node. If you don't have one, install it with `playbooks/azure/deploy_azure_cli.yml` (the `azure_cli_setup` role).
* The `global` role's Azure settings for the management service principal: `global_azure_sp_client_id`, `global_azure_sp_secret`, `global_azure_tenant` and `global_azure_subscription_id`.
* Permissions for that service principal, in place of "Owner of the subscription or resource group" in deploy.md:
  * **Owner** on the subscription, or on a resource group you created, because `main.bicep` creates a role assignment.
  * Rights in Microsoft Entra ID to create app registrations, if `recipepicker_editor_manage_deploy_identity` is on. The service principal becomes the owner of the app it creates, so it can change it later. An app registered by hand under the same name can only be changed by the role if you add the service principal as an owner.
* `gh` signed in with admin rights on the repository, only if `recipepicker_editor_set_github_variables` is on.

The role signs the control node's Azure CLI in as the service principal. Afterwards, `az` commands you run by hand on that machine act as the service principal until you run `az login` again.

## Variables

| Variable | Default | Purpose | deploy.md equivalent |
| --- | --- | --- | --- |
| `recipepicker_editor_app_name` | `""` (required) | Static Web App name. | `AZURE_STATIC_WEB_APP` |
| `recipepicker_editor_resource_group` | `rg-<app name>` | Resource group to deploy into, created if it's missing. | `AZURE_RESOURCE_GROUP` |
| `recipepicker_editor_location` | `eastus2` | One of `centralus`, `eastus2`, `westus2`, `westeurope`, `eastasia`. | `AZURE_LOCATION` |
| `recipepicker_editor_github_repo` | `t3knoid/recipepicker` | Repository (`owner/name`) the editor reads and publishes to. Also used for the federated credential and the Actions variables. | `RECIPEBOX_GITHUB_REPO` |
| `recipepicker_editor_site_title` | `Recipe Picker` | Site name shown by the editor. | `RECIPEBOX_TITLE` |
| `recipepicker_editor_auth_providers` | `github` | Sign-in providers: `github`, `aad`, or both. | `RECIPEBOX_AUTH_PROVIDERS` |
| `recipepicker_editor_admin_role` | `admin` | Role that may edit. | `RECIPEBOX_ADMIN_ROLE` |
| `recipepicker_editor_admin_invite` | `""` | Who to invite: a GitHub user name, or an email address for `aad`. Set it explicitly: the role signs in as a service principal, so it can't look you up. Empty skips the invitation, with a warning. | `AZURE_ADMIN_INVITE` |
| `recipepicker_editor_public_url` | `""` | The public site, where visitors who aren't signed in as admin are sent. Empty: the repository's GitHub Pages `html_url` (`gh api repos/<repo>/pages`), changed to `https://`. If neither is available, warn. | `RECIPEBOX_PUBLIC_URL` |
| `recipepicker_editor_custom_domain` | `""` | The editor's own domain, such as `edit.recipepicker.example.com`. A subdomain, validated by CNAME. | `AZURE_CUSTOM_DOMAIN` |
| `recipepicker_editor_github_branch`, `_drafts_branch`, `_path` | `main`, `drafts`, `recipes` | Where recipes and drafts live in the repository. | `RECIPEBOX_GITHUB_BRANCH`, `RECIPEBOX_GITHUB_DRAFTS_BRANCH`, `RECIPEBOX_GITHUB_PATH` |
| `recipepicker_editor_infra_repo_url` | `https://github.com/<github_repo>.git` | Where the role clones `infra/` from. | Your checkout |
| `recipepicker_editor_infra_version` | `main` | Branch, tag or commit to clone. Pin one to make deploys repeatable. | — |
| `recipepicker_editor_infra_path` | `""` | A local folder with `main.bicep` and `main.bicepparam`. When set, nothing is cloned. | `infra/` |
| `recipepicker_editor_manage_deploy_identity` | `true` | Create and maintain the deploy identity. When off, set it up as in [part C](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#c-create-the-deploy-identity). | Part C |
| `recipepicker_editor_deploy_app_name` | `recipebox-deploy` | Display name of the deploy identity's app registration. | `AZURE_DEPLOY_APP_NAME` |
| `recipepicker_editor_set_github_variables` | `false` | Set up the repository with `gh` (step 11). When off, what to set is printed. | Parts G and H |
| `recipepicker_editor_run_code_deploy` | `true` | With the above on, start **Deploy editor to Azure** afterwards. | Part I |
| `recipepicker_editor_validate_retries`, `_delay` | `18`, `10` | How often, and how many seconds apart, step 12 polls the editor. | — |

### Secrets (vault.yml)

> **Ansible Vault is not an Azure service.** `vault.yml` is a local file in the Ansible repository, encrypted with a password. The role decrypts it on the control node and sends the values to Azure as the Static Web App's app settings.

```bash
ansible-vault edit roles/recipepicker_editor/defaults/main/vault.yml
```

| Variable | Required | App setting | How to make it |
| --- | --- | --- | --- |
| `recipepicker_editor_github_token` | Always | `RECIPEBOX_GITHUB_TOKEN` | Fine-grained token with *Contents: Read and write* on the repository only. See [step 1](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#1-create-a-github-token-for-the-editor). |
| `recipepicker_editor_api_token` | No | `RECIPEBOX_API_TOKEN` | `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Without it, the hosted REST API is read-only. |

**The vault file is the source of truth.** Like the scripts, the role replaces the whole settings list on every run, so a value changed only in the portal is overwritten by the next run. To change the token, edit the vault file and rerun the playbook.

### Derived values (vars/main.yml)

| Variable | Value |
| --- | --- |
| `recipepicker_editor_url` | `https://<custom domain>` once that's ready, otherwise `https://<default hostname>`, read with `az staticwebapp show` after the deploy. Becomes `RECIPEBOX_BASE_URL`, `RECIPEBOX_EDITOR_URL` and the address step 12 polls. |
| `recipepicker_editor_bicep_environment` | `AZURE_STATIC_WEB_APP`, `AZURE_LOCATION` and `AZURE_DEPLOY_OBJECT_ID`: what `main.bicepparam` reads. |
| `recipepicker_editor_app_settings` | The settings in [What priming creates](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#what-priming-creates). Empty optional values are left out. |
| `recipepicker_editor_github_variables` | `AZURE_STATIC_WEB_APP`, `AZURE_RESOURCE_GROUP`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_CLIENT_ID`, `RECIPEBOX_EDITOR_URL` and `RECIPEBOX_AUTH_PROVIDERS`. Empty values aren't set. |

## Differences from the scripts

* **The invitee isn't looked up.** `prime.sh` uses your `gh` user name when `AZURE_ADMIN_INVITE` is empty. The role signs in as a service principal, so set `recipepicker_editor_admin_invite`.
* **Who signs in.** The management service principal deploys, not your user account.

## Troubleshooting

| Message | Fix |
| --- | --- |
| `Set recipepicker_editor_app_name ...` | Set the app name and an `owner/name` repository. |
| `Set recipepicker_editor_github_token with ansible-vault edit ...` | The token is empty or `CHANGE_ME` in `vault.yml`. |
| `az is the Windows Azure CLI` | Install the Linux CLI with `playbooks/azure/deploy_azure_cli.yml`. |
| `az login failed` | Check the `global_azure_sp_*` settings. The client secret may have expired. |
| `Creating resource group ... failed` | Give the service principal Owner on the subscription, or create the group and grant Owner on it. |
| `gh: ... HTTP 403` or `404` while creating the environment | `gh` isn't signed in with admin rights on the repository. Run `gh auth login`, or turn off `recipepicker_editor_set_github_variables`. |
| The editor didn't answer 200 | If the code was never deployed, run **Deploy editor to Azure**. Otherwise see [Troubleshooting](https://github.com/t3knoid/recipepicker/blob/main/docs/deploy.md#troubleshooting). |
