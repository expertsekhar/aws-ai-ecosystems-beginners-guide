"""Invoke an Amazon Nova model through Bedrock Converse. Set BEDROCK_MODEL_ID."""
import os, sys, boto3
from botocore.exceptions import BotoCoreError, ClientError

def main():
    model_id=os.getenv("BEDROCK_MODEL_ID")
    if not model_id:
        print("Set BEDROCK_MODEL_ID to a Nova model available in your Region.",file=sys.stderr); return 2
    client=boto3.client("bedrock-runtime",region_name=os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION"))
    try:
        result=client.converse(modelId=model_id,messages=[{"role":"user","content":[{"text":"Explain RAG in three beginner-friendly bullet points."}]}],inferenceConfig={"maxTokens":300,"temperature":0.2,"topP":0.9})
    except (BotoCoreError,ClientError) as exc:
        print(f"Bedrock request failed: {exc}",file=sys.stderr); return 1
    for part in result.get("output",{}).get("message",{}).get("content",[]):
        if "text" in part: print(part["text"])
    print("Token usage:",result.get("usage",{})); return 0

if __name__=="__main__": raise SystemExit(main())
