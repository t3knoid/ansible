# 🛠️ Role: `ad`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: EL | Ubuntu](https://img.shields.io/badge/platforms-EL%20|%20Ubuntu-orange.svg)

## 📖 Overview
Installs the required packages in order for a node to join an active directory domain. Use the user ansible (e.g. -u ansible) when using this role

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `EL` (7, 8)
- Supported on: `Ubuntu` (bionic, focal)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `ad_additional_packages` | `[]` | defaults file for ad |
| `ad_sssd_domain_options` | `` | /etc/sssd/sssd.conf after the join. |
| `- option` | `use_fully_qualified_names` | Log in as "frank" instead of "frank@refol.us" |
| `value` | `"False"` |  |
| `- option` | `fallback_homedir` | Home directories are /home/<user>, not /home/<user>@<domain> |
| `value` | `/home/%u` |  |
| `- option` | `sudo_provider` | whole directory for sudoRole objects (the ldap_sudo_search_base warning). |
| `value` | `none` |  |

## 📦 Vars
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `ad_required_packages` | `` |  |

## 📑 Tasks
- Install required packages
- Update /etc/resolv.conf with domain name
- Update /etc/resolv.conf with DNS servers
- Discover domain
- Show ad_realm_discover_output
- Find configured value
- Display "configured" value
- Display "configured" value
- Join machine to domain
- Show ad_realm_join_output
- Configure the SSSD domain section
- Check whether the sssd user exists
- Set the owner of the SSSD runtime directory
- Recreate the SSSD runtime directory at every boot
- Create the SSSD runtime directory now
- Restart SSSD service
- Enable mkhomedir
- Show ad_mkhomedir_result
- Reboot machine and send a message
- Wait for machine to become reachable
- Check that SSSD is running after the reboot
- Record the SSSD state
- Check that SSSD is online with the domain
- Fail if SSSD is not working

## 🔔 Handlers
_No handlers defined._

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: ad
```