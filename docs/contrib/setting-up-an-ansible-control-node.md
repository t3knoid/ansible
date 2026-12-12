# Setting Up an Ansible Control Node

This guide turns an Ubuntu host into an Ansible control node for this repository. The host can be a Proxmox VM, a bare-metal machine, or WSL Ubuntu on a Windows workstation.

The setup is done by playbooks, not by hand. `playbooks/ansible/deploy_ansible.yml` creates the shared Python environment, installs Ansible and its modules, and sets up passwordless sudo. There are two ways to run it:

- **Path A: another control node already exists.** Run the playbooks from that node against the new host. Use this path whenever you can.
- **Path B: this is the first control node.** Install a temporary copy of Ansible on the host, then run the same playbooks against the host itself.

For WSL, first prepare the distribution, then return here.

👉 See: [Preparing WSL Ubuntu as an Ansible Controller](preparing-wsl-ubuntu-as-an-ansible-controller.md)

To add code-server to a control node afterwards:

👉 See: [Installing code-server on an Ansible Control Node](installing-code-server-on-an-ansible-control-node.md)

## Requirements

- Ubuntu is installed, and the host has a reserved IP address.
- A **local** user named `ansible` exists on the host, has a password, and can use `sudo`. VMs built with `playbooks/provision_vm.yml` already have the install user from `global_vm_template_user`. On any other host, create it:

  ```bash
  sudo adduser ansible
  sudo usermod -aG sudo ansible
  ```

- You have the repository's vault password.
- If the node will manage Proxmox: each Proxmox node has a local `ansible` user that you can SSH to. The Proxmox API account and its password are stored in `global_proxmox_api_user` and `global_proxmox_api_password` in the `global` role's vault.

## What `deploy_ansible.yml` Configures

| Area | What the playbook does | Role |
| --- | --- | --- |
| Group and sudo | Creates the `ansible` group and adds the connecting user to it with a bash shell. Also adds each user in `ansible_node_custom_sudo_users` (`semaphore` by default). Grants the group passwordless sudo in `/etc/sudoers.d/99_ansible`. | `ansible_node` |
| Remote temp directory | Creates `ansible_node_remote_tmp` (`/tmp/.ansible/$USER`), owned by `ansible`. | `ansible_node` |
| SSH password support | Installs `sshpass`. | `sshpass` |
| Python environment | Installs Python `python3_version` (3.12) and creates the shared virtual environment `/opt/python_<version>`, owned by the `ansible` group. | `python3` (`venv.yml`) |
| Ansible and modules | Installs the pinned packages in `ansible_setup_python_modules`, including `ansible`, `ansible-lint`, `ansible-dev-tools`, `proxmoxer`, `requests`, and `pycdlib`. Also installs the controller Azure modules and the `azure.azcollection` collection. | `ansible_setup` |
| Working directory | Creates `ansible_setup_workdir` (`~/ansible`) and installs `git`. Set `ansible_setup_checkout_source: true` to also clone this repository there. | `ansible_setup` |
| Vault password | Writes `~/.vault_pass.txt` from `ansible_setup_vault_password`. The repository's `ansible.cfg` already points `vault_password_file` at this file. | `ansible_setup` |

Do not install Ansible, create a virtual environment, edit sudoers, or generate an `ansible.cfg` by hand. To change a package version, update `ansible_setup_python_modules` in `roles/ansible_setup/defaults/main/main.yml` and rerun the playbook.

👉 See: [Upgrading Ansible Python Modules](upgrading-ansible-python-modules.md)

## Add the Host to Inventory

Both paths start here. Make this change on the controller you will run the playbooks from. In Path B, that is the new host, after you clone the repository in step B1.

1. Add the host to `inventory/ansible/inventory.ini` in the group that matches what it is:

   ```ini
   [vms]
   ansible-3 vms_proxmox_node=pve-0

   [baremetal]
   ansible-4

   [wsl]
   dev-0
   ```

   `vms`, `baremetal`, and `wsl` are all children of `ansible`, and `ansible` is a child of `python`. A host in any of the three groups is therefore targeted by `deploy_ansible.yml` and `bootstrap_python3.yml`.

2. Add the host's address to `global_ip_addresses` in `roles/global/vars/main.yml`. Check that the address is not already assigned:

   ```yaml
   global_ip_addresses:
     ansible-3: { ip: 192.168.20.104, network: lan20 }
   ```

   Copy the `network` value from neighboring hosts on the same subnet. For WSL, use the Windows workstation's IP address.

3. Check the result:

   ```bash
   ansible-inventory -i inventory/ansible/inventory.ini --graph ansible
   ```

## Path A: Configure From an Existing Control Node

Run these commands on the existing control node:

```bash
cd ~/ansible
git pull origin main
source /opt/python_3.12/bin/activate
INV=inventory/ansible/inventory.ini
HOST=ansible-3
```

The first runs connect as the local `ansible` user with its password. `-k` prompts for the SSH password and `-K` prompts for the sudo password. You can drop `-K` once `deploy_ansible.yml` has set up passwordless sudo.

1. **Check connectivity.** The inventory sets `ansible_python_interpreter` to the virtual environment, which does not exist yet, so override it:

   ```bash
   ansible -i "$INV" "$HOST" -m ping -u ansible -k -e ansible_python_interpreter=/usr/bin/python3
   ```

2. **Install Python and the virtual environment:**

   ```bash
   ansible-playbook -i "$INV" playbooks/python/bootstrap_python3.yml -l "$HOST" -u ansible -k -K
   ```

3. **Join the Active Directory domain.** This playbook reboots the host.

   ```bash
   ansible-playbook -i "$INV" playbooks/ad/join_domain.yml -l "$HOST" -u ansible -k -K
   ```

   For WSL, start the distribution again after the reboot (`wsl -d Ubuntu-26.04 ~`) so that `sshd` comes back up.

4. **Deploy Ansible:**

   ```bash
   ansible-playbook -i "$INV" playbooks/ansible/deploy_ansible.yml -l "$HOST" -u ansible -k -K
   ```

Continue with [Verify the Control Node](#verify-the-control-node).

## Path B: Bootstrap the First Control Node

Run these commands on the new host, logged in as `ansible`.

1. **Install a temporary copy of Ansible and clone the repository:**

   ```bash
   sudo apt update
   sudo apt install -y git python3-venv
   git clone https://github.com/t3knoid/ansible.git ~/ansible
   python3 -m venv ~/bootstrap-venv
   source ~/bootstrap-venv/bin/activate
   pip install ansible
   ```

2. **Create the vault password file:**

   ```bash
   install -m 600 /dev/null ~/.vault_pass.txt
   nano ~/.vault_pass.txt    # paste the vault password, save, and exit
   ```

3. **Add the host to inventory** as described in [Add the Host to Inventory](#add-the-host-to-inventory). Set `ansible_connection=local` so that Ansible configures the host it is running on, as `ansible-0` does:

   ```ini
   [vms]
   ansible-3 ansible_connection=local vms_proxmox_node=pve-0
   ```

4. **Run the playbooks against the host itself:**

   ```bash
   cd ~/ansible
   INV=inventory/ansible/inventory.ini
   HOST=ansible-3
   ansible-playbook -i "$INV" playbooks/python/bootstrap_python3.yml -l "$HOST" -K
   ansible-playbook -i "$INV" playbooks/ansible/deploy_ansible.yml -l "$HOST" -K
   ```

5. **Remove the temporary copy of Ansible:**

   ```bash
   deactivate
   rm -rf ~/bootstrap-venv
   ```

   From now on, use `source /opt/python_3.12/bin/activate`.

6. **Join the domain.** `join_domain.yml` always reboots the target, and Ansible refuses to reboot the machine it is running on. Once a second control node exists, run step 3 of Path A from that node. Until then, the first control node stays off the domain.

## Verify the Control Node

On the new control node:

```bash
source /opt/python_3.12/bin/activate
ansible --version
ansible-lint --version
id                      # includes the ansible group
sudo -n true && echo ok # passwordless sudo works
ls -l ~/.vault_pass.txt
```

Adjust the path if the inventory sets a different `python3_version`.

If the node will manage Proxmox, check that it can reach each node over SSH, both as your account and as `ansible`. Then test Ansible connectivity:

```bash
cd ~/ansible
ssh pve-0
ssh ansible@pve-0
ansible pvenodes -i inventory/pve/inventory.ini -m ping --user=ansible -k
```

Repeat the `ssh` checks for each host in `[pvenodes]`.

## Checklist

- The host has Ubuntu, a reserved IP address, and a local `ansible` user with sudo.
- The host is in `vms`, `baremetal`, or `wsl`, and its address is unique in `roles/global/vars/main.yml`.
- `bootstrap_python3.yml` and `deploy_ansible.yml` have completed.
- The host has joined the domain. For the first control node, this happens later, from a second node.
- `ansible` and `ansible-lint` run from `/opt/python_<version>`, sudo works without a password, and `~/.vault_pass.txt` exists.
- If the node manages Proxmox, SSH and `ansible -m ping` to `pvenodes` succeed.

## References

- [Ansible installation guide](https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html)
- [Ansible configuration settings](https://docs.ansible.com/ansible/latest/reference_appendices/config.html)
- [Installing ansible-lint](https://ansible.readthedocs.io/projects/lint/installing/)
