# Lab 1.1 — Verify your AWS learning environment

**Goal:** confirm that the AWS CLI and Python SDK use the intended identity and Region.

## Prerequisites
- AWS CLI v2 and Python 3.10+
- A named AWS profile configured with temporary credentials or IAM Identity Center
- MFA enabled for privileged identities

## Steps
1. Run `aws configure list` and check the selected profile and Region.
2. Run `aws sts get-caller-identity`.
3. Install repository dependencies: `python -m pip install -r requirements.txt`.
4. Run `python chapter-01/examples/inspect_aws_environment.py`.
5. Confirm that the account and role are the intended learning environment.

## Cost and safety
This lab makes a read-only STS identity request and does not provision resources. Do not paste account IDs or ARNs into public issues. Never place access keys in source files.

## Cleanup
No cloud resources are created. Remove local temporary credentials only if they were created solely for this exercise.
