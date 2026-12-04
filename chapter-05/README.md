# Chapter 05: Amazon Bedrock Fundamentals

This chapter's first runnable example uses the Bedrock Converse API through Boto3. The API provides a common message-oriented interface for supported models.

## Run
```bash
python -m pip install --upgrade boto3
export AWS_REGION=us-east-1
export BEDROCK_MODEL_ID='your-current-model-id'
python chapter-05/examples/bedrock_converse.py
```

Use a model ID that is currently available to your account in your selected Region and supports Converse. The value above is a placeholder, not a model ID.

Read [Lab 5.1](labs/lab-05-first-bedrock-call.md) before invoking a model. Invocation can incur charges.
