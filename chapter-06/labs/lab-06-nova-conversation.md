# Lab 06 — Your first Nova conversation

1. Confirm the selected Nova model is available in your AWS Region and that required model access is enabled.
2. Verify your identity with `aws sts get-caller-identity`.
3. Set `AWS_REGION` and `BEDROCK_MODEL_ID`; do not put credentials in code.
4. Install Boto3: `python -m pip install boto3`.
5. Run `python chapter-06/examples/nova_converse.py`.

Experiment with prompt wording and `maxTokens`. Check the response for correctness and note the returned token usage.

Troubleshoot IAM permissions, model ID, Region, quotas, and throttling. Each successful inference can incur charges. This lab creates no persistent AWS resources.

References: [Nova models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-nova.html) · [Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html)
