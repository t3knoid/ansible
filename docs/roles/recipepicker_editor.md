# 🛠️ Role: `recipepicker_editor`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: Ubuntu](https://img.shields.io/badge/platforms-Ubuntu-orange.svg)

## 📖 Overview
Primes the Recipe Picker editor on Azure Static Web Apps from its Bicep template.

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `Ubuntu` (noble)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `recipepicker_editor_app_name` | `"recipepicker-editor"` | https://<something>.azurestaticapps.net address. Required. |
| `recipepicker_editor_resource_group` | `"rg-{{ recipepicker_editor_app_name }}"` |  |
| `recipepicker_editor_location` | `eastus2` | westeurope, eastasia (the regions main.bicep allows). |
| `recipepicker_editor_site_title` | `Recipe Picker` |  |
| `recipepicker_editor_github_repo` | `t3knoid/recipepicker` | Repository the editor publishes recipes to (owner/name). |
| `recipepicker_editor_github_branch` | `main` | Where recipes and drafts live in that repository. |
| `recipepicker_editor_github_drafts_branch` | `drafts` |  |
| `recipepicker_editor_github_path` | `recipes` |  |
| `recipepicker_editor_public_url` | `""` | up). Empty: the repository's GitHub Pages address (gh api repos/<repo>/pages), as https. |
| `recipepicker_editor_custom_domain` | `""` | it becomes the editor's address. Removing it doesn't detach it: the role only warns. |
| `recipepicker_editor_domain_retries` | `45` | How long to wait for a newly attached domain to become Ready (45 x 20 s = 15 minutes). |
| `recipepicker_editor_domain_delay` | `20` |  |
| `recipepicker_editor_auth_providers` | `github` | is used for the admin invitation. |
| `recipepicker_editor_admin_role` | `admin` | The Static Web Apps role that may edit (RECIPEBOX_ADMIN_ROLE). |
| `recipepicker_editor_admin_invite` | `""` | invitation, with a warning. |
| `recipepicker_editor_infra_repo_url` | `"https://github.com/{{ recipepicker_editor_github_repo }}.git"` | recipepicker_editor_infra_path names a local folder that contains main.bicep. |
| `recipepicker_editor_infra_version` | `main` |  |
| `recipepicker_editor_infra_path` | `""` |  |
| `recipepicker_editor_manage_deploy_identity` | `true` | must match .github/workflows/azure-editor.yml. |
| `recipepicker_editor_deploy_app_name` | `recipebox-deploy` |  |
| `recipepicker_editor_github_environment` | `azure-editor` |  |
| `recipepicker_editor_set_github_variables` | `false` | is started too, so the public site's Admin login link follows. |
| `recipepicker_editor_run_code_deploy` | `true` | With the above on, start the "Deploy editor to Azure" workflow after the deploy. |
| `recipepicker_editor_validate_retries` | `18` | Wait for <editor URL>/login/ to answer after the deploy. |
| `recipepicker_editor_validate_delay` | `10` |  |

## 📦 Vars
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `recipepicker_editor_regions` | `[centralus, eastus2, westus2, westeurope, eastasia]` | Regions that offer Static Web Apps; must match the @allowed list in infra/main.bicep. |
| `recipepicker_editor_providers` | `>-` | The sign-in providers, lower case, empty entries dropped; github when none is given. |
| `recipepicker_editor_provider_name` | `>-` | The first provider as az staticwebapp users names it. |
| `{{ {'github'` | `'GitHub', 'aad': 'AAD'}[recipepicker_editor_providers | first] | default('') }}` |  |
| `recipepicker_editor_domain` | `>-` | The custom domain, lower case, without https://, a path or a final dot. |
| `{{ recipepicker_editor_custom_domain | lower | regex_replace('^https?` | `//', '')` |  |
| `recipepicker_editor_host` | `>-` | doesn't exist. |
| `recipepicker_editor_url` | `>-` |  |
| `{{ 'https` | `//' ~ recipepicker_editor_host if recipepicker_editor_host | length > 0 else '' }}` |  |
| `recipepicker_editor_required_secrets` | `` | Secrets the editor needs, by vault variable name. |
| `recipepicker_editor_github_token` | `"{{ recipepicker_editor_github_token | default('') }}"` |  |
| `recipepicker_editor_bicep_environment` | `>-` | are left out, so main.bicepparam uses its default. |
| `'AZURE_STATIC_WEB_APP'` | `recipepicker_editor_app_name,` |  |
| `'AZURE_LOCATION'` | `recipepicker_editor_location,` |  |
| `'AZURE_DEPLOY_OBJECT_ID'` | `recipepicker_editor_deploy_object_id` |  |
| `recipepicker_editor_app_settings` | `>-` | current one on every run; optional settings that are empty are left out. |
| `'RECIPEBOX_AUTH'` | `'swa',` |  |
| `'RECIPEBOX_GITHUB_REPO'` | `recipepicker_editor_github_repo,` |  |
| `'RECIPEBOX_GITHUB_TOKEN'` | `recipepicker_editor_github_token | default(''),` |  |
| `'RECIPEBOX_BASE_URL'` | `recipepicker_editor_url,` |  |
| `'RECIPEBOX_PUBLIC_URL'` | `recipepicker_editor_effective_public_url | default(''),` |  |
| `'RECIPEBOX_TITLE'` | `recipepicker_editor_site_title,` |  |
| `'RECIPEBOX_AUTH_PROVIDERS'` | `recipepicker_editor_auth_providers,` |  |
| `'RECIPEBOX_ADMIN_ROLE'` | `recipepicker_editor_admin_role,` |  |
| `'RECIPEBOX_GITHUB_BRANCH'` | `recipepicker_editor_github_branch,` |  |
| `'RECIPEBOX_GITHUB_DRAFTS_BRANCH'` | `recipepicker_editor_github_drafts_branch,` |  |
| `'RECIPEBOX_GITHUB_PATH'` | `recipepicker_editor_github_path,` |  |
| `'RECIPEBOX_API_TOKEN'` | `recipepicker_editor_api_token | default('')` |  |
| `recipepicker_editor_identities` | `` | The GitHub Actions code deploy identity, as in infra/prime.sh. |
| `- key` | `deploy` |  |
| `name` | `"{{ recipepicker_editor_deploy_app_name }}"` |  |
| `environment` | `"{{ recipepicker_editor_github_environment }}"` |  |
| `recipepicker_editor_github_environments` | `` |  |
| `recipepicker_editor_deploy_client_id` | `"{{ recipepicker_editor_identity_ids.deploy.client_id | default('') }}"` | Filled in by deploy_identity.yml; empty in check mode for an identity that doesn't exist yet. |
| `recipepicker_editor_deploy_object_id` | `"{{ recipepicker_editor_identity_ids.deploy.object_id | default('') }}"` |  |
| `recipepicker_editor_github_variables` | `` | values aren't set. |
| `AZURE_STATIC_WEB_APP` | `"{{ recipepicker_editor_app_name }}"` |  |
| `AZURE_RESOURCE_GROUP` | `"{{ recipepicker_editor_resource_group }}"` |  |
| `AZURE_TENANT_ID` | `"{{ global_azure_tenant }}"` |  |
| `AZURE_SUBSCRIPTION_ID` | `"{{ global_azure_subscription_id }}"` |  |
| `AZURE_CLIENT_ID` | `"{{ recipepicker_editor_deploy_client_id }}"` |  |
| `RECIPEBOX_EDITOR_URL` | `"{{ recipepicker_editor_url }}"` |  |
| `RECIPEBOX_AUTH_PROVIDERS` | `"{{ recipepicker_editor_auth_providers }}"` |  |

## 📑 Tasks
- Check required settings
- Check the region offers Static Web Apps
- Check the sign-in providers
- Check the custom domain
- List editor secrets missing from vault.yml
- Check the editor's secrets are set
- Find the Azure CLI
- Check the Azure CLI is a Linux install
- Check Bicep is installed for the Azure CLI
- Install Bicep for the Azure CLI
- Login with service principal
- Report service principal login failure
- Select the subscription
- Deploy with a working folder
- Set up the GitHub repository
- Show the GitHub setup to do by hand
- Wait for the editor's login page
- Report the editor's state

## 🔔 Handlers
_No handlers defined._

## 🔗 Dependencies
- `global`

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: recipepicker_editor
```