# 🛠️ Role: `entra_id_oauth2`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: Debian | Ubuntu](https://img.shields.io/badge/platforms-Debian%20|%20Ubuntu-orange.svg)

## 📖 Overview
Configures entra_id settings for oAuth2-enabled sites.

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `Debian` (buster, bullseye)
- Supported on: `Ubuntu` (focal, jammy)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `entra_id_oauth2_secret_expiry_offset_days` | `90` | Number of days to add to current date for secret expiry |
| `entra_id_oauth2_force_secret_rotation` | `false` | Delete all existing app credentials and generate a replacement when enabled. |
| `entra_id_oauth2_sp_secret_warn_days` | `30` | expires within this many days. 0 disables the check. |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Calculate secret expiry offset from today
- Login with service principal
- Report service principal login failure
- Read the Ansible management app's credential metadata
- Warn when the Ansible management app's secret expires soon
- Register Entra ID application for each site
- Build updated list with secrets
- Append each site with injected secret

## 🔔 Handlers
_No handlers defined._

## 🔗 Dependencies
- `global`

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: entra_id_oauth2
```