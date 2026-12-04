"""Query an existing Bedrock Knowledge Base. Set KB ID and model ARN."""
import os,sys,boto3
from botocore.exceptions import BotoCoreError,ClientError

def main():
    kb=os.getenv("BEDROCK_KNOWLEDGE_BASE_ID"); model=os.getenv("BEDROCK_MODEL_ARN")
    if not kb or not model:
        print("Set BEDROCK_KNOWLEDGE_BASE_ID and BEDROCK_MODEL_ARN.",file=sys.stderr); return 2
    client=boto3.client("bedrock-agent-runtime",region_name=os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION"))
    try:
        result=client.retrieve_and_generate(input={"text":"What does the supplied documentation say about the service?"},retrieveAndGenerateConfiguration={"type":"KNOWLEDGE_BASE","knowledgeBaseConfiguration":{"knowledgeBaseId":kb,"modelArn":model}})
    except (BotoCoreError,ClientError) as exc:
        print(f"Knowledge Base request failed: {exc}",file=sys.stderr); return 1
    print(result.get("output",{}).get("text","No generated text returned."))
    for i,citation in enumerate(result.get("citations",[]),1):
        print(f"\nCitation group {i}:")
        for ref in citation.get("retrievedReferences",[]):
            print("Source:",ref.get("location",{}))
            print("Excerpt:",ref.get("content",{}).get("text","")[:400])
    return 0
if __name__=="__main__": raise SystemExit(main())
