# GreenGrid Energy Ansible Automation

## Status

**Phase 3 – Ansible Development and Local Validation Completed; Azure VM Integration Pending.**

Phase 3 provides reusable Ansible automation for the future Azure Ubuntu VM. Azure infrastructure is not deployed and no remote SSH configuration has been performed.

## Objective

Prepare the Azure VM for later application deployment by automating:

- Linux package configuration
- Time synchronization
- GreenGrid application directory creation
- Docker Engine and Docker Compose installation
- Docker service management
- Deployment user Docker group access
- SSH-safe host firewall configuration
- Post-configuration verification

## Structure

```text
ansible/
├── ansible.cfg
├── requirements.yml
├── README.md
├── inventory/
│   ├── hosts.ini.example
│   └── hosts.ini
├── group_vars/
│   └── all.yml
├── playbooks/
│   ├── site.yml
│   ├── system_setup.yml
│   ├── docker_setup.yml
│   └── verification.yml
├── roles/
│   ├── common/
│   ├── docker/
│   └── firewall/
└── templates/
```

## Roles

- `common`: OS detection, APT updates, essential packages, timezone, application directory and time synchronization.
- `docker`: Official Docker APT repository setup, Docker Engine, Compose plugin, Docker service and deployment user group membership.
- `firewall`: UFW detection, SSH port 22 preservation and inbound default-deny configuration.

## Local Inventory

`inventory/hosts.ini` is ignored by Git and uses a local connection for safe validation:

```ini
[greengrid_servers]
greengrid-vm ansible_host=127.0.0.1

[greengrid_servers:vars]
ansible_connection=local
ansible_python_interpreter=/usr/bin/python3
deployment_user=root
```

For Azure integration, copy `inventory/hosts.ini.example` to `inventory/hosts.ini`, replace `VM_PUBLIC_IP` with the verified public IP and use the external private-key path. Do not commit `hosts.ini`.

## Required Collections

```bash
cd /root/GreenGrid-Energy/ansible
ansible-galaxy collection install -r requirements.yml
```

## Local Validation

Run inventory validation:

```bash
cd /root/GreenGrid-Energy/ansible
PAGER=cat ansible-inventory -i inventory/hosts.ini --list
ansible localhost -i inventory/hosts.ini -m ping
```

Run syntax checks:

```bash
for playbook in playbooks/site.yml playbooks/system_setup.yml playbooks/docker_setup.yml playbooks/verification.yml; do
  ansible-playbook -i inventory/hosts.ini "$playbook" --syntax-check || exit 1
done
```

Run the local check-mode dry run:

```bash
ansible-playbook -i inventory/hosts.ini playbooks/site.yml --check --diff -e deployment_user=root
```

The last command does not apply configuration. Local check mode is not an exact equivalent of a disposable Ubuntu 22.04 Azure VM.

## Local Validation Record

- Inventory parsing: Passed
- Local Ansible ping: Passed
- Syntax checks for all four playbooks: Passed
- Full local check-mode dry run: Passed with no failures
- Azure VM connectivity: Pending
- Remote Docker verification: Pending
- Remote firewall verification: Pending

The local check showed a warning for `azureadmin` when the local inventory initially used that deployment user. The Azure playbook is designed to use `azureadmin`; the future VM must have or be configured to create that account.

## Future Azure Integration

After Phase 2 is deployed and the VM public IP is verified:

```bash
cd /root/GreenGrid-Energy/ansible
cp inventory/hosts.ini.example inventory/hosts.ini
```

Replace `VM_PUBLIC_IP` with the Terraform or Azure CLI result. Then test:

```bash
ansible-inventory -i inventory/hosts.ini --list
ansible greengrid_servers -i inventory/hosts.ini -m ping
ansible-playbook -i inventory/hosts.ini playbooks/site.yml --syntax-check
ansible-playbook -i inventory/hosts.ini playbooks/site.yml --check --diff
ansible-playbook -i inventory/hosts.ini playbooks/site.yml
```

Verify Docker and the firewall remotely:

```bash
ansible greengrid_servers -i inventory/hosts.ini -m command -a "docker --version"
ansible greengrid_servers -i inventory/hosts.ini -m command -a "docker compose version"
ansible greengrid_servers -i inventory/hosts.ini -m command -a "systemctl is-active docker"
ansible greengrid_servers -i inventory/hosts.ini -m command -a "ufw status verbose"
```

## Security

- SSH host-key checking remains enabled.
- The private key remains outside the repository.
- `inventory/hosts.ini` is ignored.
- Terraform state, variable files and plans remain ignored.
- Privilege escalation is limited to tasks that require it.
- UFW preserves TCP port 22 and applies a default-deny policy.
- No application ports are opened in Phase 3.
- Azure NSG rules remain the network edge control; UFW is an additional host control.

## Known Limitations

- Azure VM deployment is pending.
- Docker installation was not executed remotely.
- Remote SSH connectivity was not tested.
- Local Linux Mint is not an exact integration environment for Ubuntu 22.04.
- Ansible check mode cannot prove final remote service state.
