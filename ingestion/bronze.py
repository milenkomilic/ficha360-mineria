"""Bronze layer: raw, immutable files in S3-compatible storage (ADR-0004)."""

import hashlib
import os
from datetime import datetime
from typing import Protocol

import boto3


def bronze_key(source: str, captured_at: datetime, content: bytes, ext: str) -> str:
    digest = hashlib.sha256(content).hexdigest()
    return f"bronze/{source}/{captured_at:%Y/%m/%d}/{digest}.{ext}"


class BronzeStore(Protocol):
    def put(self, key: str, content: bytes, url: str, captured_at: datetime) -> None: ...


class S3BronzeStore:
    """Stores objects through the S3 API; the endpoint comes from S3_ENDPOINT_URL (ADR-0004)."""

    def __init__(self, bucket: str = "bronze") -> None:
        self.bucket = bucket
        self.client = boto3.client(
            "s3",
            endpoint_url=os.environ.get("S3_ENDPOINT_URL"),
            region_name=os.environ.get("AWS_DEFAULT_REGION", "us-east-1"),
        )

    def put(self, key: str, content: bytes, url: str, captured_at: datetime) -> None:
        self.client.put_object(
            Bucket=self.bucket,
            Key=key,
            Body=content,
            Metadata={"url": url, "captured_at": captured_at.isoformat()},
        )
