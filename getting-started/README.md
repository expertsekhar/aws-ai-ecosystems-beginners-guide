# Getting started safely

## Before using AWS

1. Select an AWS account intended for learning.
2. Enable MFA for privileged users.
3. Prefer IAM Identity Center or short-lived role credentials.
4. Configure an AWS Budget and billing notifications.
5. Choose a Region that supports the services and models required by the lab.
6. Review service quotas and model access requirements.

## Verify identity

```bash
aws sts get-caller-identity
aws configure list
```

Do not paste account-specific output into public issues.

## Cost discipline

Read the lab's cost note before deployment. Stop endpoints, delete stacks, remove buckets and data, and verify cleanup. Billing alerts are notifications, not hard spending caps.
