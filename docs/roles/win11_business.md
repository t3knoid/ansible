# 🛠️ Role: `win11_business`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: Ubuntu | Debian](https://img.shields.io/badge/platforms-Ubuntu%20|%20Debian-orange.svg)

## 📖 Overview
Creates a Windows 11 Business VM in Proxmox and prepares it for template conversion.

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `Ubuntu` (jammy, noble)
- Supported on: `Debian` (bullseye, bookworm)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `win11_business_template_os` | `"win_11_business"` |  |
| `win11_business_template` | `"{{ template[win11_business_template_os] }}"` |  |
| `win11_business_template_name` | `"{{ win11_business_template.name }}"` |  |
| `win11_business_template_vmid` | `"{{ win11_business_template.vmid }}"` |  |
| `win11_business_template_memory_mb` | `"{{ win11_business_template.memory_mb }}"` |  |
| `win11_business_template_cores` | `"{{ win11_business_template.cores | default(2, true) }}"` |  |
| `win11_business_template_sockets` | `"{{ win11_business_template.sockets | default(1, true) }}"` |  |
| `win11_business_template_disk_size_gb` | `"{{ win11_business_template.disk_size_gb }}"` |  |
| `win11_business_template_storage` | `"{{ win11_business_template.storage }}"` |  |
| `win11_business_template_iso_storage` | `"{{ win11_business_template.iso_storage | default('local', true) }}"` | Proxmox storage holding the Windows, VirtIO and autounattend ISOs (needs the "iso" content type). |
| `win11_business_template_network_device` | `"{{ win11_business_template.network_device }}"` |  |
| `win11_business_template_scsi_controller_model` | `"{{ win11_business_template.scsi_controller_model }}"` |  |
| `win11_business_template_cpu_type` | `"{{ win11_business_template.cpu_type }}"` |  |
| `win11_business_template_agent_enabled` | `"{{ win11_business_template.agent_enabled | default(true, true) }}"` |  |
| `win11_business_template_proxmox_node` | `"{{ win11_business_template.proxmox_node }}"` |  |
| `win11_business_template_ostype` | `"{{ win11_business_template.ostype | default('win11', true) }}"` |  |
| `win11_business_template_machine_type` | `"{{ win11_business_template.machine_type | default('q35', true) }}"` | q35 is required for the TPM and recommended for Windows 11 guests. |
| `win11_business_template_iso_file` | `"{{ global_os[win11_business_template_os].iso }}"` |  |
| `win11_business_template_virtio_iso_file` | `"{{ win11_business_template.virtio_iso | default('') }}"` | virtio-scsi disk. |
| `win11_business_template_virtio_drivers` | `` | Drivers loaded from the VirtIO ISO during Windows Setup, and added to the installed OS. |
| `win11_business_template_virtio_os_folder` | `w11` | Folder name for the Windows release in the VirtIO ISO (<driver>\<folder>\amd64). |
| `win11_business_template_virtio_drive_letters` | `[D, E, F, G]` | letter is listed. Setup skips paths that don't exist. |
| `win11_business_template_use_autounattend` | `true` |  |
| `win11_business_template_autounattend_template` | `autounattend.xml.j2` |  |
| `win11_business_template_ansible_user` | `"{{ global_vm_template_user }}"` | Shared for convenience and simplicity. |
| `win11_business_template_ansible_password` | `"{{ global_vm_template_user_password }}"` |  |
| `win11_business_template_autounattend_admin_password` | `"{{ win11_business_template_ansible_password }}"` | Password for the built-in Administrator account, which stays disabled on Windows 11. |
| `win11_business_template_autounattend_product_key` | `""` |  |
| `win11_business_template_autounattend_computer_name` | `"{{ inventory_hostname }}"` | Clones get a random name from the sysprep answer file until provisioning sets theirs. |
| `win11_business_template_autounattend_timezone` | `"{{ global_windows_timezone | default('') }}"` | set it directly to use a zone that isn't in the map. |
| `win11_business_template_autounattend_language` | `en-US` |  |
| `win11_business_template_autounattend_iso_storage` | `"{{ win11_business_template_iso_storage }}"` |  |
| `win11_business_template_autounattend_iso_dir` | `/var/lib/vz/template/iso` |  |
| `win11_business_template_autounattend_iso_name` | `"autounattend-win11-{{ win11_business_template_vmid }}.iso"` |  |
| `win11_business_template_autounattend_xml_path` | `"/var/lib/vz/snippets/autounattend-{{ win11_business_template_vmid }}.xml"` |  |
| `win11_business_template_firstlogon_template` | `firstlogon.ps1.j2` | Script run once at first logon (auto-logon as the Ansible service account), from the autounattend ISO. |
| `win11_business_template_firstlogon_script_path` | `"/var/lib/vz/snippets/firstlogon-{{ win11_business_template_vmid }}.ps1"` |  |
| `win11_business_template_sysprep_unattend_template` | `sysprep-unattend.xml.j2` | Answer file for the clones, used by sysprep /unattend. Holds no passwords. |
| `win11_business_template_sysprep_unattend_path` | `"/var/lib/vz/snippets/sysprep-unattend-{{ win11_business_template_vmid }}.xml"` |  |
| `win11_business_template_sysprep` | `true` | run it by hand (see win11_business_template_pause_for_install). |
| `win11_business_template_install_virtio_drivers` | `true` |  |
| `win11_business_template_install_guest_agent` | `true` |  |
| `win11_business_template_enable_winrm` | `true` | windows-provisioning-and-deployment-architecture.md); Ansible connects with psrp. |
| `win11_business_template_winrm_https` | `true` | Add an HTTPS listener on 5986 with a self-signed certificate and open it in the firewall. |
| `win11_business_template_winrm_https_port` | `5986` |  |
| `win11_business_template_winrm_cert_validity_years` | `5` |  |
| `win11_business_template_enable_openssh` | `false` | OpenSSH Server is optional; it's a Feature on Demand and needs internet access during the build. |
| `win11_business_template_install_iso_tools` | `true` |  |
| `win11_business_template_bios` | `"{{ win11_business_template_enable_uefi | ternary('ovmf', 'seabios') }}"` |  |
| `win11_business_template_enable_uefi` | `true` |  |
| `win11_business_template_efidisk_storage` | `"{{ win11_business_template_storage }}"` |  |
| `win11_business_template_efidisk_size_gb` | `1` |  |
| `win11_business_template_efidisk_type` | `4m` |  |
| `win11_business_template_uefi_enrolled_keys` | `true` |  |
| `win11_business_template_enable_tpm` | `true` |  |
| `win11_business_template_tpm_storage` | `"{{ win11_business_template_storage }}"` |  |
| `win11_business_template_tpm_version` | `v2.0` |  |
| `win11_business_template_tpm_size_gb` | `1` |  |
| `win11_business_template_boot_order` | `"ide2;scsi0"` |  |
| `win11_business_template_start_vm` | `true` |  |
| `win11_business_template_pause_for_install` | `false` |  |
| `win11_business_template_remove_existing` | `false` |  |
| `win11_business_template_set_template` | `true` |  |
| `win11_business_template_cleanup_autounattend` | `true` | finished: after the VM stops (sysprep shuts it down), before template conversion. |
| `win11_business_template_shutdown_wait_retries` | `240` | power off the VM: 240 x 15 seconds = 1 hour. |
| `win11_business_template_shutdown_wait_delay` | `15` |  |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Load JSON .vmlist file content from proxmox node
- Check if virtual machine exists
- Remove existing virtual machine
- Decide whether to create the virtual machine
- Report that the existing virtual machine is kept
- Create and configure the virtual machine
- Pause for manual Windows installation and sysprep
- Finish the build

## 🔔 Handlers
_No handlers defined._

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: win11_business
```