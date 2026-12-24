# 📖 Playbook: azure/deploy_recipepicker_editor.yml

## 🛠 Purpose
Prime the Recipe Picker editor on Azure Static Web Apps (the Static Web App, its app settings, the admin invitation and the GitHub variables) from its Bicep template Usage: ansible-playbook playbooks/azure/deploy_recipepicker_editor.yml [--check] --check previews the changes with az deployment group what-if. Runs on the control node only: every step is an az, git or gh command, so no root is needed.

## 🔗 Roles Applied
- [`global`](../roles/global/README.md)
- [`recipepicker_editor`](../roles/recipepicker_editor/README.md)

## 🚀 Usage
```bash
ansible-playbook playbooks/azure/deploy_recipepicker_editor.yml
```