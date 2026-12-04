"""Create a boto3 session using the active AWS profile, without embedding secrets."""

import os
import boto3


def create_session() -> boto3.Session:
    """Create a session using local AWS configuration."""
    profile = os.getenv("AWS_PROFILE") or None
    region = os.getenv("AWS_REGION") or None
    return boto3.Session(profile_name=profile, region_name=region)


if __name__ == "__main__":
    session = create_session()
    identity = session.client("sts").get_caller_identity()
    print(f"Authenticated. Account: {identity['Account']}")
    print(f"ARN: {identity['Arn']}")
