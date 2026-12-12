# 🧭 Inventory Index

| Inventory | Description |
|-----------|-------------|
| [`ad`](ad.md) | Inventory for `ad` hosts |
| [`ansible`](ansible.md) | Inventory for `ansible` hosts |
| [`dns`](dns.md) | Inventory for `dns` hosts |
| [`ecube`](ecube.md) | Inventory for `ecube` hosts |
| [`fproxy`](fproxy.md) | Inventory for `fproxy` hosts |
| [`grafana`](grafana.md) | Inventory for `grafana` hosts |
| [`graphite`](graphite.md) | Inventory for `graphite` hosts |
| [`ha`](ha.md) | Inventory for `ha` hosts |
| [`jenkins`](jenkins.md) | Inventory for `jenkins` hosts |
| [`loki`](loki.md) | Inventory for `loki` hosts |
| [`magyartv`](magyartv.md) | Inventory for `magyartv` hosts |
| [`minecraft`](minecraft.md) | Inventory for `minecraft` hosts |
| [`ombi`](ombi.md) | Inventory for `ombi` hosts |
| [`pg`](pg.md) | Inventory for `pg` hosts |
| [`plex`](plex.md) | Inventory for `plex` hosts |
| [`prometheus`](prometheus.md) | Inventory for `prometheus` hosts |
| [`pve`](pve.md) | Inventory for `pve` hosts |
| [`pxe`](pxe.md) | Inventory for `pxe` hosts |
| [`redmine`](redmine.md) | Inventory for `redmine` hosts |
| [`rosie`](rosie.md) | Inventory for `rosie` hosts |
| [`rproxy`](rproxy.md) | Inventory for `rproxy` hosts |
| [`semaphore`](semaphore.md) | Inventory for `semaphore` hosts |
| [`services`](services.md) | Inventory for `services` hosts |
| [`synology`](synology.md) | Inventory for `synology` hosts |
| [`tautulli`](tautulli.md) | Inventory for `tautulli` hosts |
| [`template`](template.md) | Inventory for `template` hosts |
| [`terraform`](terraform.md) | Inventory for `terraform` hosts |
| [`test`](test.md) | Inventory for `test` hosts |
| [`truenas`](truenas.md) | Inventory for `truenas` hosts |
| [`util`](util.md) | Inventory for `util` hosts |

## 🖥 Global Host Index
| Host | Inventories | Groups |
|------|-------------|--------|
| `ad0` | [`ad`](ad.md) | cname, dc_master, vms |
| `ansible-0` | [`dns`](dns.md), [`ansible`](ansible.md) | azure_cli, docker, gh_cli, node_exporter, ruby, vault_clients, vms |
| `ansible-1` | [`ansible`](ansible.md) | azure_cli, code_server, docker, entra_id, gh_cli, nginx, node_exporter, ruby, vms, vscode |
| `ansible-2` | [`ansible`](ansible.md) | baremetal |
| `books-0` | [`services`](services.md) | autofs, calibre, calibreweb, cname, entra_id, lazylibrarian, linux, vms |
| `dns-0` | [`dns`](dns.md) | dns, linux, node_exporter, pihole_exporter, python, secondary_dns, unbound, vms |
| `dns-1` | [`dns`](dns.md) | baremetal, cname, dns, docker, linux, node_exporter, omada, pihole_exporter, primary_dns, pxe_client, python, unbound, vault_servers, vpn |
| `ecube-0` | [`ecube`](ecube.md) | ecube, linux, pgdb, python, removable, vms |
| `ecube-1` | [`ecube`](ecube.md) | ecube, ecube_demo, linux, pgdb, python, removable, vms |
| `ecube-2` | [`ecube`](ecube.md), [`rosie`](rosie.md) | baremetal, cname, docker, linux, pgdb, python, rosie |
| `fproxy-0` | [`fproxy`](fproxy.md) | fproxy, python, vms |
| `grafana-0` | [`grafana`](grafana.md) | autofs, cname, grafana, linux, node_exporter, python, removable, vms |
| `graphite-0` | [`graphite`](graphite.md) | graphite, nginx_setup_proxy, pgdb, python, vms |
| `ha-0` | [`ha`](ha.md) | home_assistant, vms |
| `jenkins-0` | [`jenkins`](jenkins.md) | cname, jenkins, python, removable, vms |
| `lidarr-0` | [`services`](services.md) | autofs, cname, entra_id, lidarr, linux, vms |
| `loki-0` | [`loki`](loki.md) | linux, loki, python, vms |
| `magyartv-0` | [`magyartv`](magyartv.md) | cname, magyartv, node_exporter, python, vms |
| `minecraft-1` | [`minecraft`](minecraft.md) | bedrock, cname, linux, node_exporter, python, vms |
| `ombi-0` | [`magyartv`](magyartv.md), [`ombi`](ombi.md) | autofs, cname, linux, node_exporter, pgclient, python, vms |
| `pg-0` | [`pg`](pg.md), [`ombi`](ombi.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-1` | [`services`](services.md), [`pg`](pg.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-2` | [`redmine`](redmine.md), [`pg`](pg.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-3` | [`semaphore`](semaphore.md), [`pg`](pg.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `pg-4` | [`pg`](pg.md), [`grafana`](grafana.md) | autofs, node_exporter, pgdb, postgres_exporter, python, vms |
| `plex-0` | [`plex`](plex.md) | autofs, baremetal, cname, docker, lamp, linux, node_exporter, plex, plex_exporter, pxe_client, python, wikipedia |
| `prometheus-0` | [`prometheus`](prometheus.md), [`pve`](pve.md), [`semaphore`](semaphore.md), [`pg`](pg.md), [`plex`](plex.md), [`grafana`](grafana.md), [`ansible`](ansible.md), [`dns`](dns.md), [`redmine`](redmine.md), [`services`](services.md), [`minecraft`](minecraft.md), [`tautulli`](tautulli.md), [`magyartv`](magyartv.md), [`ombi`](ombi.md), [`rproxy`](rproxy.md) | alertmanager, autofs, blackbox_exporter, cname, entra_id, linux, node_exporter, prometheus, python, vms |
| `pve-0` | [`pve`](pve.md) | ceph_nodes, cname, pvenodes |
| `pve-1` | [`pve`](pve.md) | ceph_nodes, pvenodes |
| `pve-2` | [`pve`](pve.md) | ceph_nodes, cname, pvenodes, template |
| `pxe-0` | [`dns`](dns.md), [`pxe`](pxe.md), [`plex`](plex.md) | pxe, vms |
| `radarr-0` | [`services`](services.md) | autofs, cname, entra_id, linux, radarr, vms |
| `redmine-0` | [`redmine`](redmine.md) | autofs, cname, linux, node_exporter, redmine, removable, ruby |
| `rproxy-0` | [`prometheus`](prometheus.md), [`pve`](pve.md), [`truenas`](truenas.md), [`ecube`](ecube.md), [`plex`](plex.md), [`jenkins`](jenkins.md), [`grafana`](grafana.md), [`synology`](synology.md), [`ad`](ad.md), [`semaphore`](semaphore.md), [`ansible`](ansible.md), [`redmine`](redmine.md), [`services`](services.md), [`tautulli`](tautulli.md), [`magyartv`](magyartv.md), [`ombi`](ombi.md), [`rproxy`](rproxy.md) | certbot, certs, cname, linux, node_exporter, oauth2_proxy, python, redis, rproxy_main, vms |
| `rproxy-1` | [`prometheus`](prometheus.md), [`pve`](pve.md), [`truenas`](truenas.md), [`ecube`](ecube.md), [`plex`](plex.md), [`jenkins`](jenkins.md), [`grafana`](grafana.md), [`synology`](synology.md), [`ad`](ad.md), [`semaphore`](semaphore.md), [`ansible`](ansible.md), [`redmine`](redmine.md), [`services`](services.md), [`tautulli`](tautulli.md), [`magyartv`](magyartv.md), [`ombi`](ombi.md), [`rproxy`](rproxy.md) | linux, node_exporter, python, rproxy_primary, vms |
| `rproxy-2` | [`prometheus`](prometheus.md), [`pve`](pve.md), [`truenas`](truenas.md), [`ecube`](ecube.md), [`plex`](plex.md), [`jenkins`](jenkins.md), [`grafana`](grafana.md), [`synology`](synology.md), [`ad`](ad.md), [`semaphore`](semaphore.md), [`ansible`](ansible.md), [`redmine`](redmine.md), [`services`](services.md), [`tautulli`](tautulli.md), [`magyartv`](magyartv.md), [`ombi`](ombi.md), [`rproxy`](rproxy.md) | linux, node_exporter, python, rproxy_secondary, vms |
| `sabnzbd-0` | [`services`](services.md) | autofs, cname, entra_id, linux, sabnzbd, vms |
| `semaphore-0` | [`semaphore`](semaphore.md) | ansible, autofs, azure_cli, cname, entra_id, linux, nginx, node_exporter, pgclient, python, semaphore, vms |
| `sonarr-0` | [`services`](services.md) | autofs, cname, entra_id, linux, sonarr, vms |
| `synology-0` | [`synology`](synology.md) | cname, synology |
| `tautulli-0` | [`tautulli`](tautulli.md) | cname, linux, node_exporter, python, vms |
| `terraform-0` | [`terraform`](terraform.md) | vms |
| `test-0` | [`test`](test.md) | linux, python, removable, vms |
| `truenas-01` | [`truenas`](truenas.md) | cname, nginx, truenas |
| `ubu24-template` | [`template`](template.md) | removable, ubuntu24 |
| `util-0` | [`util`](util.md) | linux |
| `w11b-template` | [`template`](template.md) | removable, win11 |

## ⚠️ Duplicate Hosts
> **📌 Note – Duplicate Hosts**
>
> Hosts appearing in multiple inventories may have conflicting variables or group memberships. Contributors should review these cases and consider refactoring to maintain a single authoritative definition per host.
> Use `--strict` mode to enforce uniqueness.
