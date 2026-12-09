# 📖 Playbook: magyartv/deploy_magyartv.yml

## 🛠 Purpose
Deploys MagyarTV natively (virtualenv + systemd) with its NFS recordings mount.

## 🔗 Roles Applied
- [`global`](../roles/global/README.md)
- [`users`](../roles/users/README.md)
- [`fstab`](../roles/fstab/README.md)
- [`magyartv_setup`](../roles/magyartv_setup/README.md)

## 🚀 Usage
```bash
ansible-playbook playbooks/magyartv/deploy_magyartv.yml
```