# 🗂️ Runbook: Managing fstab Mounts with the `fstab` Role

## 📖 Purpose

This runbook explains how to:

1. declare mounts for an inventory with `fstab_mounts`
2. deploy them with the `fstab` role
3. use and tune the hardening that keeps network mounts working: boot ordering and the mount health check
4. check and troubleshoot mounts on a host

The role writes entries to `/etc/fstab`, mounts them, and installs a systemd timer that remounts any managed mount that is missing or stale. It targets Debian and Ubuntu hosts.

---

## 🧭 How the Role Works

Each run does the following, in order:

1. **Remove mounts that were deleted from `fstab_mounts`.** The role reads a marker file on the host that lists the mount points from the last run. Any listed path that is no longer in `fstab_mounts` is unmounted and removed. See [Removing a mount](#-removing-a-mount).
2. **Create missing mount point directories.** It only creates directories for paths that are not mounted, so it never changes the owner or mode of a mounted share's root.
3. **Build the effective options.** Network mounts get `fstab_network_opts` added to their own `opts`.
4. **Install client packages.** For each filesystem type in `fstab_mounts`, the matching packages from `fstab_fstype_packages` are installed, for example `nfs-common` for NFS.
5. **Write and mount the entries.** Every entry is written to `/etc/fstab` with `ansible.posix.mount`, the marker file is rewritten with the current mount points, and the entries are mounted. When `/etc/fstab` changes, systemd is reloaded so its mount units match the new options.
6. **Enable the network wait-online service.** This only happens when at least one network mount is defined.
7. **Install or remove the health check.** It is installed when it is enabled and at least one mount qualifies. Otherwise any existing copy is removed.

| File                                                                                         | Contents                                                |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| [`roles/fstab/defaults/main.yml`](../../roles/fstab/defaults/main.yml)                       | All role variables and their defaults                   |
| [`roles/fstab/tasks/main.yml`](../../roles/fstab/tasks/main.yml)                             | Cleanup, option merging, fstab entries, mounting        |
| [`roles/fstab/tasks/wait_online.yml`](../../roles/fstab/tasks/wait_online.yml)               | Enables the network wait-online service                 |
| [`roles/fstab/tasks/healthcheck.yml`](../../roles/fstab/tasks/healthcheck.yml)               | Installs or removes the health check script and units   |
| [`roles/fstab/templates/`](../../roles/fstab/templates/)                                     | Health check script, service unit and timer unit        |
| [`roles/fstab/handlers/main.yml`](../../roles/fstab/handlers/main.yml)                       | `Reload systemd` handler                                |

---

## 🛠 Add Mounts to an Inventory

### 1. Declare the mounts

Put `fstab_mounts` in the inventory's group vars:

```text
inventory/<name>/group_vars/all/main.yml
```

Example from the `plex` inventory:

```yaml
fstab_mounts:
  - device: "192.168.2.240:/volume1/Photos"
    mount_point: "/nfs/photos"
    fstype: "nfs"
    opts: "rw,relatime,hard,rsize=1048576,wsize=1048576,proto=tcp,timeo=600,retrans=2,sec=sys"
    boot: true
```

For NFS, keep the server-facing options (`hard`, `timeo`, `rsize`, and so on) in `opts`. The role adds the boot-ordering options itself, so you don't need to list them.

### 2. Mount fields

| Field          | Required | Default    | Purpose                                                                                                   |
| -------------- | -------- | ---------- | --------------------------------------------------------------------------------------------------------- |
| `device`       | yes      |            | Source: `server:/export`, `UUID=...`, `LABEL=...` or a device path.                                        |
| `mount_point`  | yes      |            | Absolute path to mount on. The role creates it (owner `root`, mode `0755`) if it doesn't exist.             |
| `fstype`       | no       | `ext4`     | Filesystem type. Types listed in `fstab_network_fstypes` count as network mounts.                          |
| `opts`         | no       | `defaults` | Comma-separated mount options.                                                                             |
| `boot`         | no       | `true`     | `false` writes `noauto`, so the mount isn't mounted at boot. It is also left out of the health check.       |
| `harden`       | no       | `true`     | `false` stops `fstab_network_opts` being added to this mount's options.                                    |
| `health_check` | no       | `true`     | `false` leaves this mount out of the health check.                                                         |

### 3. Make sure the hosts get the role

The role runs from these playbooks:

| Playbook                                                                                     | Hosts                         |
| -------------------------------------------------------------------------------------------- | ----------------------------- |
| [`playbooks/linux/deploy_fstab.yml`](../../playbooks/linux/deploy_fstab.yml)                 | the `linux` group             |
| [`playbooks/magyartv/deploy_magyartv.yml`](../../playbooks/magyartv/deploy_magyartv.yml)     | MagyarTV hosts                |

The `magyartv_setup` role uses the first `fstab_mounts` entry as its default recordings directory. If you reorder that inventory's mounts, check that the recordings share is still first.

### 4. Deploy

Preview the changes first, then apply them:

```bash
ansible-playbook -i inventory/<name>/inventory.ini playbooks/linux/deploy_fstab.yml --check --diff
ansible-playbook -i inventory/<name>/inventory.ini playbooks/linux/deploy_fstab.yml
```

Add `-l <host>` to limit the run to one host while testing.

---

## ⚙️ Role Variables

All variables are declared in [`roles/fstab/defaults/main.yml`](../../roles/fstab/defaults/main.yml). Override them in inventory group vars or host vars.

| Variable                         | Default                                         | Purpose                                                                                     |
| -------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `fstab_mounts`                   | `[]`                                            | Mounts to manage. See [Mount fields](#2-mount-fields).                                      |
| `fstab_managed_marker`           | `/etc/fstab.ansible-managed.json`               | Marker file on the host that lists the mount points the role managed on its last run.       |
| `fstab_fstype_packages`         | `nfs`/`nfs4`: `nfs-common`; `cifs`/`smb3`: `cifs-utils` | Client packages to install per filesystem type. Types not listed install nothing. |
| `fstab_network_fstypes`          | `nfs`, `nfs4`, `cifs`, `smb3`, `glusterfs`, `fuse.sshfs`, `davfs` | Filesystem types that get `fstab_network_opts`.                               |
| `fstab_network_opts`             | `_netdev`, `nofail`, `x-systemd.mount-timeout=30` | Options added to network mounts.                                                          |
| `fstab_enable_wait_online`       | `true`                                          | Enable the wait-online service of the host's active network stack when network mounts exist. |
| `fstab_healthcheck_enabled`      | `true`                                          | Install the health check timer. `false` removes it.                                         |
| `fstab_healthcheck_boot_delay`   | `60s`                                           | Time after boot before the first check (`OnBootSec`).                                       |
| `fstab_healthcheck_interval`     | `2min`                                          | Time between the end of one check and the start of the next (`OnUnitInactiveSec`).          |
| `fstab_healthcheck_stat_timeout` | `10`                                            | Seconds a `stat` of the mount point may take before the mount counts as stale.              |
| `fstab_healthcheck_script`       | `/usr/local/sbin/fstab-healthcheck`             | Where the health check script is installed.                                                 |
| `fstab_healthcheck_unit`         | `fstab-healthcheck`                             | Base name of the `.service` and `.timer` units.                                             |

---

## 🛡 Network Mount Hardening

Without hardening, a VM can boot before its network, or the NAS it mounts from, is ready. The mount fails once, nothing tries again, and the share stays unmounted until someone runs `mount -a`. The role prevents this in three ways.

### Mount options

For every mount whose `fstype` is in `fstab_network_fstypes`, the role adds each option in `fstab_network_opts` to the mount's `opts`:

| Option                       | Effect                                                                                       |
| ---------------------------- | -------------------------------------------------------------------------------------------- |
| `_netdev`                    | Orders the mount after `network-online.target` and pulls that target in.                     |
| `nofail`                     | A failed mount doesn't drop boot into emergency mode. The health check retries it later.     |
| `x-systemd.mount-timeout=30` | Abandons a hung mount attempt after 30 seconds instead of blocking boot.                     |

An option is only added if the mount's `opts` don't already set the same key. Keys are compared on the part before `=`. So with this entry:

```yaml
opts: "rw,hard,x-systemd.mount-timeout=90"
```

the effective options are `rw,hard,x-systemd.mount-timeout=90,_netdev,nofail`. Your `90` is kept.

To skip the added options for one mount, set `harden: false` on it. To change them for an inventory, override `fstab_network_opts`.

> ⚠️ **The first run after enabling hardening changes existing entries.** Adding options to an entry that is already in `/etc/fstab` makes `ansible.posix.mount` report a change and remount the share in place. For NFS this is normally harmless, but run it with `--check --diff` on one host first.

### Waiting for the network

`_netdev` only delays the mount until `network-online.target`. That target is reached immediately unless a wait-online service is enabled. When network mounts are defined and `fstab_enable_wait_online` is `true`, the role enables whichever service belongs to the running network stack:

| Network stack      | Service enabled                         |
| ------------------ | --------------------------------------- |
| `systemd-networkd` | `systemd-networkd-wait-online.service`  |
| NetworkManager     | `NetworkManager-wait-online.service`    |

If neither stack is running, nothing is enabled.

### Health check

The role installs three files:

- the script `/usr/local/sbin/fstab-healthcheck`
- the service unit `/etc/systemd/system/fstab-healthcheck.service`
- the timer unit `/etc/systemd/system/fstab-healthcheck.timer`

The timer runs the script `fstab_healthcheck_boot_delay` after boot, then every `fstab_healthcheck_interval`. For each covered mount the script:

1. **Checks whether the path is mounted** by reading `/proc/self/mounts`. It doesn't use `mountpoint`, because that command can hang on a frozen hard NFS mount.
2. **Mounts the path if it isn't mounted** with `mount <path>`, which uses the `/etc/fstab` entry. This covers mounts that failed at boot.
3. **Checks a mounted path for staleness** by running `stat` on it with a `fstab_healthcheck_stat_timeout`-second limit. The `stat` is killed with `SIGKILL` if it runs over, because a process stuck on a hard NFS mount ignores `SIGTERM`.
4. **Remounts a stale path.** If the `stat` times out or fails (for example with "stale file handle"), the script runs `umount -f -l` and then mounts the path again.
5. **Confirms every mount it made** by checking that the path is mounted and responds.

The script exits with a non-zero status if any mount couldn't be recovered. The failed run then appears in `systemctl --failed`, and node_exporter's systemd metrics, where enabled, can alert on it. A lock file at `/run/fstab-healthcheck.lock` stops two checks running at once.

**Which mounts are covered:** every entry in `fstab_mounts` except those with `boot: false` or `health_check: false`. Local mounts are covered too. Their `stat` never hangs, but a local mount that failed at boot is still mounted again.

**When the health check is removed:** if `fstab_healthcheck_enabled` is `false`, or no mount qualifies, the role stops and disables the timer and deletes the script and both units.

---

## 🔍 Verify on a Host

```bash
# fstab entries and their effective options
grep -v '^#' /etc/fstab

# what is mounted right now
findmnt -t nfs,nfs4,cifs

# timer schedule and last run
systemctl list-timers fstab-healthcheck.timer
systemctl status fstab-healthcheck.service

# what the health check did
journalctl -u fstab-healthcheck.service --since today

# run a check immediately
sudo systemctl start fstab-healthcheck.service

# confirm the wait-online service is enabled
systemctl is-enabled systemd-networkd-wait-online.service NetworkManager-wait-online.service
```

When nothing needs fixing, a check logs nothing. Lines like `/nfs/photos: not mounted, mounting` or `/nfs/photos: stale or unresponsive, remounting` show that it recovered a mount.

---

## ➖ Removing a Mount

To remove a mount, delete its entry from `fstab_mounts` and run the role again. The role then:

1. Reads the marker file (`/etc/fstab.ansible-managed.json` by default). It looks like this:

   ```json
   {
       "mount_points": [
           "/nfs/photos",
           "/nfs/music"
       ]
   }
   ```

2. Treats every listed mount point that is no longer in `fstab_mounts` as removed.
3. Unmounts each removed path, then removes its `/etc/fstab` entry and deletes its mount point directory.
4. Rewrites the marker with the current mount points, and regenerates the health check so it no longer covers the removed paths.

The role never deletes a share's data:

- If the unmount fails, for example because a process is using the share, the task fails and the role stops before it changes anything else.
- The mount point directory is removed with `rmdir`. That only works on an empty directory, so a directory that still has files in it fails the task instead of being deleted.

> ℹ️ **The marker only knows about mounts managed since it was introduced.** The first run that creates it removes nothing. A mount deleted from `fstab_mounts` before then is still on the host. Remove it with an ad hoc command:
>
> ```bash
> ansible -i inventory/<name>/inventory.ini <hosts> -b -m ansible.posix.mount \
>   -a "path=/nfs/old state=absent"
> ```
>
> `state=absent` unmounts the path, removes its `/etc/fstab` entry and deletes the empty mount point directory.

Don't edit or delete the marker file by hand. If it is deleted, the next run recreates it but can't remove any mounts deleted in the meantime.

Check mode (`--check`) reads the marker and reports what would be removed, but doesn't change the marker or any mount.

---

## 🧯 Troubleshooting

| Symptom                                                                 | Likely cause and fix                                                                                                                                                                                                       |
| ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A mount is missing after boot and comes back within a few minutes        | Working as designed. The boot mount failed and the health check recovered it. If this happens on every boot, check that the wait-online service is enabled and that the NAS starts before this VM.                           |
| The health check service is in `failed` state                            | A mount couldn't be recovered. Read `journalctl -u fstab-healthcheck.service`, then test by hand with `sudo mount <path>`. Common causes are the NAS being down, the export being removed, or a firewall blocking NFS.       |
| Boot is slow                                                             | The wait-online service waits for every network interface. For `systemd-networkd`, mark interfaces the mounts don't need as optional in netplan (`optional: true`).                                                          |
| The health check reports a busy mount as stale                           | `stat` is taking longer than `fstab_healthcheck_stat_timeout` on a loaded server. Raise the timeout for that inventory.                                                                                                      |
| A share should only mount when it is first used                          | Add `x-systemd.automount` to that mount's `opts`. The share is then mounted the first time something opens the path rather than at boot. Test it with services that depend on the path, such as `RequiresMountsFor=` units. |
| A removed mount is still mounted                                         | The mount was deleted from `fstab_mounts` before the marker file existed, or the marker was deleted. Remove it with the ad hoc command in [Removing a mount](#-removing-a-mount).                                         |
| Removal fails with `Error unmounting` or `Error rmdir`                   | A process is still using the share, or the mount point directory has files in it. Stop the process (`fuser -vm <path>`) or move the files, then run the role again.                                                        |

---

## 🧑‍💻 Contributor Notes

- Declare new variables in [`roles/fstab/defaults/main.yml`](../../roles/fstab/defaults/main.yml) with a comment, and add them to the Role Variables table above.
- Keep site-specific values, such as NAS addresses and export paths, in inventory group vars and out of role defaults.
- The health check script reads its mount list from the template at deploy time. Any change to which mounts it covers needs a role run to take effect.
- Lint before committing:

  ```bash
  ansible-lint roles/fstab
  ansible-playbook -i inventory/<name>/inventory.ini playbooks/linux/deploy_fstab.yml --syntax-check
  ```

- After a run, check the rendered script with `bash -n /usr/local/sbin/fstab-healthcheck`.
- The role reference at [`docs/roles/fstab.md`](../roles/fstab.md) is generated by [`scripts/generate_role_docs.py`](../../scripts/generate_role_docs.py). Regenerate it after changing defaults, tasks or handlers.
