# 🛠️ Role: `fstab`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: Debian | Ubuntu](https://img.shields.io/badge/platforms-Debian%20|%20Ubuntu-orange.svg)

## 📖 Overview
Manage fstab entries on Debian/Ubuntu.

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `Debian` (buster, bullseye)
- Supported on: `Ubuntu` (focal, jammy)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `fstab_mounts` | `[]` | health_check: defaults to true; set false to leave this mount out of the health check |
| `fstab_managed_marker` | `/etc/fstab.ansible-managed.json` | removed from /etc/fstab and its (empty) directory deleted. |
| `fstab_network_fstypes` | `` | added to their options. |
| `fstab_fstype_packages` | `` | packages for fstypes that appear in fstab_mounts are installed. |
| `nfs` | `[nfs-common]` |  |
| `nfs4` | `[nfs-common]` |  |
| `cifs` | `[cifs-utils]` |  |
| `smb3` | `[cifs-utils]` |  |
| `fstab_network_opts` | `` | x-systemd.mount-timeout=30  give up on a hung mount attempt instead of blocking boot |
| `fstab_enable_wait_online` | `true` | network mounts are present. |
| `fstab_healthcheck_enabled` | `true` | (e.g. failed at boot) or stale (stat hangs or returns ESTALE). |
| `fstab_healthcheck_boot_delay` | `60s` |  |
| `fstab_healthcheck_interval` | `2min` |  |
| `fstab_healthcheck_stat_timeout` | `10` | Seconds a stat on the mount point may take before it counts as stale. |
| `fstab_healthcheck_script` | `/usr/local/sbin/fstab-healthcheck` |  |
| `fstab_healthcheck_unit` | `fstab-healthcheck` |  |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Initialize fstab mounts list
- Read managed mounts marker
- Calculate mounts to remove
- Unmount filesystems that are no longer defined
- Remove mount entries and mount points that are no longer defined
- Check which mount points are already mounted
- Ensure mount directories exist
- Build effective mount options
- Select mounts covered by the health check
- Install filesystem client packages
- Add mount entries to /etc/fstab
- Record managed mount points in marker file
- Ensure mount entries are presently mounted
- Configure network wait-online service
- Configure mount health check

## 🔔 Handlers
- Reload systemd

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: fstab
```