"""Invoke an existing deployed Bedrock Agent alias."""
import os,sys,uuid,boto3
from botocore.exceptions import BotoCoreError,ClientError

def main():
    agent=os.getenv("BEDROCK_AGENT_ID"); alias=os.getenv("BEDROCK_AGENT_ALIAS_ID")
    if not agent or not alias:
        print("Set BEDROCK_AGENT_ID and BEDROCK_AGENT_ALIAS_ID.",file=sys.stderr); return 2
    client=boto3.client("bedrock-agent-runtime",region_name=os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION"))
    try:
        response=client.invoke_agent(agentId=agent,agentAliasId=alias,sessionId=os.getenv("BEDROCK_SESSION_ID") or str(uuid.uuid4()),inputText="Explain the approved process documented for this agent.",enableTrace=False)
        for event in response.get("completion",[]):
            chunk=event.get("chunk")
            if chunk and chunk.get("bytes"): sys.stdout.write(chunk["bytes"].decode("utf-8",errors="replace"))
        print()
    except (BotoCoreError,ClientError) as exc:
        print(f"Agent invocation failed: {exc}",file=sys.stderr); return 1
    return 0
if __name__=="__main__": raise SystemExit(main())
