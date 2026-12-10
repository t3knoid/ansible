# 🛠️ Role: `magyartv_setup`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: Ubuntu | Debian](https://img.shields.io/badge/platforms-Ubuntu%20|%20Debian-orange.svg)

## 📖 Overview
Installs MagyarTV natively (git checkout, Python virtualenv, ffmpeg and a hardened systemd unit) following https://github.com/t3knoid/MagyarTV/blob/master/docs/deployment.md#native-install-on-ubuntu-no-docker. Requires Python 3.12 or newer on the target.

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `Ubuntu` (noble)
- Supported on: `Debian` (trixie)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `magyartv_setup_version` | `"bed062a6c672f8978e446db845e3a1873d2d9940"` | deploys, or set "master" to follow upstream on every run. |
| `magyartv_setup_repo_url` | `"https://github.com/t3knoid/MagyarTV.git"` |  |
| `magyartv_setup_user` | `magyartv` | username is magyartv_setup_user; group, uid, gid and home are read from that entry. |
| `magyartv_setup_user_entry` | `>-` |  |
| `magyartv_setup_group` | `"{{ magyartv_setup_user_entry.group | default(magyartv_setup_user) }}"` |  |
| `magyartv_setup_uid` | `"{{ magyartv_setup_user_entry.uid | default('') }}"` |  |
| `magyartv_setup_install_dir` | `/opt/magyartv` | Paths |
| `magyartv_setup_venv_dir` | `"{{ magyartv_setup_install_dir }}/.venv"` |  |
| `magyartv_setup_config_dir` | `/etc/magyartv` |  |
| `magyartv_setup_env_file` | `"{{ magyartv_setup_config_dir }}/magyartv.env"` |  |
| `magyartv_setup_data_dir` | `"{{ magyartv_setup_user_entry.home | default('/var/lib/magyartv') }}"` |  |
| `magyartv_setup_channels_file` | `"{{ magyartv_setup_install_dir }}/channels.yaml"` | Point this at {{ magyartv_setup_config_dir }}/channels.yaml if you maintain your own list. |
| `magyartv_setup_recordings_dir` | `>-` | RequiresMountsFor= in the unit. |
| `magyartv_setup_ffmpeg_path` | `/usr/bin/ffmpeg` |  |
| `magyartv_setup_python_version` | `"{{ python3_version | default('3') }}"` | python3_venv_folder that Ansible runs from. |
| `magyartv_setup_python` | `"/usr/bin/python{{ magyartv_setup_python_version }}"` |  |
| `magyartv_setup_python_min_version` | `"3.12"` |  |
| `magyartv_setup_packages` | `` |  |
| `magyartv_setup_timezone` | `"{{ global_timezone | default('America/New_York') }}"` | Recording schedules use the server's local time. |
| `magyartv_setup_host` | `"0.0.0.0"` | Listener. Use 127.0.0.1 if only a reverse proxy on the same machine should reach it. |
| `magyartv_setup_port` | `>-` | Defaults to the port of the rproxy_setup_sites entry that proxies to this host. |
| `| selectattr('proxy_pass', 'search', (global_ip_address | default('') | regex_escape) ~ '(` | `|/|$)')` |  |
| `magyartv_setup_hdhr_device_id` | `""` | Optional settings (see docs/configuration.md upstream). Empty values are omitted. |
| `magyartv_setup_hdhr_tuners` | `""` |  |
| `magyartv_setup_epg_urls` | `[]` |  |
| `magyartv_setup_extra_env` | `{}` | Any other MAGYARTV_* settings, e.g. { MAGYARTV_SEGMENT_CACHE_MB: 512 } |
| `magyartv_setup_health_check` | `true` | Wait for /healthz after deployment. |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Verify MagyarTV secrets are defined
- Install MagyarTV prerequisites
- Read the Python version
- Verify Python is new enough for MagyarTV
- Set the time zone used for recording schedules
- Look up the MagyarTV service account created by the users role
- Refuse to deploy without the MagyarTV service account
- Restrict the MagyarTV data directory to the service user
- Check out MagyarTV
- Look for the Python project in the checkout
- Refuse a ref that does not contain the Python app
- Create the MagyarTV virtualenv
- Check whether MagyarTV is installed in the virtualenv
- Install MagyarTV into the virtualenv
- Check that the service user can write to the recordings directory
- Refuse a recordings directory the service user cannot write
- Create the MagyarTV configuration directory
- Write the MagyarTV settings and secrets
- Install the MagyarTV systemd unit
- Enable and start MagyarTV
- Apply pending MagyarTV restarts
- Wait for MagyarTV to report healthy

## 🔔 Handlers
- Restart MagyarTV

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: magyartv_setup
```