"""Check selected Region and caller identity; creates no AWS resources."""
import boto3

def main():
    session = boto3.Session()
    region = session.region_name
    if not region:
        raise SystemExit("No Region configured. Set AWS_REGION or configure a profile.")
    sts = session.client("sts", region_name=region)
    who = sts.get_caller_identity()
    print(f"Region: {region}")
    print(f"Account: {who['Account']}")
    print(f"Identity: {who['Arn']}")

if __name__ == "__main__":
    main()
