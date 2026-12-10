# 🛠️ Role: `prometheus_setup`

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Ansible >= 2.9](https://img.shields.io/badge/ansible-%3E%3D%202.9-green.svg)
![Platforms: EL | Ubuntu](https://img.shields.io/badge/platforms-EL%20|%20Ubuntu-orange.svg)

## 📖 Overview
Installs and configures a Prometheus monitoring system on Debian/Ubuntu.

## 📋 Requirements
- Minimum Ansible version: `2.9`
- Supported on: `EL` (7, 8)
- Supported on: `Ubuntu` (bionic, focal)

## ⚙️ Defaults
| Variable | Default Value | Description |
|----------|---------------|-------------|
| `prometheus_setup_version` | `3.16.0` |  |
| `prometheus_setup_check_update` | `true` |  |
| `prometheus_setup_update_health_url` | `"http://127.0.0.1:9090/api/v1/status/buildinfo"` |  |
| `prometheus_setup_update_check_script_path` | `/usr/local/bin/check_prometheus_update.sh` |  |
| `prometheus_setup_update_metrics_path` | `"{{ node_exporter_setup_textfile_collector_dir | default('/var/lib/node_exporter/textfile') }}/prometheus_update.prom"` |  |
| `prometheus_setup_update_check_minute` | `"*/30"` |  |
| `prometheus_setup_truenas_update_check` | `false` |  |
| `prometheus_setup_truenas_update_api_url` | `"wss://192.168.2.250/api/current"` |  |
| `prometheus_setup_truenas_update_client_version` | `"TS-25.10.3"` |  |
| `prometheus_setup_truenas_update_script_path` | `/usr/local/bin/check_truenas_update.py` |  |
| `prometheus_setup_truenas_update_metrics_path` | `>-` |  |
| `prometheus_setup_truenas_update_credentials_path` | `/etc/prometheus/truenas-update-api.json` |  |
| `prometheus_setup_truenas_update_check_minute` | `"*/30"` |  |
| `prometheus_setup_home` | `"/opt/prometheus"` |  |
| `prometheus_setup_data_dir` | `"/data/prometheus"` |  |
| `prometheus_setup_user` | `"{{ users_list[0].username }}"` |  |
| `prometheus_setup_group` | `"{{ users_list[0].username }}"` |  |
| `prometheus_setup_service_file` | `"/etc/systemd/system/prometheus.service"` |  |
| `prometheus_setup_binary` | `"/usr/local/bin/prometheus"` |  |
| `prometheus_setup_mode` | `"0755"` |  |
| `prometheus_setup_config_mode` | `"0644"` |  |
| `prometheus_setup_service_mode` | `"0644"` |  |
| `prometheus_setup_data_mode` | `"0755"` |  |
| `prometheus_setup_listen_address` | `"0.0.0.0:9090"` |  |
| `prometheus_setup_config_file` | `"{{ prometheus_setup_data_dir }}/etc/prometheus.yml"` |  |
| `prometheus_setup_rules_file` | `"{{ prometheus_setup_data_dir }}/etc/prometheus.rules.yml"` |  |
| `prometheus_setup_tsdb_dir` | `"{{ prometheus_setup_data_dir }}/data"` |  |
| `prometheus_setup_snapshots_dir` | `"{{ prometheus_setup_tsdb_dir }}/snapshots"` |  |
| `prometheus_setup_backup_dir` | `/nfs/backups/prometheus` |  |
| `prometheus_setup_console_templates` | `"{{ prometheus_setup_data_dir }}/consoles"` |  |
| `prometheus_setup_console_libraries` | `"{{ prometheus_setup_data_dir }}/console_libraries"` |  |
| `prometheus_setup_extra_args` | `"--web.enable-lifecycle --web.enable-admin-api"` |  |
| `prometheus_setup_skip_head` | `false` |  |
| `prometheus_setup_backup_retention_count` | `3` |  |
| `prometheus_setup_blackbox_module` | `"http_2xx"` |  |
| `prometheus_setup_blackbox_job_name` | `"blackbox_http"` |  |
| `prometheus_setup_blackbox_group_label` | `"web"` |  |
| `prometheus_setup_blackbox_targets` | `[]` |  |
| `prometheus_setup_blackbox_exporter_host` | `"{{ (groups['blackbox_exporter'] | default([]) | first) | default(groups['prometheus'][0]) }}"` |  |
| `prometheus_setup_blackbox_exporter_port` | `"{{ hostvars[prometheus_setup_blackbox_exporter_host].blackbox_exporter_port | default(9115) }}"` |  |
| `prometheus_setup_blackbox_exporter_address` | `"{{ global_ip_addresses[prometheus_setup_blackbox_exporter_host] }}:{{ prometheus_setup_blackbox_exporter_port }}"` |  |
| `prometheus_setup_postgres_exporter_job_name` | `"postgres_exporter"` |  |
| `prometheus_setup_pve_exporter_job_name` | `"pve_exporter"` |  |
| `prometheus_setup_pve_exporter_module` | `"local"` |  |
| `prometheus_setup_pve_exporter_target` | `"localhost"` |  |
| `prometheus_setup_node_exporter_port` | `9200` |  |
| `prometheus_setup_node_exporter_pve_port` | `9100` |  |
| `prometheus_setup_nginx_exporter_port` | `9113` |  |
| `prometheus_setup_postgres_exporter_port` | `9187` |  |
| `prometheus_setup_pve_exporter_port` | `9221` |  |
| `prometheus_setup_ceph_job_name` | `"ceph"` |  |
| `prometheus_setup_ceph_port` | `9283` |  |
| `prometheus_setup_ceph_alerts_enabled` | `true` | deploy_prometheus.yml normally runs with only the prometheus inventory. |
| `prometheus_setup_pihole_exporter_job_name` | `"pihole_exporter"` |  |
| `prometheus_setup_pihole_exporter_port` | `9617` |  |
| `prometheus_setup_pihole_alerts_enabled` | `true` | Render the pihole alert group in prometheus.rules.yml. |
| `prometheus_setup_remove_instances` | `[]` |  |
| `prometheus_setup_remove_targets` | `[]` |  |
| `prometheus_setup_remove_jobs` | `` |  |
| `prometheus_setup_remove_reload_url` | `"http://localhost:9090/-/reload"` |  |
| `prometheus_setup_service_path_services` | `"{{ service_path_services | default([]) }}"` | Service request-path probes (Service Path dashboard). Targets are generated from service_path_services. |
| `prometheus_setup_service_path_job_name` | `"service_path"` |  |
| `prometheus_setup_service_path_scrape_interval` | `"30s"` |  |
| `prometheus_setup_service_path_scrape_timeout` | `"15s"` |  |
| `prometheus_setup_service_path_slow_seconds` | `2` | Probes slower than this (probe_duration_seconds) mark a hop as degraded. |
| `prometheus_setup_service_path_public_resolvers` | `` | Public resolvers used for the external DNS check and to discover the Cloudflare edge IP at deploy time. |
| `prometheus_setup_service_path_doh_url` | `"https://cloudflare-dns.com/dns-query"` |  |
| `prometheus_setup_service_path_internal_dns_hosts` | `` | Internal (split DNS) resolvers, by inventory hostname. |
| `prometheus_setup_service_path_front_proxy` | `"{{ groups['rproxy_main'] | default([]) | first | default('') }}"` |  |
| `prometheus_setup_service_path_back_proxy_primary` | `"{{ groups['rproxy_primary'] | default([]) | first | default('') }}"` |  |
| `prometheus_setup_service_path_back_proxy_standby` | `"{{ groups['rproxy_secondary'] | default([]) | first | default('') }}"` |  |
| `prometheus_setup_service_path_front_proxy_port` | `443` |  |
| `prometheus_setup_service_path_back_proxy_port` | `80` |  |
| `prometheus_setup_service_path_rules_enabled` | `true` |  |

## 📦 Vars
_No constant variables found._

## 📑 Tasks
- Download and Extract Prometheus
- Create symlink for Prometheus
- Set ownership for Prometheus directory
- Copy Prometheus binary to /usr/local/bin
- Create Prometheus data directory
- Create Prometheus TSDB directory
- Create Prometheus etc directory
- Create Prometheus consoles directory
- Create Prometheus console_libraries directory
- Render Prometheus configuration preserving existing scrape targets
- Copy Prometheus rule file
- Prepare local snapshot staging and NFS backups
- Create Prometheus systemd service file
- Enable and start Prometheus service
- Configure Prometheus update check
- Configure TrueNAS update check

## 🔔 Handlers
- Reload systemd daemon
- Restart Prometheus service
- Reload Prometheus configuration
- Validate Prometheus rules with promtool

## 🔗 Dependencies
_No dependencies listed._

## 🚀 Example Usage
```yaml
- hosts: all
  roles:
    - role: prometheus_setup
```