# 🛠️ Role: `grafana_setup`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: Debian | Ubuntu](https://img.shields.io/badge/platforms-Debian%20|%20Ubuntu-orange.svg)

## 📖 Overview
Install and configure Grafana on Debian/Ubuntu

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `Debian` (buster, bullseye)
- Supported on: `Ubuntu` (focal, jammy)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `grafana_setup_version` | `"12.2.0"` |  |
| `grafana_setup_edition` | `"grafana-enterprise"` |  |
| `grafana_setup_api_url` | `"https://grafana.com/api/downloads/{{ grafana_setup_edition }}/versions/{{ grafana_setup_version }}/packages"` | SHA-256 are looked up from Grafana's download API for this version. |
| `grafana_setup_arch` | `"{{ {'x86_64': 'amd64', 'aarch64': 'arm64', 'armv7l': 'armv7'}[ansible_facts['architecture'] | default('x86_64')] | default('amd64') }}"` |  |
| `grafana_setup_dl_url` | `""` | The checksum is optional: "sha256:<hex>". |
| `grafana_setup_dl_checksum` | `""` |  |
| `grafana_setup_install_dir` | `"/opt/grafana-{{ grafana_setup_version }}"` |  |
| `grafana_setup_bin_path` | `"{{ grafana_setup_install_dir }}/bin/grafana server"` |  |
| `grafana_setup_http_port` | `3000` |  |
| `grafana_setup_health_url` | `"http://127.0.0.1:{{ grafana_setup_http_port }}/api/health"` |  |
| `grafana_setup_check_update` | `true` |  |
| `grafana_setup_update_check_script_path` | `/usr/local/bin/check_grafana_update.sh` |  |
| `grafana_setup_update_metrics_path` | `"{{ node_exporter_setup_textfile_collector_dir | default('/var/lib/node_exporter/textfile') }}/grafana_update.prom"` |  |
| `grafana_setup_update_check_minute` | `"*/30"` |  |
| `grafana_setup_domain` | `"localhost"` |  |
| `grafana_setup_protocol` | `"http"` |  |
| `grafana_setup_root_url` | `"{{ grafana_setup_protocol }}://{{ grafana_setup_domain }}/"` |  |
| `grafana_setup_user` | `"grafana"` |  |
| `grafana_setup_group` | `"users"` |  |
| `grafana_setup_home_dir` | `"/data/grafana"` |  |
| `grafana_setup_logs_dir` | `"{{ grafana_setup_home_dir }}/logs"` |  |
| `grafana_setup_plugins_dir` | `"{{ grafana_setup_home_dir }}/plugins"` |  |
| `grafana_setup_bin_dir` | `"{{ grafana_setup_home_dir }}/bin/grafana"` |  |
| `grafana_setup_provisioning_dir` | `"{{ grafana_setup_home_dir }}/provisioning"` |  |
| `grafana_setup_conf_dir` | `"{{ grafana_setup_home_dir }}/conf"` |  |
| `grafana_setup_pid_dir` | `"{{ grafana_setup_home_dir }}/run"` |  |
| `grafana_setup_dashboards_dir` | `"{{ grafana_setup_home_dir }}/dashboards"` |  |
| `grafana_setup_provisioning_datasources_dir` | `"{{ grafana_setup_provisioning_dir }}/datasources"` |  |
| `grafana_setup_provisioning_dashboards_dir` | `"{{ grafana_setup_provisioning_dir }}/dashboards"` |  |
| `grafana_setup_prometheus_datasource_name` | `"Prometheus"` |  |
| `grafana_setup_prometheus_datasource_uid` | `"prometheus"` |  |
| `grafana_setup_prometheus_datasource_url` | `"http://{{ global_ip_addresses[groups['prometheus'][0]] }}:9090"` |  |
| `grafana_setup_dashboard_provider_name` | `"default-file-provider"` |  |
| `grafana_setup_dashboard_folder` | `"Infrastructure"` |  |
| `grafana_setup_dashboard_update_interval_seconds` | `30` |  |
| `grafana_setup_dashboard_allow_ui_updates` | `false` |  |
| `grafana_setup_default_home_dashboard_path` | `"{{ grafana_setup_dashboards_dir }}/observability-landing.dashboard.json"` |  |
| `grafana_setup_allow_embedding` | `false` |  |
| `grafana_setup_public_dashboards_enabled` | `true` |  |
| `grafana_setup_auth_anonymous_enabled` | `false` |  |
| `grafana_setup_auth_anonymous_org_name` | `"Main Org."` |  |
| `grafana_setup_auth_anonymous_org_role` | `"Viewer"` |  |
| `grafana_setup_auth_anonymous_hide_version` | `false` |  |
| `grafana_setup_auth_anonymous_device_limit` | `""` |  |
| `grafana_setup_auth_disable_login_form` | `false` |  |
| `grafana_setup_auth_azuread_enabled` | `false` |  |
| `grafana_setup_auth_azuread_allowed_domains` | `""` |  |
| `grafana_setup_auth_azuread_site` | `"{{ (rproxy_setup_sites | default([]) | first) | default({}) }}"` |  |
| `grafana_setup_auth_azuread_client_id` | `"{{ grafana_setup_auth_azuread_site.oauth2_client_id | default('') }}"` |  |
| `grafana_setup_auth_azuread_client_secret` | `"{{ grafana_setup_auth_azuread_site.oauth2_client_secret | default('') }}"` |  |
| `grafana_setup_auth_azuread_auth_url` | `"https://login.microsoftonline.com/{{ global_azure_tenant }}/oauth2/v2.0/authorize"` |  |
| `grafana_setup_auth_azuread_token_url` | `"https://login.microsoftonline.com/{{ global_azure_tenant }}/oauth2/v2.0/token"` |  |
| `grafana_setup_auth_azuread_signout_redirect_url` | `""` |  |
| `grafana_setup_config_file` | `"{{ grafana_setup_conf_dir }}/grafana.ini"` | Settings that override the installed version's conf/defaults.ini (passed with --config). |
| `grafana_setup_legacy_config_file` | `"{{ grafana_setup_conf_dir }}/defaults.ini"` | over the Azure AD client secret, then removed. |
| `grafana_setup_service_file` | `"/usr/lib/systemd/system/grafana-server.service"` |  |
| `grafana_setup_environment_file` | `"{{ grafana_setup_home_dir }}/defaults"` |  |
| `grafana_setup_pg_port` | `5432` |  |
| `grafana_setup_pg_host` | `"{{ global_ip_addresses[groups['pgdb'][0]] }}"` |  |
| `grafana_setup_mount_point` | `/nfs/backups` | grafana_setup_db_password |
| `grafana_setup_backup_prefix` | `"grafana_"` |  |
| `grafana_setup_backup_filename` | `"{{ grafana_setup_backup_prefix }}{{ ansible_date_time.iso8601_basic_short }}.sqlc"` |  |
| `grafana_setup_backup_dir` | `"{{ grafana_setup_mount_point }}/grafana"` |  |
| `grafana_setup_backup_path` | `"{{ grafana_setup_backup_dir }}/{{ grafana_setup_backup_filename }}"` |  |
| `grafana_setup_restore_path` | `""` |  |
| `grafana_setup_backup_before_upgrade` | `true` | version migrates the schema on first start, which the old version cannot use. |
| `grafana_setup_keep_versions` | `2` | one. The default keeps the previous version for rollback. 0 disables cleanup. |
| `grafana_setup_ldap_server` | `"192.168.20.251"` | LDAP settings |
| `grafana_setup_ldap_port` | `389` |  |
| `grafana_setup_ldap_use_tls` | `false` |  |
| `grafana_setup_ldap_bind_dn` | `"CN=LDAP Bind User,OU=Service Accounts,DC=refol,DC=us"` |  |
| `grafana_setup_ldap_searchdn` | `"CN=Users,DC=refol,DC=us"` | grafana_setup_ldap_bindpassword: "See vault" |
| `grafana_setup_ldap_searchfilter` | `"(sAMAccountName=%s)"` |  |
| `grafana_setup_ldap_group_dn` | `"CN=GrafanaAdmins,CN=Users,DC=refol,DC=us"` |  |
| `grafana_setup_ldap_editor_group` | `"CN=GrafanaEditors,CN=Users,DC=refol,DC=us"` |  |
| `grafana_setup_ldap_viewer_group` | `"CN=GrafanaViewers,CN=Users,DC=refol,DC=us"` |  |
| `grafana_setup_ldap_group_searchfilter` | `"(objectClass=group)"` |  |
| `grafana_setup_ldap_group_searchdn` | `"CN=Users,DC=refol,DC=us"` |  |
| `grafana_setup_ldap_verbose_logging` | `false` | Log settings |
| `grafana_setup_log_mode` | `"console file"` |  |
| `grafana_setup_log_level` | `"info"` |  |
| `grafana_setup_log_filters` | `"ldap:info"` |  |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Update pg_hba.conf to allow password access using host ip address
- Update pg_hba.conf to allow password access using the database host ip address
- Install required packages
- Read the running Grafana version
- Back up the Grafana database before changing versions
- Check whether this Grafana version is already installed
- Download and extract Grafana
- Create symlink to Grafana installation
- Create Grafana data directory
- Create Grafana log directory
- Create Grafana plugins directory
- Create Grafana pid file directory
- Create Grafana provisioning directory
- Create Grafana provisioning/plugins directory
- Create Grafana provisioning/datasources directory
- Provision Prometheus datasource
- Deploy dashboard provisioning and files
- Create Grafana configuration directory
- Check for existing Grafana configuration
- Check for a legacy Grafana configuration
- Read existing Grafana Azure client secret
- Preserve existing Grafana Azure client secret only if grafana_setup_auth_azuread_client_secret is not set
- Copy Grafana configuration file
- Remove the legacy Grafana configuration file
- Copy Grafana LDAP settings file
- Copy Grafana defaults file
- Set ownership for Grafana directory
- Create Grafana systemd service file
- Enable and start Grafana service
- Apply pending Grafana restarts
- Wait for Grafana web site to be ready
- Restart Grafana when it is running a different version
- Wait for Grafana after the version restart
- Verify Grafana is running the configured version
- Find Grafana install directories
- Remove old Grafana install directories
- Configure Grafana update check

## 🔔 Handlers
- Restart Grafana
- Restart PostgreSQL
- Reload systemd daemon

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: grafana_setup
```