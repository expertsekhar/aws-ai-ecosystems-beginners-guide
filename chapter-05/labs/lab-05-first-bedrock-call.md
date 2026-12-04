# Lab 5.1 — Make your first Amazon Bedrock Converse request

**Goal:** send one text prompt to a foundation model through the Bedrock Converse API.

## Prerequisites
- AWS account and configured credentials with least-privilege Bedrock invoke permissions
- Model access enabled where required
- A model that supports Converse in your selected Region
- AWS Budget and billing notifications configured
- Updated Boto3

## Configure
1. Confirm model availability, access requirements, quotas and pricing in the selected Region.
2. Set `AWS_REGION` to that Region.
3. Set `BEDROCK_MODEL_ID` to the exact current model ID from the AWS console or documentation.
4. Run `python chapter-05/examples/bedrock_converse.py`.
5. Start with a short, non-sensitive prompt and review the response and token usage.

## Cost and security
Model invocation is billable according to the selected model and pricing dimensions. The example sends your prompt to the selected AWS model endpoint. Do not submit personal, confidential, regulated or customer data. Keep credentials out of code and logs.

## Troubleshooting
- Access denied: verify IAM permissions and model access.
- Model not found: verify model ID and Region.
- Validation error: confirm the model supports Converse and check current API requirements.
- Throttling: review service quotas and use backoff for production workloads.

## Cleanup
No persistent AWS resources are created by this script. Stop the process after the response. Review billing for any invocation charges.
