# 🗂 Inventory: `magyartv`

_Inventory for `magyartv` hosts_

📄 **Source:** [`inventory/magyartv/inventory.ini`](../../inventory/magyartv/inventory.ini)

## 👥 Groups & Hosts
### `vms`
- `magyartv-0`

### `linux`
- `ombi-0`

### `rproxy_main`
- `rproxy-0`

### `rproxy_primary`
- `rproxy-1`

### `rproxy_secondary`
- `rproxy-2`

### `certs`
- `rproxy-0`

### `cname`
- `magyartv-0`

### `python`
- `magyartv-0`

### `node_exporter`
- `magyartv-0`

### `magyartv`
- `magyartv-0`

### `prometheus`
- `prometheus-0`

## ⚙️ Group Variables
_No group variables defined._

## 🖥 Host Variables
### `magyartv-0`
- `vms_proxmox_node`: `pve-2`
- `pihole_cname_entries`: `[{"domain": "magyartv.refol.us", "target": "rproxy-0.refol.us"}]`

## 🧩 Group Children
### `rproxy`
- `rproxy_primary`
- `rproxy_main`
- `rproxy_secondary`
