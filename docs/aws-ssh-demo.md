# AWS Temporary SSH Demo

The SSH demo deploys one Ubuntu EC2 instance without an IAM instance profile. The existing IAM module remains available and is controlled by:

```hcl
enable_ec2_iam_profile = false
```

Set it to `true` only after `iam:CreateRole`, role policy attachment, and instance-profile permissions are confirmed.

The temporary plan creates only `module.ec2.aws_instance.greengrid`. Existing VPC, subnet, route table, internet gateway, security group, and SSH key-pair resources remain unchanged.

The EC2 configuration requires:

- Encrypted gp3 root volume
- Ubuntu 24.04 AMI
- IMDSv2
- SSH restricted to the approved source CIDR
- Public address for the temporary SSH demo
- No IAM instance-profile attachment

Do not run `terraform destroy`, `terraform state rm`, or apply saved plans without review.

## IAM restoration

After IAM permissions are granted:

1. Set `enable_ec2_iam_profile = true`.
2. Run `terraform plan` and inspect instance changes.
3. Confirm Terraform does not propose EC2 replacement.
4. Apply only after explicit approval.
5. Verify the role, instance profile, SSM, and CloudWatch integration.
