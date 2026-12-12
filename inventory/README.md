# 🧭 Inventory Index

| Inventory | Description |
|-----------|-------------|
| [`ad`](../docs/inventory/ad.md) | Inventory for `ad` hosts |
| [`ansible`](../docs/inventory/ansible.md) | Inventory for `ansible` hosts |
| [`dns`](../docs/inventory/dns.md) | Inventory for `dns` hosts |
| [`ecube`](../docs/inventory/ecube.md) | Inventory for `ecube` hosts |
| [`fproxy`](../docs/inventory/fproxy.md) | Inventory for `fproxy` hosts |
| [`grafana`](../docs/inventory/grafana.md) | Inventory for `grafana` hosts |
| [`graphite`](../docs/inventory/graphite.md) | Inventory for `graphite` hosts |
| [`ha`](../docs/inventory/ha.md) | Inventory for `ha` hosts |
| [`jenkins`](../docs/inventory/jenkins.md) | Inventory for `jenkins` hosts |
| [`loki`](../docs/inventory/loki.md) | Inventory for `loki` hosts |
| [`magyartv`](../docs/inventory/magyartv.md) | Inventory for `magyartv` hosts |
| [`minecraft`](../docs/inventory/minecraft.md) | Inventory for `minecraft` hosts |
| [`ombi`](../docs/inventory/ombi.md) | Inventory for `ombi` hosts |
| [`pg`](../docs/inventory/pg.md) | Inventory for `pg` hosts |
| [`plex`](../docs/inventory/plex.md) | Inventory for `plex` hosts |
| [`prometheus`](../docs/inventory/prometheus.md) | Inventory for `prometheus` hosts |
| [`pve`](../docs/inventory/pve.md) | Inventory for `pve` hosts |
| [`pxe`](../docs/inventory/pxe.md) | Inventory for `pxe` hosts |
| [`redmine`](../docs/inventory/redmine.md) | Inventory for `redmine` hosts |
| [`rosie`](../docs/inventory/rosie.md) | Inventory for `rosie` hosts |
| [`rproxy`](../docs/inventory/rproxy.md) | Inventory for `rproxy` hosts |
| [`semaphore`](../docs/inventory/semaphore.md) | Inventory for `semaphore` hosts |
| [`services`](../docs/inventory/services.md) | Inventory for `services` hosts |
| [`synology`](../docs/inventory/synology.md) | Inventory for `synology` hosts |
| [`tautulli`](../docs/inventory/tautulli.md) | Inventory for `tautulli` hosts |
| [`template`](../docs/inventory/template.md) | Inventory for `template` hosts |
| [`terraform`](../docs/inventory/terraform.md) | Inventory for `terraform` hosts |
| [`test`](../docs/inventory/test.md) | Inventory for `test` hosts |
| [`truenas`](../docs/inventory/truenas.md) | Inventory for `truenas` hosts |
| [`util`](../docs/inventory/util.md) | Inventory for `util` hosts |

## 🖥 Global Host Index
| Host | Inventories | Groups |
|------|-------------|--------|
| `ad0` | [`ad`](../docs/inventory/ad.md) | cname, dc_master, vms |
| `ansible-0` | [`dns`](../docs/inventory/dns.md), [`ansible`](../docs/inventory/ansible.md) | azure_cli, docker, gh_cli, node_exporter, ruby, vault_clients, vms |
| `ansible-1` | [`ansible`](../docs/inventory/ansible.md) | azure_cli, code_server, docker, entra_id, gh_cli, nginx, node_exporter, ruby, vms, vscode |
| `ansible-2` | [`ansible`](../docs/inventory/ansible.md) | baremetal |
| `books-0` | [`services`](../docs/inventory/services.md) | autofs, calibre, calibreweb, cname, entra_id, lazylibrarian, linux, vms |
| `dns-0` | [`dns`](../docs/inventory/dns.md) | dns, linux, node_exporter, pihole_exporter, python, secondary_dns, unbound, vms |
| `dns-1` | [`dns`](../docs/inventory/dns.md) | baremetal, cname, dns, docker, linux, node_exporter, omada, pihole_exporter, primary_dns, pxe_client, python, unbound, vault_servers, vpn |
| `ecube-0` | [`ecube`](../docs/inventory/ecube.md) | ecube, linux, pgdb, python, removable, vms |
| `ecube-1` | [`ecube`](../docs/inventory/ecube.md) | ecube, ecube_demo, linux, pgdb, python, removable, vms |
| `ecube-2` | [`rosie`](../docs/inventory/rosie.md), [`ecube`](../docs/inventory/ecube.md) | baremetal, cname, docker, linux, pgdb, python, rosie |
| `fproxy-0` | [`fproxy`](../docs/inventory/fproxy.md) | fproxy, python, vms |
| `grafana-0` | [`grafana`](../docs/inventory/grafana.md) | autofs, cname, grafana, linux, node_exporter, python, removable, vms |
| `graphite-0` | [`graphite`](../docs/inventory/graphite.md) | graphite, nginx_setup_proxy, pgdb, python, vms |
| `ha-0` | [`ha`](../docs/inventory/ha.md) | home_assistant, vms |
| `jenkins-0` | [`jenkins`](../docs/inventory/jenkins.md) | cname, jenkins, python, removable, vms |
| `lidarr-0` | [`services`](../docs/inventory/services.md) | autofs, cname, entra_id, lidarr, linux, vms |
| `loki-0` | [`loki`](../docs/inventory/loki.md) | linux, loki, python, vms |
| `magyartv-0` | [`magyartv`](../docs/inventory/magyartv.md) | cname, magyartv, node_exporter, python, vms |
| `minecraft-1` | [`minecraft`](../docs/inventory/minecraft.md) | bedrock, cname, linux, node_exporter, python, vms |
| `ombi-0` | [`ombi`](../docs/inventory/ombi.md), [`magyartv`](../docs/inventory/magyartv.md) | autofs, cname, linux, node_exporter, pgclient, python, vms |
| `pg-0` | [`pg`](../docs/inventory/pg.md), [`ombi`](../docs/inventory/ombi.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-1` | [`services`](../docs/inventory/services.md), [`pg`](../docs/inventory/pg.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-2` | [`redmine`](../docs/inventory/redmine.md), [`pg`](../docs/inventory/pg.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-3` | [`pg`](../docs/inventory/pg.md), [`semaphore`](../docs/inventory/semaphore.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-4` | [`pg`](../docs/inventory/pg.md), [`grafana`](../docs/inventory/grafana.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `plex-0` | [`plex`](../docs/inventory/plex.md) | autofs, baremetal, cname, docker, lamp, linux, node_exporter, plex, plex_exporter, pxe_client, python, wikipedia |
| `prometheus-0` | [`tautulli`](../docs/inventory/tautulli.md), [`redmine`](../docs/inventory/redmine.md), [`rproxy`](../docs/inventory/rproxy.md), [`pg`](../docs/inventory/pg.md), [`plex`](../docs/inventory/plex.md), [`prometheus`](../docs/inventory/prometheus.md), [`dns`](../docs/inventory/dns.md), [`ombi`](../docs/inventory/ombi.md), [`ansible`](../docs/inventory/ansible.md), [`pve`](../docs/inventory/pve.md), [`magyartv`](../docs/inventory/magyartv.md), [`minecraft`](../docs/inventory/minecraft.md), [`grafana`](../docs/inventory/grafana.md), [`services`](../docs/inventory/services.md), [`semaphore`](../docs/inventory/semaphore.md) | alertmanager, autofs, blackbox_exporter, cname, entra_id, linux, node_exporter, prometheus, python, vms |
| `pve-0` | [`pve`](../docs/inventory/pve.md) | ceph_nodes, cname, pvenodes |
| `pve-1` | [`pve`](../docs/inventory/pve.md) | ceph_nodes, pvenodes |
| `pve-2` | [`pve`](../docs/inventory/pve.md) | ceph_nodes, cname, pvenodes, template |
| `pxe-0` | [`pxe`](../docs/inventory/pxe.md), [`dns`](../docs/inventory/dns.md), [`plex`](../docs/inventory/plex.md) | pxe, vms |
| `radarr-0` | [`services`](../docs/inventory/services.md) | autofs, cname, entra_id, linux, radarr, vms |
| `redmine-0` | [`redmine`](../docs/inventory/redmine.md) | autofs, cname, linux, node_exporter, redmine, removable, ruby |
| `rproxy-0` | [`tautulli`](../docs/inventory/tautulli.md), [`redmine`](../docs/inventory/redmine.md), [`ad`](../docs/inventory/ad.md), [`rproxy`](../docs/inventory/rproxy.md), [`plex`](../docs/inventory/plex.md), [`synology`](../docs/inventory/synology.md), [`prometheus`](../docs/inventory/prometheus.md), [`ombi`](../docs/inventory/ombi.md), [`ansible`](../docs/inventory/ansible.md), [`pve`](../docs/inventory/pve.md), [`truenas`](../docs/inventory/truenas.md), [`ecube`](../docs/inventory/ecube.md), [`magyartv`](../docs/inventory/magyartv.md), [`grafana`](../docs/inventory/grafana.md), [`services`](../docs/inventory/services.md), [`jenkins`](../docs/inventory/jenkins.md), [`semaphore`](../docs/inventory/semaphore.md) | certbot, certs, cname, linux, node_exporter, oauth2_proxy, python, redis, rproxy_main, vms |
| `rproxy-1` | [`tautulli`](../docs/inventory/tautulli.md), [`redmine`](../docs/inventory/redmine.md), [`ad`](../docs/inventory/ad.md), [`rproxy`](../docs/inventory/rproxy.md), [`plex`](../docs/inventory/plex.md), [`synology`](../docs/inventory/synology.md), [`prometheus`](../docs/inventory/prometheus.md), [`ombi`](../docs/inventory/ombi.md), [`ansible`](../docs/inventory/ansible.md), [`pve`](../docs/inventory/pve.md), [`truenas`](../docs/inventory/truenas.md), [`ecube`](../docs/inventory/ecube.md), [`magyartv`](../docs/inventory/magyartv.md), [`grafana`](../docs/inventory/grafana.md), [`services`](../docs/inventory/services.md), [`jenkins`](../docs/inventory/jenkins.md), [`semaphore`](../docs/inventory/semaphore.md) | linux, node_exporter, python, rproxy_primary, vms |
| `rproxy-2` | [`tautulli`](../docs/inventory/tautulli.md), [`redmine`](../docs/inventory/redmine.md), [`ad`](../docs/inventory/ad.md), [`rproxy`](../docs/inventory/rproxy.md), [`plex`](../docs/inventory/plex.md), [`synology`](../docs/inventory/synology.md), [`prometheus`](../docs/inventory/prometheus.md), [`ombi`](../docs/inventory/ombi.md), [`ansible`](../docs/inventory/ansible.md), [`pve`](../docs/inventory/pve.md), [`truenas`](../docs/inventory/truenas.md), [`ecube`](../docs/inventory/ecube.md), [`magyartv`](../docs/inventory/magyartv.md), [`grafana`](../docs/inventory/grafana.md), [`services`](../docs/inventory/services.md), [`jenkins`](../docs/inventory/jenkins.md), [`semaphore`](../docs/inventory/semaphore.md) | linux, node_exporter, python, rproxy_secondary, vms |
| `sabnzbd-0` | [`services`](../docs/inventory/services.md) | autofs, cname, entra_id, linux, sabnzbd, vms |
| `semaphore-0` | [`semaphore`](../docs/inventory/semaphore.md) | ansible, autofs, azure_cli, cname, entra_id, linux, nginx, node_exporter, pgclient, python, semaphore, vms |
| `sonarr-0` | [`services`](../docs/inventory/services.md) | autofs, cname, entra_id, linux, sonarr, vms |
| `synology-0` | [`synology`](../docs/inventory/synology.md) | cname, synology |
| `tautulli-0` | [`tautulli`](../docs/inventory/tautulli.md) | cname, linux, node_exporter, python, vms |
| `terraform-0` | [`terraform`](../docs/inventory/terraform.md) | vms |
| `test-0` | [`test`](../docs/inventory/test.md) | linux, python, removable, vms |
| `truenas-01` | [`truenas`](../docs/inventory/truenas.md) | cname, nginx, truenas |
| `ubu24-template` | [`template`](../docs/inventory/template.md) | removable, ubuntu24 |
| `util-0` | [`util`](../docs/inventory/util.md) | linux |
| `w11b-template` | [`template`](../docs/inventory/template.md) | removable, win11 |

## ⚠️ Duplicate Hosts
| `w11b-template` | [`template`](template.md) | removable, win11 |