# 🛠️ Role: `cloudflare_dns`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.15](https://img.shields.io/badge/ansible-%3E%3D%202.15-green.svg)
![Platforms: Ubuntu](https://img.shields.io/badge/platforms-Ubuntu-orange.svg)

## 📖 Overview
Manages public Cloudflare CNAME records for reverse proxy sites. Record names come from rproxy_setup_sites server_name values. Runs against the Cloudflare API from the controller.

## 📋 Requirements
- Minimum Ansible version: `2.15`
- Supported on: `Ubuntu` (all)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `cloudflare_dns_api_token` | `"{{ global_cloudflare_api_token | default('') }}"` | Store it as global_cloudflare_api_token in roles/global/defaults/main/vault.yml. |
| `cloudflare_dns_api_url` | `https://api.cloudflare.com/client/v4` |  |
| `cloudflare_dns_zone` | `refol.us` |  |
| `cloudflare_dns_target` | `"{{ cloudflare_dns_zone }}"` | Every managed record is a CNAME to this name. |
| `cloudflare_dns_proxied` | `true` | accepts Cloudflare and LAN addresses, so DNS-only records would get 403s. |
| `cloudflare_dns_ttl` | `1` | 1 means "automatic" in Cloudflare (required for proxied records). |
| `cloudflare_dns_allow_update` | `false` | cloudflare_dns_target. Records of other types are never replaced. |
| `cloudflare_dns_sites` | `>-` | "cloudflare: false". |
| `cloudflare_dns_names` | `>-` |  |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Add Cloudflare CNAME records

## 🔔 Handlers
_No handlers defined._

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: cloudflare_dns
```