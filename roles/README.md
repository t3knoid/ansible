# 📚 Roles

| Role | Description |
|------|-------------|
| [`ad`](../docs/roles/ad.md) | Installs the required packages in order for a node to join an active directory domain. Use the user ansible (e.g. -u ansible) when using this role |
| [`alertmanager_setup`](../docs/roles/alertmanager_setup.md) | Installs AlertManager. |
| [`ansible_node`](../docs/roles/ansible_node.md) | Configures a node to be used as an Ansible control node. |
| [`ansible_setup`](../docs/roles/ansible_setup.md) | Provides tasks to install and configure Ansible on a control node. |
| [`autofs`](../docs/roles/autofs.md) | Installs and configures autofs on Debian/Ubuntu. |
| [`aws_cli`](../docs/roles/aws_cli.md) | Installs and configures AWS CLI. |
| [`azure_cli_setup`](../docs/roles/azure_cli_setup.md) | Installs Microsoft Azure CLI |
| [`azure_ps_setup`](../docs/roles/azure_ps_setup.md) | Installs Microsoft Azure PowerShell |
| [`bedrock_setup`](../docs/roles/bedrock_setup.md) | Installs Minecraft Bedrock Server on Linux systems. |
| [`blackbox_exporter_setup`](../docs/roles/blackbox_exporter_setup.md) | Install and configure Prometheus Blackbox Exporter for probing web services. |
| [`calibre_setup`](../docs/roles/calibre_setup.md) | Installs and configures Calibre eBook management software. It uses a Docker image distributed by [linuxserver](https://hub.docker.com/r/linuxserver/calibre). |
| [`calibreweb_setup`](../docs/roles/calibreweb_setup.md) | Installs and configures Calibre-Web, a web-based eBook management application. It uses a Docker image distributed by [linuxserver](https://hub.docker.com/r/linuxserver/calibre-web). |
| [`certbot_setup`](../docs/roles/certbot_setup.md) | It deploys certbot following instructions documented in https://certbot.eff.org/instructions?ws=nginx&os=pip. Target hosts must be in a group named *[certbot]* in its inventory. Certbot is used to obtain SSL/TLS certificates from Let's Encrypt. |
| [`certs`](../docs/roles/certs.md) | Provides tasks to request and renew SSL/TLS certificates from Let's Encrypt. It also provides tasks to stage certificates for eventual use by the Nginx reverse proxy and other services. |
| [`cloudflare_dns`](../docs/roles/cloudflare_dns.md) | Manages public Cloudflare CNAME records for reverse proxy sites. Record names come from rproxy_setup_sites server_name values. Runs against the Cloudflare API from the controller. |
| [`cloudinit`](../docs/roles/cloudinit.md) | Provides tasks to create a virtual machine with cloud-init support. |
| [`code_server`](../docs/roles/code_server.md) | Installs and configures code server. |
| [`disks`](../docs/roles/disks.md) | Prepares an attached disk by formatting and mounting to a defined mountpoint. Removes mounts from fstab that is associated with a none existing device. |
| [`docker_service_deploy`](../docs/roles/docker_service_deploy.md) | Ansible role to deploy and manage Docker services using Docker Compose, with configuration templating and optional pre/post deployment hooks. This role is designed to be reusable for various Docker services. |
| [`docker_setup`](../docs/roles/docker_setup.md) | Installs Docker and Docker Compose on Debian/Ubuntu systems. |
| [`ecube_setup`](../docs/roles/ecube_setup.md) | Installs ECUBE from GitHub Releases using the upstream Linux installer. |
| [`elasticsearch_setup`](../docs/roles/elasticsearch_setup.md) | Install and configure Elasticsearch on Debian/Ubuntu |
| [`entra_id_oauth2`](../docs/roles/entra_id_oauth2.md) | Configures entra_id settings for oAuth2-enabled sites. |
| [`fstab`](../docs/roles/fstab.md) | Manage fstab entries on Debian/Ubuntu. |
| [`geyser_setup`](../docs/roles/geyser_setup.md) | Installs and configures GeyserMC on Debian/Ubuntu systems as documented at https://geysermc.org/wiki/geyser/setup/?host=self&platform=standalone |
| [`gh_cli_setup`](../docs/roles/gh_cli_setup.md) | Install GitHub CLI (gh) on Debian/Ubuntu |
| [`global`](../docs/roles/global.md) | Provides global defaults common to all roles. It provides the IP definition of each host in the datacenter. Every host must be defined here with its corresponding IP address. Other global variables are also defined here. |
| [`grafana_setup`](../docs/roles/grafana_setup.md) | Install and configure Grafana on Debian/Ubuntu |
| [`graphite_setup`](../docs/roles/graphite_setup.md) | Installs and configures Graphite on Debian/Ubuntu systems. |
| [`home_assistant_setup`](../docs/roles/home_assistant_setup.md) | Installs Home Assistant using its QCOW2 image on a Proxmox VE host. |
| [`ipsec_vpn_server_setup`](../docs/roles/ipsec_vpn_server_setup.md) | Installs and configures the hwdsl2 IPsec VPN server Docker container, including vpn.env and docker-compose configuration. |
| [`java_setup`](../docs/roles/java_setup.md) | Installs and configures Java on Debian/Ubuntu systems. |
| [`jenkins_setup`](../docs/roles/jenkins_setup.md) | Installs and configures Jenkins on Debian/Ubuntu systems. |
| [`jsvc_setup`](../docs/roles/jsvc_setup.md) | Builds and installs Apache Commons Daemon JSVC from source. |
| [`lamp_setup`](../docs/roles/lamp_setup.md) | Install and configure LAMP on Debian/Ubuntu. |
| [`lazylibrarian_setup`](../docs/roles/lazylibrarian_setup.md) | Installs and configures LazyLibrarian on Debian/Ubuntu systems. It uses a Docker image distributed by [linuxserver](https://hub.docker.com/r/linuxserver/lazylibrarian). |
| [`lidarr_setup`](../docs/roles/lidarr_setup.md) | Installs and configures Lidarr on Debian/Ubuntu systems. It uses a container distributed by [linuxserver](https://hub.docker.com/r/linuxserver/lidarr). |
| [`linux`](../docs/roles/linux.md) | Provides common Linux host management tasks. |
| [`loki_setup`](../docs/roles/loki_setup.md) | Install and configure Grafana Loki using the upstream release archive. |
| [`magyartv_setup`](../docs/roles/magyartv_setup.md) | Installs MagyarTV natively (git checkout, Python virtualenv, ffmpeg and a hardened systemd unit) following https://github.com/t3knoid/MagyarTV/blob/master/docs/deployment.md#native-install-on-ubuntu-no-docker. Requires Python 3.12 or newer on the target. |
| [`mediawiki_setup`](../docs/roles/mediawiki_setup.md) | Installs and configures MediaWiki on Ubuntu systems. |
| [`minecraft_setup`](../docs/roles/minecraft_setup.md) | Installs Minecraft Server on Ubuntu and Debian systems (https://www.minecraft.net/en-us/download/server). |
| [`mongodb_setup`](../docs/roles/mongodb_setup.md) | Installs [MongoDB](https://www.mongodb.com/docs/manual/tutorial/install-mongodb-on-ubuntu/). |
| [`nebulasync_setup`](../docs/roles/nebulasync_setup.md) | Installs nebula-sync as documented in its [GitHub page](https://github.com/lovelaze/nebula-sync?tab=readme-ov-file#installation). This role requires that pi-hole role is configured on the target host. The target host is assumed to be the first host listed in the "primary_dns" inventory group. |
| [`nginx_prometheus_exporter_setup`](../docs/roles/nginx_prometheus_exporter_setup.md) | Install and configure nginx-prometheus-exporter for local NGINX status scraping. |
| [`nginx_setup`](../docs/roles/nginx_setup.md) | Installs the nginx service. |
| [`nginxlog_exporter_setup`](../docs/roles/nginxlog_exporter_setup.md) | Export per-domain reverse proxy request metrics from privacy-preserving nginx access logs. |
| [`node_exporter_setup`](../docs/roles/node_exporter_setup.md) | Installs Prometheus Node Exporter |
| [`oauth2_proxy_setup`](../docs/roles/oauth2_proxy_setup.md) | Install and configure OAuth2 Proxy. |
| [`oc_setup`](../docs/roles/oc_setup.md) | Install and configure TP-Link Omada Controller on Ubuntu systems. |
| [`ombi_setup`](../docs/roles/ombi_setup.md) | Ombi Setup installs and configures an Ombi Docker container. It uses a Docker image distributed by [linuxserver](https://hub.docker.com/r/linuxserver/ombi) |
| [`openvpn_setup`](../docs/roles/openvpn_setup.md) | Installs and configures an OpenVPN client with optional fail-closed egress rules for the forward proxy host; expects inventory or environment-provided credentials, CA certificate, and remote server, applies IPv4 OUTPUT fail-closed rules, and resolves the VPN endpoint at deploy time |
| [`pbs`](../docs/roles/pbs.md) | Installs and configures Proxmox Backup Server on Ubuntu systems. |
| [`pihole`](../docs/roles/pihole.md) | Installs and configures Pi-hole on Ubuntu systems (https://pi-hole.net/). Provides tasks to manage Pi-hole settings and configurations. |
| [`pihole_exporter_setup`](../docs/roles/pihole_exporter_setup.md) | Install and configure eko/pihole-exporter for Pi-hole v6 monitoring. |
| [`playwright`](../docs/roles/playwright.md) | Installs playwright. |
| [`plex_exporter_setup`](../docs/roles/plex_exporter_setup.md) | Deploy Prometheus Plex Exporter as a Docker service. |
| [`plex_setup`](../docs/roles/plex_setup.md) | Installs Plex Media Server. |
| [`postgres_exporter_setup`](../docs/roles/postgres_exporter_setup.md) | Install and configure postgres_exporter for PostgreSQL monitoring. |
| [`postgresql_setup`](../docs/roles/postgresql_setup.md) | Installs PostgreSQL. |
| [`prometheus_setup`](../docs/roles/prometheus_setup.md) | Installs and configures a Prometheus monitoring system on Debian/Ubuntu. |
| [`pve`](../docs/roles/pve.md) | Contains tasks to manage the Proxmox Virtual Environment |
| [`pve_exporter_setup`](../docs/roles/pve_exporter_setup.md) | Install and configure prometheus-pve-exporter for Proxmox VE monitoring. |
| [`pxeserver_setup`](../docs/roles/pxeserver_setup.md) | The pxeserver_setup role is used to install and configure a [PXE server](https://ubuntu.com/server/docs/how-to-netboot-the-server-installer-on-amd64). For this to work under TP-Link Omada router, enable the "Legal DHCP Servers" setting and set it to the PXE server IP address. |
| [`python3`](../docs/roles/python3.md) | Installs Python 3 from the Python Software Foundation (PSF) repository. There is also an alternate option is to compile Python 3 from source. |
| [`radarr_setup`](../docs/roles/radarr_setup.md) | Installs and configures a Radarr Docker container. It uses an image distributed by [linuxserver](https://hub.docker.com/r/linuxserver/radarr). |
| [`recipepicker_editor`](../docs/roles/recipepicker_editor.md) | Primes the Recipe Picker editor on Azure Static Web Apps from its Bicep template. |
| [`redis_setup`](../docs/roles/redis_setup.md) | Installs and configures Redis. |
| [`redmine_setup`](../docs/roles/redmine_setup.md) | Redmine Setup installs and configures an [Redmine](https://www.redmine.org/). The installation instructions are taken directly from [Redmine's installation guide](https://www.redmine.org/projects/redmine/wiki/RedmineInstall) and adapting [redmineadvisor.com's instructions](https://www.redmineadvisor.com/articles/6_0/install/ubuntu24/) on installing Redmine in Ubuntu 24. |
| [`rproxy_setup`](../docs/roles/rproxy_setup.md) | rproxy_setup configures reverse proxy with failover support using nginx. This role requires at least three hosts to be defined. One host is configure as the main frontend proxy, the other two acts as the primary and secondary proxy. |
| [`ruby_setup`](../docs/roles/ruby_setup.md) | The ruby_setup role builds and install Ruby from it's [https://www.ruby-lang.org/en/downloads/](source code). |
| [`sabnzbd_setup`](../docs/roles/sabnzbd_setup.md) | Installs and configures a Sabnzbd Docker container. It uses a Docker image distributed by [linuxserver](https://hub.docker.com/r/linuxserver/sabnzbd). |
| [`semaphoreui_setup`](../docs/roles/semaphoreui_setup.md) | Installs and configures [Semaphore UI](https://docs.semaphoreui.com/) with optional Entra ID OIDC integration. |
| [`sonarr_setup`](../docs/roles/sonarr_setup.md) | Installs and configures a Sonarr Docker container. It uses a container distributed by [linuxserver](https://hub.docker.com/r/linuxserver/sonarr). |
| [`sshpass`](../docs/roles/sshpass.md) | Installs sshpass from apt repositories. |
| [`synology`](../docs/roles/synology.md) | Provides tasks to manage Synology NAS devices. |
| [`tautulli_setup`](../docs/roles/tautulli_setup.md) | Installs and configures an Tautulli Docker container. It uses a container distributed by [linuxserver](https://hub.docker.com/r/linuxserver/tautulli). |
| [`terraform_setup`](../docs/roles/terraform_setup.md) | Installs Terraform |
| [`tinyproxy_client`](../docs/roles/tinyproxy_client.md) | Configures Linux clients to use a Tinyproxy forward proxy for shell and APT traffic and Windows clients for machine environment, WinINet, and WinHTTP proxy settings using the WinHttpProxy PowerShell module, which must already be available on Windows target hosts. |
| [`tinyproxy_setup`](../docs/roles/tinyproxy_setup.md) | Installs Tinyproxy and configures it as a lightweight HTTP/HTTPS proxy server |
| [`truenas`](../docs/roles/truenas.md) | Configure TrueNAS 25.10+ (updates, network interfaces, admin, users, Active Directory, datasets, shares, services, apps, VMs) through the middleware API |
| [`unbound`](../docs/roles/unbound.md) | Installs and configures Unbound DNS resolver with optional logging support. |
| [`users`](../docs/roles/users.md) | Provides tasks to manage system users in Ubuntu and Debian. |
| [`vault_setup`](../docs/roles/vault_setup.md) | Installs and configures Hashicorp Vault |
| [`vms`](../docs/roles/vms.md) | Provides tasks to manage virtual machines hosted in Proxmox VE. |
| [`vscode_server`](../docs/roles/vscode_server.md) | Install and configure Microsoft repository for VSCode. |
| [`wikipedia_setup`](../docs/roles/wikipedia_setup.md) | Deploys and configures a Wikipedia instance using MediaWiki. |
| [`win11_business`](../docs/roles/win11_business.md) | Creates a Windows 11 Business VM in Proxmox and prepares it for template conversion. |