"""Minimal Amazon Bedrock Converse API example.

Prerequisites:
- boto3 updated to a version that supports the Converse API
- AWS credentials configured outside source code
- Model access enabled and model ID available in the selected Region
- BEDROCK_MODEL_ID set to a model that supports Converse in that Region

This call can incur model-invocation charges.
"""
import os
import boto3
from botocore.exceptions import BotoCoreError, ClientError

def main():
    model_id = os.getenv("BEDROCK_MODEL_ID")
    region = os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION")
    if not model_id:
        raise SystemExit("Set BEDROCK_MODEL_ID to a currently available model ID.")

    client = boto3.client("bedrock-runtime", region_name=region)
    prompt = input("Prompt: ").strip()
    if not prompt:
        raise SystemExit("Prompt cannot be empty.")

    try:
        response = client.converse(
            modelId=model_id,
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": 300, "temperature": 0.2}
        )
        for block in response.get("output", {}).get("message", {}).get("content", []):
            if "text" in block:
                print(block["text"])
        usage = response.get("usage", {})
        print("\nToken usage:", usage)
    except (BotoCoreError, ClientError) as exc:
        raise SystemExit(f"Bedrock request failed: {exc}") from exc

if __name__ == "__main__":
    main()
