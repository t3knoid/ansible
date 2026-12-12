# Windows Provisioning and App Deployment Architecture

This document explains how Windows guests are built, provisioned and configured in this repository, and how Windows support fits into the existing Linux workflow. It is the design reference. Progress and open tasks are tracked in [windows-provisioning-and-deployment-support.md](windows-provisioning-and-deployment-support.md).

Each part is marked with its status:

- **Implemented**: on `main` and in use.
- **On branch**: in `feature_163_win_role`, not yet merged or tested end to end.
- **Planned**: designed here, not yet written. Commands for planned parts show the intended interface and won't work yet.

## Overview

Windows follows the same four stages as Linux. Only the first two need Windows-specific machinery; the last two reuse inventory, groups and playbooks, and switch to Windows modules inside the roles.

```mermaid
flowchart LR
    A[ISOs on Proxmox<br/>Windows + VirtIO] --> B[1. Template build<br/>win11_business role]
    B --> C[Proxmox template<br/>sysprepped]
    C --> D[2. Clone and provision<br/>vms role]
    D --> E[Windows VM<br/>reachable over WinRM]
    E --> F[3. Baseline<br/>domain join, users, disks]
    F --> G[4. Apps<br/>OS-aware roles]
```

| Stage | Runs on | Main components | Status |
| --- | --- | --- | --- |
| 1. Template build | Proxmox node (`qm`, `pvesm`) | `win11_business` role, autounattend ISO, `firstlogon.ps1` | On branch |
| 2. Clone and provision | Control node (Terraform) and Proxmox | `vms` role | Planned (Linux only today) |
| 3. Baseline | Windows guest | `provision_vm.yml` stages | Planned |
| 4. Apps | Windows guest | Roles with a `windows.yml` task file | Implemented for `tinyproxy_client` |

## Where Things Live

| Data | Location | Notes |
| --- | --- | --- |
| OS catalog (ISO name, template name, distro) | `global_os` in [roles/global/defaults/main/main.yml](../../roles/global/defaults/main/main.yml) | `win_11_business` and `win_2022_server` |
| Time zone | `global_timezone` (IANA, for example `America/New_York`), mapped to a Windows ID by `global_windows_timezones` in [roles/global/vars/main.yml](../../roles/global/vars/main.yml); the result is `global_windows_timezone` | Shared by all Windows roles. `win11_business` stops if the zone isn't in the map |
| Hostname, IP and network | `global_hosts` in [roles/global/vars/main.yml](../../roles/global/vars/main.yml) | Every host, Windows included, must be listed |
| Template hardware | `template.win_11_business` in [inventory/template/group_vars/all.yml](../../inventory/template/group_vars/all.yml) | VMID, cores, memory, disk, storage, `virtio_iso` |
| Template host | `[win11]` group in [inventory/template/inventory.ini](../../inventory/template/inventory.ini) | `w11b-template`, also the template's Windows computer name (15 characters at most). The Proxmox VM name stays `win11-business-template` |
| VM hardware for a service | `vms_config` and `vms_os` in the service inventory's `group_vars` | For example, [inventory/ad/group_vars/all.yml](../../inventory/ad/group_vars/all.yml) |
| Windows group | `[windows]` in the service inventory | Must not overlap with `[linux]` |
| Ansible service account (user and password) | `global_vm_template_user`, `global_vm_template_user_password` in [roles/global/defaults/main/vault.yml](../../roles/global/defaults/main/vault.yml) | Shared with the Ubuntu image |
| Other secrets (product key) | Ansible Vault | Never in plain group_vars |

## Stage 1: Template Build (On branch)

The `win11_business` role runs on the Proxmox node and drives `qm` directly. It doesn't use Terraform, because a template is built once and isn't managed for its lifetime.

The role is **create-only**, like the Terraform VM workflow. If the VMID already exists, it skips every create and configure step and reports `ok`; it never changes an existing VM's hardware. To apply changed settings, rebuild with `win11_business_template_remove_existing=true`, which stops and destroys the VM first. The steps at the end (waiting for shutdown, removing the autounattend files, `qm template`) check the VM's current config, so a rerun only reports `changed` for work it actually does.

### Virtual hardware

The role creates a VM that meets Windows 11 requirements and uses paravirtualized devices:

| Device | Setting | Why |
| --- | --- | --- |
| Machine | `q35` | Needed for the TPM; recommended for Windows 11 |
| Firmware | OVMF (UEFI) with an EFI disk and pre-enrolled Secure Boot keys | Windows 11 requires UEFI and Secure Boot |
| TPM | `tpmstate0`, version 2.0 | Windows 11 requires TPM 2.0 |
| Disk | `scsi0` on `virtio-scsi-pci` | Fast, but Setup needs the vioscsi driver to see it |
| Network | `virtio` on `vmbr0` | Needs the NetKVM driver |
| `ide2` | Windows ISO | Boot media |
| `ide1` | autounattend ISO | Built by the role; see below |
| `ide3` | VirtIO driver ISO | Required |

### Unattended install

The role builds a small ISO containing two files rendered from templates, and attaches it as a CD. Windows Setup automatically reads `autounattend.xml` from the root of any attached drive.

```mermaid
sequenceDiagram
    participant R as win11_business role
    participant P as Proxmox node
    participant W as Windows Setup / guest
    R->>P: Check Windows and VirtIO ISOs exist (pvesm path)
    R->>P: qm create / qm set (UEFI, TPM, disk, CDs)
    R->>P: Render autounattend.xml + firstlogon.ps1, build ISO
    R->>P: qm start
    W->>W: windowsPE pass: load vioscsi + NetKVM from VirtIO CD, partition disk, install
    W->>W: oobeSystem pass: skip OOBE, create the ansible admin account
    W->>W: Auto-logon once as ansible
    W->>W: FirstLogonCommands: run firstlogon.ps1
    Note over W: VirtIO drivers + QEMU guest agent,<br/>network set to Private,<br/>WinRM HTTPS listener on 5986
    W->>W: firstlogon.ps1: sysprep /generalize /oobe /shutdown /unattend:<clone answer file>
    R->>P: Wait for qm status = stopped (up to 1 hour)
    R->>P: Detach and delete autounattend ISO, answer files, script
    R->>P: qm template
```

**`autounattend.xml`** ([template](../../roles/win11_business/templates/autounattend.xml.j2)):

- **windowsPE pass**: language settings, `DriverPaths` for vioscsi and NetKVM, the disk layout (EFI, MSR, Windows partition) and the image to install. Drive letters for CDs aren't predictable in Windows PE, so each driver is listed under D: to G:; Setup skips paths that don't exist. Drivers loaded here are also added to the installed system.
- **oobeSystem pass**: time zone, computer name, OOBE screens skipped, the Ansible service account (see below), a one-time auto-logon as that account, and a single `FirstLogonCommands` entry that finds `firstlogon.ps1` on the CD and runs it.

**Ansible service account.** The template has the same service account as the Ubuntu image, for convenience and simplicity: a local user named by `global_vm_template_user` (`ansible`) with the password in `global_vm_template_user_password`, both from the global vault. The account is in the local Administrators group and its password never expires. The built-in Administrator stays disabled; its password defaults to the same value. Override with `win11_business_template_ansible_user`, `win11_business_template_ansible_password` and `win11_business_template_autounattend_admin_password`.

**`firstlogon.ps1`** ([template](../../roles/win11_business/templates/firstlogon.ps1.j2)) makes the VM manageable. It logs to `C:\Windows\Temp\firstlogon.log`, and each step can be turned off in the role defaults:

| Step | Default variable | Default |
| --- | --- | --- |
| Trust the VirtIO driver signer, then install `virtio-win-gt-x64.msi` | `win11_business_template_install_virtio_drivers` | `true` |
| Install and start the QEMU guest agent | `win11_business_template_install_guest_agent` | `true` |
| Enable WinRM (`Enable-PSRemoting`) and set `LocalAccountTokenFilterPolicy` | `win11_business_template_enable_winrm` | `true` |
| Add an HTTPS listener with a self-signed certificate and open the port in the firewall | `win11_business_template_winrm_https`, `_winrm_https_port` | `true`, `5986` |
| Install OpenSSH Server, PowerShell as default shell, open port 22 | `win11_business_template_enable_openssh` | `false` |

The WinRM steps follow the [Ansible WinRM setup guide](https://docs.ansible.com/projects/ansible/latest/os_guide/windows_winrm.html). Basic authentication and unencrypted traffic are left disabled, which is the WinRM default. OpenSSH is optional; if you turn it on, the VM needs internet access during the build, because OpenSSH Server is downloaded from Windows Update.

The self-signed certificate is issued to the template's computer name and is copied into every clone. Stage 2 must replace it on each clone (new certificate, new HTTPS listener) during guest customization.

### Generalize and convert

A template must be generalized with sysprep so each clone gets a new SID and goes through specialization. This is automatic (`win11_business_template_sysprep: true`):

1. The last step of `firstlogon.ps1` prepares the image and runs `sysprep /generalize /oobe /shutdown /quiet /unattend:C:\Windows\System32\Sysprep\unattend.xml`. Before that, it:
   - copies the clone answer file from the autounattend ISO;
   - deletes the cached build answer files in `C:\Windows\Panther`, which held the passwords;
   - removes apps installed only for the logged-on user, the most common reason sysprep fails on Windows 11.
2. The role polls `qm status` until the VM is stopped (`win11_business_template_shutdown_wait_retries` × `_shutdown_wait_delay`, 1 hour by default). Guest reboots during Setup don't count, because the VM process keeps running.
3. Once it's stopped, the role removes the autounattend ISO and files and runs `qm template` (`win11_business_template_set_template`, `true` by default).

If the VM doesn't stop in time, the role fails with pointers to `C:\Windows\Temp\firstlogon.log` and `C:\Windows\System32\Sysprep\Panther\setuperr.log`, and leaves the files in place. Rerun the role once the VM is stopped to finish.

**Clone answer file** ([sysprep-unattend.xml.j2](../../roles/win11_business/templates/sysprep-unattend.xml.j2)). Without an answer file, `sysprep /oobe` would leave every clone waiting at the interactive setup screens. This file holds no passwords, because the `ansible` account survives sysprep. On each clone's first boot it:

- keeps installed drivers (`PersistAllDeviceInstalls`), so VirtIO devices don't reinstall;
- gives the clone a random computer name (Stage 2 sets the real one);
- sets the time zone and locale;
- skips OOBE.

Both answer files also turn off automatic BitLocker device encryption (`PreventDeviceEncryption`), which would otherwise block sysprep on a VM with a TPM.

For a manual sysprep instead, set `win11_business_template_sysprep: false` and `win11_business_template_pause_for_install: true`. The role then waits at a prompt while you run sysprep in the VM console.

### Commands

[create_win11_business_template.yml](../../playbooks/template/create_win11_business_template.yml) (**On branch**) follows [create_ubuntu_24_04_server_template.yml](../../playbooks/template/create_ubuntu_24_04_server_template.yml): it targets the `win11` group, loads the `global` role, and runs `win11_business` delegated to `template.win_11_business.proxmox_node` with `become`.

```shell
cd ~/ansible
source /opt/python_3.12/bin/activate
INV=inventory/template/inventory.ini

# On branch: build the Windows 11 template end to end: install, sysprep, qm template.
# The account password comes from the global vault (vault_password_file in ansible.cfg);
# never pass it on the command line.
ansible-playbook -i $INV playbooks/template/create_win11_business_template.yml -k

# Build and sysprep, but leave the stopped VM as a VM for inspection.
ansible-playbook -i $INV playbooks/template/create_win11_business_template.yml \
  -e win11_business_template_set_template=false \
  -k

# Rebuild from scratch: destroy the existing VM with the same VMID first.
ansible-playbook -i $INV playbooks/template/create_win11_business_template.yml \
  -e win11_business_template_remove_existing=true \
  -k
```

To convert a stopped VM later, rerun the role with the default `set_template`, or use the existing playbook, which works for any host in a `template` group:

```shell
# Implemented
ansible-playbook -i $INV playbooks/vms/convert_to_template.yml --limit w11b-template -k
```

## Stage 2: Clone and Provision (Planned)

For Linux, the `vms` role clones a template with Terraform, attaches a cloud-init drive with the host's network settings, waits for cloud-init, then removes the drive and reboots. Windows reuses the Terraform clone, locking and ownership checks, but replaces the cloud-init parts.

```mermaid
flowchart TD
    A[playbooks/vms/provision_vm.yml] --> B{global_os vms_os .distro}
    B -- ubuntu --> C[cloud-init snippets, drive,<br/>wait for cloud-init, remove drive]
    B -- windows --> D[Guest customization<br/>cloudbase-init or per-clone unattend]
    C --> E[Terraform clone + finalize]
    D --> E
    E --> F{distro}
    F -- ubuntu --> G[wait for SSH, known_hosts]
    F -- windows --> H[wait for WinRM,<br/>replace HTTPS cert,<br/>win_reboot]
```

Design decisions:

- **Branch on `global_os[vms_os].distro`**, which already exists in the catalog, so a VM's OS comes from data, not from a separate playbook.
- **Guest customization**: hostname, static IP and DNS must be applied on first boot of each clone. The two options are cloudbase-init installed in the template (Proxmox passes settings through a `configdrive2` cloud-init drive, which keeps the Terraform shape closest to Linux) or a per-clone unattend ISO with `specialize` settings. This is an open decision.
- **Finalization** must not depend on guest Python, Linux `boot_id` or the cloud-init drive. Reboots use `ansible.windows.win_reboot`.

Intended usage is the same as Linux. Set `vms_os` to a Windows catalog key in the service inventory and run:

```shell
INV=inventory/<service>/inventory.ini

# Planned for Windows; implemented for Linux.
ansible-playbook -i $INV playbooks/vms/provision_vm.yml --limit <windows-host> -k
```

Removal already goes through Terraform and isn't OS-specific:

```shell
# Implemented (confirm the prompt)
ansible-playbook -i $INV playbooks/vms/remove_vm.yml --limit <windows-host> -k
```

## Connecting Ansible to Windows

Ansible manages Windows hosts over **WinRM**, following the [Ansible Windows guide](https://docs.ansible.com/projects/ansible/latest/os_guide/intro_windows.html). Windows modules are PowerShell, so the guest never needs Python.

### Design choices

| Choice | Decision | Reason |
| --- | --- | --- |
| Protocol | WinRM | The standard Windows management protocol; built in, so it needs no download during the build. Supported on Windows 10 and Server 2016 or later (PowerShell 5.1). SSH is only officially supported from Server 2022. |
| Connection plugin | `psrp` | The guide's newer WinRM plugin: slightly faster, less prone to timeouts under load, better proxy support. `winrm` (pywinrm) works with the same listener if needed. |
| Transport | HTTPS on 5986 | TLS protects every authentication type. The guide recommends Basic or NTLM only over HTTPS. |
| Authentication | `negotiate` | Uses Kerberos for domain accounts after the host joins AD (recommended for domains), and falls back to NTLM for local accounts before the join. |
| Disabled | Basic authentication, `AllowUnencrypted`, CredSSP | The guide calls Basic the least secure and reserves unencrypted WinRM for debugging. CredSSP is only for cases that truly need credential delegation. |

### Control node

`pypsrp<=1.0.0` is in [requirements.txt](../../requirements.txt), as the guide recommends:

```shell
source /opt/python_3.12/bin/activate
pip install -r requirements.txt
```

Kerberos also needs the system Kerberos libraries and a working `/etc/krb5.conf` for the `REFOL.US` realm on the control node. Check the [Kerberos page of the guide](https://docs.ansible.com/projects/ansible/latest/os_guide/windows_winrm_kerberos.html) for the extra Python packages before relying on it.

### Inventory

Windows hosts get connection settings from `group_vars/windows.yml` in their inventory (**Planned**):

```yaml
ansible_connection: psrp
ansible_port: 5986
ansible_psrp_protocol: https
ansible_psrp_auth: negotiate
# The template's listener uses a self-signed certificate. Replace "ignore" with
# ansible_psrp_ca_cert: <path to CA PEM> once listeners use CA-issued certificates.
ansible_psrp_cert_validation: ignore
# Same service account as the Ubuntu image (global vault). The play must load the
# global role (roles: [global]) for these variables to be defined.
ansible_user: "{{ global_vm_template_user }}"
ansible_password: "{{ global_vm_template_user_password }}"
ansible_become_method: ansible.builtin.runas
```

After the domain join, switch `ansible_user` to a domain account (`user@REFOL.US`) so `negotiate` uses Kerberos.

### Become and the double hop

WinRM uses a network logon. On a network logon, the user's credentials can't reach other servers (for example, a file share), DPAPI is unavailable, and some installers fail. The guide recommends `become` with explicit credentials, which switches to an interactive logon:

```yaml
- name: Install from a file share
  ansible.windows.win_package:
    path: \\fileserver\share\app.msi
  become: true
  become_user: "{{ ansible_user }}"
  vars:
    ansible_become_password: "{{ ansible_password }}"
```

Kerberos delegation or CredSSP are the alternatives; neither is enabled by default.

### Connectivity checks

Run these before anything else. Ad-hoc commands don't load the `global` role, so pass the global vault file to define the service account. It's decrypted with `vault_password_file` from `ansible.cfg`:

```shell
ansible -i $INV windows -m ansible.windows.win_ping -e @roles/global/defaults/main/vault.yml
ansible -i $INV windows -m ansible.windows.setup -a "filter=ansible_os*" -e @roles/global/defaults/main/vault.yml
```

On the Windows host, `winrm enumerate winrm/config/Listener` shows the listeners. Its output is also in `C:\Windows\Temp\firstlogon.log` on the template.

### OpenSSH alternative

OpenSSH stays available for hosts where WinRM can't be used. Turn it on with `win11_business_template_enable_openssh: true` and set `ansible_connection: ssh` and `ansible_shell_type: powershell`. Use key authentication: admin keys go in `C:\ProgramData\ssh\administrators_authorized_keys`.

## Stage 3: Baseline Configuration (Planned)

[playbooks/provision_vm.yml](../../playbooks/provision_vm.yml) runs its stages in order. For Windows, each imported playbook either skips Windows hosts or calls a Windows code path:

| Stage | Linux | Windows |
| --- | --- | --- |
| `python/bootstrap_python3.yml` | Install Python | Skip: not needed |
| `ad/join_domain.yml` | realmd and sssd | `microsoft.ad.membership`, after DNS points at the DCs |
| `ansible/prep_ansible_node.yml` | Control-node tooling | Skip, or a Windows baseline (updates, time zone, RDP) |
| `vms/add_users.yml` | Local Linux users | `ansible.windows.win_user`, `win_group_membership`, or AD groups |
| `vms/prep_disk.yml` | Partition, format, mount | `community.windows.win_initialize_disk`, `win_partition`, `win_format` |

The whole sequence stays a single command, same as Linux:

```shell
# Planned for Windows; implemented for Linux.
ansible-playbook -i $INV playbooks/provision_vm.yml --limit <windows-host> -k
```

## Stage 4: App Deployment (Implemented pattern)

Apps are deployed by roles that support both operating systems. The model is [tinyproxy_client](../../roles/tinyproxy_client/), which configures the forward proxy on Linux and Windows.

### Role layout

```
roles/<app>/
  tasks/
    main.yml      # dispatches on ansible_os_family
    linux.yml     # ansible.builtin modules
    windows.yml   # ansible.windows / community.windows modules
  defaults/main.yml   # one set of variables shared by both
```

`tasks/main.yml` only chooses the task file:

```yaml
- name: Configure <app> on Linux
  ansible.builtin.include_tasks: linux.yml
  when: ansible_os_family != 'Windows'

- name: Configure <app> on Windows
  ansible.builtin.include_tasks: windows.yml
  when: ansible_os_family == 'Windows'
```

### Playbooks

Use one playbook per OS, targeted with group intersections so a host is never sent the wrong one. Windows playbooks:

- target `<app_group>:!linux`;
- use `become_method: ansible.builtin.runas` when a task needs elevation or another user's context;
- gather facts, because the role dispatches on `ansible_os_family`;
- assert `ansible_os_family == 'Windows'` in `pre_tasks` so a misplaced host fails clearly.

See [configure_fproxy_windows_client.yml](../../playbooks/fproxy/configure_fproxy_windows_client.yml) and its Linux counterpart [configure_fproxy_client.yml](../../playbooks/fproxy/configure_fproxy_client.yml).

### Module choices for Windows tasks

| Need | Module |
| --- | --- |
| Install an MSI or EXE | `ansible.windows.win_package` |
| Install from Chocolatey | `chocolatey.chocolatey.win_chocolatey` |
| Windows features and capabilities | `ansible.windows.win_feature` (Server), `ansible.windows.win_optional_feature` (client) |
| Services | `ansible.windows.win_service` |
| Files and templates | `ansible.windows.win_copy`, `ansible.windows.win_template` |
| Registry and environment | `ansible.windows.win_regedit`, `ansible.windows.win_environment` |
| Firewall | `community.windows.win_firewall_rule` |
| Anything else | `ansible.windows.win_powershell` (prefer it to `win_shell`: it reports changes and errors properly) |

### Commands

```shell
INV=inventory/fproxy/inventory.ini

# Implemented: point a Windows host at the forward proxy.
# Add the host to [tinyproxy_client] (and not to [linux]) first.
ansible-playbook -i $INV playbooks/fproxy/configure_fproxy_windows_client.yml --limit <windows-host>

# Dry run with a diff first.
ansible-playbook -i $INV playbooks/fproxy/configure_fproxy_windows_client.yml --limit <windows-host> --check --diff
```

## Security

- **Shared service account**: Windows and Ubuntu hosts share one account name and password, for convenience. Anyone with that password can log on to every host, so it must stay in the global vault, and rotating it means rebuilding both templates and updating existing hosts. During the template build it is written in plain text into the autounattend XML on the Proxmox node (the account password, the Administrator password and the auto-logon). The XML, the first logon script and the autounattend ISO are owned by root with mode `0600`, and the role deletes them (after detaching the ISO) once the VM has shut down after sysprep. Cleanup runs when `win11_business_template_pause_for_install` or `win11_business_template_set_template` is true and `win11_business_template_cleanup_autounattend` is left on. If a build fails before then, the files stay behind; rerun the build or delete `autounattend-<vmid>.*` and `firstlogon-<vmid>.ps1` by hand. Never put the password in the inventory or on the command line. The auto-logon is limited to one logon (`LogonCount` 1); check that `AutoAdminLogon` and `DefaultPassword` are gone from `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon` before running sysprep.
- **Driver trust**: `firstlogon.ps1` adds the VirtIO driver signer's certificate to `TrustedPublisher`. It takes the certificate from the VirtIO ISO you supply, so only use ISOs downloaded from the official VirtIO source.
- **WinRM**: HTTPS only from the control node, with Basic authentication and `AllowUnencrypted` left disabled. Certificate validation is off while listeners use self-signed certificates; turn it on with `ansible_psrp_ca_cert` once they're CA-issued.
- **`LocalAccountTokenFilterPolicy`** is set to 1 so local admin accounts get a full token over WinRM. It widens what a stolen local admin password can do remotely; once hosts are domain-joined and managed with domain accounts, it can be set back to 0.
- **Group isolation**: Windows hosts must never be in `[linux]`; several playbooks target `linux` and would run Linux modules against them.

## Related Documents

- [windows-provisioning-and-deployment-support.md](windows-provisioning-and-deployment-support.md): status and task list.
- [provisioning-a-machine.md](provisioning-a-machine.md): the Linux provisioning workflow, including Terraform safety, locking and ownership.
- [adding-a-new-ansible-role.md](adding-a-new-ansible-role.md)
- [adding-a-new-ansible-playbook.md](adding-a-new-ansible-playbook.md)
