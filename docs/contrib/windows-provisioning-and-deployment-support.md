# Windows Provisioning and Deployment Support

This document tracks the work needed to provision and manage Windows guests (Windows 11 Business and Windows Server 2022) with the same workflow used for Ubuntu VMs. Update it as pieces land.

Working branch: `feature_163_win_role`

## Goal

Windows should follow the same path as Linux:

1. **Template**: build a sysprepped Proxmox template from a Windows ISO without manual steps.
2. **Provision**: clone the template to a VM, apply its hostname, IP and DNS, and make it reachable by Ansible.
3. **Configure**: join it to AD, add users, prepare disks, and apply service roles (for example, `tinyproxy_client`).
4. **Operate**: reboot, snapshot and decommission it with the existing `vms` playbooks.

## Current State

| Area | Status | Where |
| --- | --- | --- |
| OS catalog entries (`win_2022_server`, `win_11_business`) | Present. Win 11 template name set on branch; Server 2022 has no template | [roles/global/defaults/main/main.yml](../../roles/global/defaults/main/main.yml) |
| Template inventory (`win11` group, `template.win_11_business`) | Done; host `w11b-template` | `inventory/template/` |
| Win 11 template role (`win11_business`) | Known issues fixed; not yet run end to end | `roles/win11_business/` |
| Template playbook | On branch, not yet run | [playbooks/template/create_win11_business_template.yml](../../playbooks/template/create_win11_business_template.yml) |
| Server 2022 template | Not started | — |
| Clone and provision (`vms` role, Terraform) | Linux only: relies on cloud-init | [roles/vms/tasks/](../../roles/vms/tasks/) |
| Ansible connection to Windows | WinRM (`psrp`, HTTPS 5986) chosen and enabled in the template; `pypsrp` in `requirements.txt`; `group_vars` not yet written | [requirements.txt](../../requirements.txt), inventory `group_vars` |
| AD inventory (`ad0`, `windows` group) | Exists, but `ad0` was not provisioned by this workflow | [inventory/ad/](../../inventory/ad/) |
| Domain join | Linux only (realmd and sssd) | `playbooks/ad/join_domain.yml` |
| Windows service roles | `tinyproxy_client` supports Windows | [roles/tinyproxy_client/tasks/windows.yml](../../roles/tinyproxy_client/tasks/windows.yml) |

## Phase 1: Windows 11 Template (current PR)

### Known issues on `feature_163_win_role`

These must be fixed before the role can run.

- [x] **Two variable prefixes.** Some tasks and the whole `autounattend.xml.j2` use `windows11_business_template_*`, while defaults define `win11_business_template_*`. Pick one, preferably `win11_business_*` to match the role directory, as ansible-lint's `var-naming[no-role-prefix]` expects.
- [x] **Undefined variables.** These are referenced but have no default: `win11_business_template_cores`, `_sockets`, `_machine_type`, `_iso_storage`, `_vmid` (in the `windows11_*` form). The `template.win_11_business` entry also has no `iso` key, but `win11_business_template_iso_file` reads `.iso`. Get the ISO name from `global_os.win_11_business.iso` instead.
- [x] **Unused setting.** `disk_size_gb` is set in inventory but not mapped to a default (`win11_business_template_disk_size_gb`).
- [x] **Template host name mismatch.** The inventory host is `win11-template`, but the VM name is `win11-business-template`. Either name works; make them agree, and add the host to `global_hosts` if the global role is applied.
- [x] **Role name mismatch.** In `meta/main.yml`, `role_name: win11_business_template` does not match the directory `win11_business`.
- [x] **No VirtIO storage driver at install time.** The disk is on `virtio-scsi-pci`, which Windows Setup can't see without the `vioscsi` driver. Make the VirtIO ISO required, and add a `Microsoft-Windows-PnpCustomizationsWinPE` `DriverPaths` entry for the VirtIO CD (for example, `E:\vioscsi\w11\amd64`). Alternatively, use SATA for the install and switch later.
- [x] **No remote management after install.** Nothing turns on WinRM or OpenSSH, or installs the QEMU guest agent and VirtIO drivers. Add `FirstLogonCommands` (or a `SetupComplete.cmd`) for these.
- [x] **Plaintext admin password on Proxmox.** It's written to `/var/lib/vz/snippets/` with mode `0644`. Use `0600`, store the password in Vault, and delete the XML and ISO after the build.
- [x] **Always reports "ok".** Every `qm` task has `changed_when: false`, and most run on every pass. Check the VM config first (`qm config`) so reruns are idempotent, or keep the role create-only and rely on `remove_existing`.
- [x] **No sysprep step.** The run stops at a manual pause. Automate `sysprep /generalize /oobe /shutdown` (for example, by a `FirstLogonCommands` step, or WinRM after install), then wait for the VM to stop and run `qm template`.
- [x] **Catalog type.** `global_os.win_11_business.type` is `server`. Use `desktop` (or another value) if anything branches on it.
- [x] **Missing trailing newline** in `tasks/main.yml`.

### Deliverables

- [ ] `roles/win11_business` builds a template unattended, from ISO to `qm template`.
- [x] `playbooks/template/create_win11_business_template.yml`, modeled on [create_ubuntu_24_04_server_template.yml](../../playbooks/template/create_ubuntu_24_04_server_template.yml) and run against the Proxmox node.
- [ ] Generated role docs (see [adding-a-new-ansible-role.md](adding-a-new-ansible-role.md)).
- [ ] The ISO staging step (Windows and VirtIO ISOs on Proxmox storage) is documented or automated.

## Phase 2: Connection and Dependencies

- [x] Choose a transport. **Decided: WinRM with the `psrp` plugin over HTTPS**; see the architecture document. **OpenSSH** reuses the existing SSH keys and `known_hosts` handling and needs no new Python packages. **WinRM** needs `pywinrm`, or `pypsrp` for Kerberos/NTLM.
- [ ] Add `group_vars` for the `windows` group: `ansible_connection`, `ansible_shell_type: powershell` (with SSH), `ansible_become_method: runas`.
- [x] Add any Python requirement to [requirements.txt](../../requirements.txt), and confirm `ansible.windows` and `community.windows` are available (both ship with `ansible==12.0.0`).
- [ ] Exclude Windows from Linux-only plays. Several playbooks target `linux` or `all` and call `ansible.builtin` modules that won't run on Windows. Make sure Windows hosts aren't members of `linux`.

## Phase 3: Clone and Provision

The `vms` role's Terraform path depends on cloud-init (snippets, the cloud-init drive, polling `cloud-init status`, and removing the drive afterward). Windows needs a separate path.

- [ ] Decide how to customize the guest: **cloudbase-init** in the template (Proxmox supports it via `citype: configdrive2`), or a per-clone unattend ISO with `specialize` settings.
- [ ] Branch the `vms` role on `global_os[vms_os].distro`. Skip `cloud_init_*`, `ubuntu_check.yml` and the Linux `known_hosts` steps for Windows, and add the Windows equivalents (wait for WinRM/SSH, set hostname, IP and DNS).
- [ ] Make the Terraform templates support Windows clones (cloud-init fields may be absent or `configdrive2`).
- [ ] Make sure `provision_finalize.yml` and its checkpoint logic don't need guest Python, a Linux `boot_id`, or a cloud-init drive.
- [ ] Reboot: `ansible.windows.win_reboot`, or teach `roles/vms/tasks/reboot.yml` to choose the module by OS family.

## Phase 4: Post-Provision Configuration

`playbooks/provision_vm.yml` runs these stages. Each one needs a Windows path or must skip Windows hosts.

| Stage | Windows approach |
| --- | --- |
| `python/bootstrap_python3.yml` | Skip. Windows modules don't need Python. |
| `ad/join_domain.yml` | `microsoft.ad.membership` (DNS must point at the DCs first) |
| `ansible/prep_ansible_node.yml` | Skip, or write a Windows baseline (updates, time zone, RDP, Defender exclusions) |
| `vms/add_users.yml` | `ansible.windows.win_user` and `win_group_membership`, or AD groups only |
| `vms/prep_disk.yml` | `community.windows.win_initialize_disk`, `win_partition`, `win_format` |

## Phase 5: Windows Server 2022 and AD

- [ ] Generalize the Win 11 role (or extract a shared `windows_template` role) so Server 2022 needs only catalog and inventory data. Differences: no TPM or Secure Boot requirement, a different image index or edition in `InstallFrom`, `ostype: win11` still applies in Proxmox.
- [ ] Set `global_os.win_2022_server.template`.
- [ ] Decide whether `ad0` and future DCs are provisioned by this workflow, and whether the `dc_master` setup is automated (`microsoft.ad.domain`, `microsoft.ad.domain_controller`).

## Open Questions

- Licensing and activation: are product keys kept in Vault, or is KMS/AVMA used for Server?
- Should the template build run on a schedule (monthly patched template), as the Ubuntu cloud image refresh could?
- Is `ansible-2` (Ubuntu under WSL) expected to manage its Windows host? If so, the Windows host is a candidate first target for Phase 2.

## References

- [provisioning-a-machine.md](provisioning-a-machine.md): the Linux provisioning workflow this one mirrors.
- [adding-a-new-ansible-role.md](adding-a-new-ansible-role.md)
- Proxmox: Windows 11 guest best practices, cloudbase-init support (`qm set --citype configdrive2`).
- Ansible: `ansible.windows`, `community.windows`, `microsoft.ad` collections; Windows over SSH setup.
