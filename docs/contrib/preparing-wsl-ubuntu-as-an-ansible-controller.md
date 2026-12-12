# Preparing WSL Ubuntu as an Ansible Controller

This guide prepares WSL 2 Ubuntu 26.04 on a Windows 11 workstation so it can become an Ansible control node. It covers the parts that are specific to WSL: mirrored networking, inbound SSH on port 22, a fixed hostname, local DNS through Pi-hole, and the `ansible` user and group.

Ansible itself is installed by playbooks. Complete this guide first, then follow the control node guide.

👉 See: [Setting Up an Ansible Control Node](setting-up-an-ansible-control-node.md)

## Requirements

- Windows 11 22H2 or newer, with virtualization enabled
- Administrator access in PowerShell
- A Pi-hole or other local DNS server
- The Windows workstation has a reserved IP address. With mirrored networking, WSL uses the same address.

The examples use `dev-0` as the WSL hostname. Replace it with your own.

## 1. Install Ubuntu and Configure Windows

### 1.1 Install Ubuntu 26.04

In **PowerShell (Administrator)**:

```powershell
wsl --install -d Ubuntu-26.04
```

If `Ubuntu-26.04` is not listed by `wsl --list --online`, run `wsl --install -d Ubuntu` and upgrade inside the distribution.

On first launch, Ubuntu asks for a username and password. Enter **`ansible`**. This creates the local `ansible` user that the playbooks connect as, with a home directory and bash shell. The user is added to the `sudo` group and becomes the default WSL user. Ubuntu also creates a personal `ansible` group as the user's primary group, usually with GID 1000.

Check that the distribution runs on WSL 2:

```powershell
wsl -l -v
```

### 1.2 Enable Mirrored Networking and Host Loopback

Mirrored networking makes WSL share the Windows network stack, so no `netsh` port forwarding is needed. Host loopback lets Windows reach WSL through its own LAN IP address.

In **PowerShell**:

```powershell
Set-Content -Path "$env:USERPROFILE\.wslconfig" -Value "[wsl2]`nnetworkingMode=mirrored`n`n[experimental]`nhostAddressLoopback=true"
```

This overwrites any existing `.wslconfig`. If you already have one, add the two settings to it by hand instead. `networkingMode` belongs under `[wsl2]`, and `hostAddressLoopback` must be under `[experimental]`. Otherwise WSL warns `Unknown key 'wsl2.hostAddressLoopback'`.

### 1.3 Free Port 22 and Open the Firewall

Disable the Windows OpenSSH server so that WSL can use port 22, then allow inbound port 22 through the Hyper-V firewall, which filters traffic to WSL in mirrored mode.

In **PowerShell (Administrator)**:

```powershell
# Disable the Windows SSH server to free port 22
Stop-Service sshd -Force -ErrorAction SilentlyContinue
Set-Service -Name sshd -StartupType Disabled -ErrorAction SilentlyContinue

# Allow inbound TCP port 22 through the Hyper-V firewall
New-NetFirewallHyperVRule -Name "WSL-SSH-22" -DisplayName "WSL SSH Port 22" -Direction Inbound -VMCreatorId "{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}" -Protocol TCP -LocalPorts 22 -Action Allow
```

If other machines still cannot connect after step 3, also add a Windows Defender Firewall rule. Limit it to private networks so that port 22 is not open on public Wi-Fi:

```powershell
New-NetFirewallRule -DisplayName "Allow Inbound SSH Port 22 (WSL)" -Direction Inbound -LocalPort 22 -Protocol TCP -Action Allow -Profile Private
```

### 1.4 Optional: Docker Desktop Integration

If you use Docker Desktop, open **Settings > Resources > WSL Integration**, turn on **Ubuntu-26.04**, and click **Apply & restart**.

## 2. Configure the Hostname and DNS

Run these steps inside WSL Ubuntu.

### 2.1 Configure `/etc/wsl.conf`

Set the hostname and default user, keep systemd enabled, and stop WSL from regenerating `/etc/hosts` and `/etc/resolv.conf` at each start.

> ⚠️ **Keep `[boot] systemd=true`.** The command below replaces the whole file. Without this setting WSL does not start systemd, so `systemctl` and the SSH service stop working after the restart in step 3.

Check what the image already has, and carry over any other settings you want to keep:

```bash
cat /etc/wsl.conf
```

Then write the file:

```bash
sudo tee /etc/wsl.conf > /dev/null << 'EOF'
[boot]
systemd=true

[network]
hostname = dev-0
generateHosts = false
generateResolvConf = false

[user]
default = ansible
EOF
```

### 2.2 Configure `/etc/resolv.conf`

Point WSL at Pi-hole and set a `search` domain. Short names such as `ansible-0` then get your local domain appended, instead of going to public DNS servers that answer `NXDOMAIN`.

Replace `<pihole_ip>` (for example `192.168.20.253`) and `<local_domain>` (for example `refol.us`):

```bash
sudo chattr -i /etc/resolv.conf 2>/dev/null || true
sudo rm -f /etc/resolv.conf
sudo tee /etc/resolv.conf > /dev/null << 'EOF'
search <local_domain>
nameserver <pihole_ip>
EOF
sudo chattr +i /etc/resolv.conf
```

### 2.3 Configure `/etc/hosts`

Map the hostname to `127.0.1.1` so that `sudo` does not warn that it cannot resolve the host:

```bash
sudo tee /etc/hosts > /dev/null << 'EOF'
127.0.0.1 localhost
127.0.1.1 dev-0
EOF
```

### 2.4 Add a Pi-hole Record

In Pi-hole, open **Local DNS > DNS Records** and add the WSL hostname (for example `dev-0.<local_domain>`) with the Windows workstation's IP address.

## 3. Set Up the `ansible` Group, SSH, and Shell

### 3.1 Optional: Standardize the `ansible` Group GID

Skip this step if you do not use the same `ansible` GID on every host.

Changing the primary group of a logged-in user can leave running processes with the old GID, so do this as `root`. In a new **PowerShell** window:

```powershell
wsl --terminate Ubuntu-26.04
wsl -d Ubuntu-26.04 -u root
```

In that root shell, note the current GID and check that the new one is free. No output means it is free.

```bash
getent group ansible        # for example ansible:x:1000:
getent group <new_gid>      # should print nothing
```

Change the GID, then give the group back the files that still have the old one:

```bash
groupmod -g <new_gid> ansible
find / -xdev -gid <old_gid> -exec chgrp -h ansible {} +
id ansible                  # gid=<new_gid>(ansible)
exit
```

`deploy_ansible.yml` later uses this same `ansible` group for passwordless sudo.

### 3.2 Install the SSH Server

Ubuntu starts SSH through systemd socket activation by default. Switch to an always-running `sshd` service, which is easier to troubleshoot:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y openssh-server
sudo ssh-keygen -A

sudo tee /etc/ssh/sshd_config.d/wsl-custom.conf > /dev/null << 'EOF'
Port 22
PasswordAuthentication yes
EOF

sudo systemctl disable --now ssh.socket
sudo systemctl enable --now ssh.service
```

> ⚠️ **Security:** The playbooks log in with the `ansible` password the first time, so password login is needed for now. Once you can log in with an SSH key, set `PasswordAuthentication no` and run `sudo systemctl restart ssh`.

### 3.3 Start the Shell in the Linux Home Directory

Make sure login shells load `~/.bashrc`, and keep WSL from starting in `/mnt/c/WINDOWS/system32`:

```bash
cp -n /etc/skel/.profile /etc/skel/.bashrc ~/

cat << 'EOF' >> ~/.bashrc

# Redirect to Linux home if launched from Windows system directories
if [[ "$PWD" == "/mnt/c/WINDOWS/system32" || "$PWD" == "/mnt/c/Users/"* ]]; then
    cd ~
fi
EOF
```

In Windows Terminal, you can also open **Settings > Ubuntu-26.04 > Starting directory**, clear **Use parent process directory**, and set the path to `~`.

### 3.4 Restart WSL and Verify

In **PowerShell**:

```powershell
wsl --shutdown
wsl -d Ubuntu-26.04 ~
```

Inside Ubuntu, check that:

- `ps -p 1 -o comm=` prints `systemd`
- `hostname` prints `dev-0`
- `nslookup ansible-0` resolves through Pi-hole
- `sudo ss -tlnp | grep :22` shows `sshd` listening on port 22
- `id` shows the `ansible` group, with `<new_gid>` if you changed it

From Windows and from another machine on the network, check that `ssh ansible@<windows_ip>` connects. From Windows, also try `ssh ansible@127.0.0.1`.

## 4. Make WSL a Control Node

👉 See: [Setting Up an Ansible Control Node](setting-up-an-ansible-control-node.md)

When you follow it on WSL:

- Add the host to the `[wsl]` group in `inventory/ansible/inventory.ini`, and add the Windows workstation's IP address to `global_ip_addresses`.
- Use **Path A** if another control node exists. `join_domain.yml` reboots WSL. Afterwards, start it again with `wsl -d Ubuntu-26.04 ~` so that `sshd` comes back up. Mirrored networking and the firewall rules survive the restart.
- Use **Path B** if this is the first control node.

## 5. Work With the Repository

Keep the repository on the Linux filesystem, not under `/mnt/c/`. `deploy_ansible.yml` creates `~/ansible`, and setting `ansible_setup_checkout_source: true` clones the repository there. Otherwise, clone it yourself:

```bash
git clone https://github.com/t3knoid/ansible.git ~/ansible
```

Ansible ignores `ansible.cfg` in a world-writable directory, and files under `/mnt/c/` look world-writable to WSL. The Linux filesystem is also much faster and avoids CRLF line-ending problems.

To edit in VS Code, install the **WSL** extension, open **Remote Explorer > WSL Targets**, select **Ubuntu-26.04**, and open `~/ansible`. VS Code then uses the Python interpreter, Ansible extension, and linting inside WSL.

## Troubleshooting

- **`systemctl` fails or SSH does not start after `wsl --shutdown`:** systemd is not running. Check that `/etc/wsl.conf` has `[boot]` with `systemd=true`, then run `wsl --shutdown` and start WSL again.
- **SSH to `localhost` works, but `<windows_ip>` resets the connection:** Check that `hostAddressLoopback=true` is under `[experimental]`, not `[wsl2]`, in `%USERPROFILE%\.wslconfig`, then run `wsl --shutdown`.
- **Short hostnames fail to resolve, or resolve to public addresses:** Check that `/etc/resolv.conf` has `search <local_domain>` and no public fallback servers such as `1.1.1.1`. If Pi-hole's **Never forward non-FQDN queries** option (`dns.domainNeeded`) is on, Pi-hole does not forward names without a domain, so the search domain is required.
- **Ansible ignores `ansible.cfg`:** The repository is under `/mnt/c/`. Move it to `~/ansible`.
- **A playbook does nothing for the WSL host:** Check that the host is in the `[wsl]` group, and that `ansible-inventory -i inventory/ansible/inventory.ini --graph ansible` lists it.
- **Forgotten `ansible` password:** In PowerShell, run `wsl -u root`, then `passwd ansible`.
- **Files still owned by the old GID:** Run `sudo find / -xdev -gid <old_gid> -exec chgrp -h ansible {} +`.
