"""Inspect the active AWS identity and configured Region without creating resources."""
import boto3

def main():
    session = boto3.Session()
    print("Region:", session.region_name or "Not configured")
    try:
        identity = session.client("sts").get_caller_identity()
        print("Account:", identity["Account"])
        print("Caller ARN:", identity["Arn"])
    except Exception as exc:
        print("Could not verify AWS identity:", exc)
        raise

if __name__ == "__main__":
    main()
