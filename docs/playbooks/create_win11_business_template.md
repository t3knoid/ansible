# 📖 Playbook: template/create_win11_business_template.yml

## 🛠 Purpose
Creates a Windows 11 Business VM template on the specified Proxmox node: unattended install, VirtIO drivers, WinRM, sysprep, then conversion to a template.

## 🔗 Roles Applied
- [`global`](../roles/global/README.md)
- [`win11_business`](../roles/win11_business/README.md)

## 🚀 Usage
```bash
ansible-playbook playbooks/template/create_win11_business_template.yml
```