# GreenGrid AWS SSH Demo

This configuration uses SSH and Ansible for the temporary IAM-free EC2 deployment. It reuses the repository's existing Ubuntu and Docker roles.

## Prerequisites

```bash
cd aws/ansible
python3 -m pip install --user -r requirements.txt
ansible-galaxy collection install -r requirements.yml
chmod 600 ~/.ssh/greengrid_aws
ssh-keyscan -H <EC2_PUBLIC_IP> >> ~/.ssh/known_hosts
```

## Validate the AWS inventory

```bash
export AWS_PROFILE=terraform-lab
export AWS_REGION=ap-south-1
ansible-inventory -i inventory/aws_ec2.yml --list
ansible aws_ec2 -i inventory/aws_ec2.yml -m ping
```

## Configure and deploy

```bash
ansible-playbook -i inventory/aws_ec2.yml playbooks/site.yml --syntax-check
ansible-playbook -i inventory/aws_ec2.yml playbooks/site.yml --check --diff
ansible-playbook -i inventory/aws_ec2.yml playbooks/site.yml
```

The private SSH key remains outside the repository.
