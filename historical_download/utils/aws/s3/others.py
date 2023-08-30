from typing import Tuple

import boto3
from botocore.client import BaseClient


def create_s3_client() -> BaseClient:
    return boto3.session.Session().client('s3')


def parse_s3_uri(uri: str) -> Tuple[str, str]:
    """
    Args:
        uri: s3 path in format 's3://bucket_name/obj_key'

    Returns: (bucket name, key)
    """
    assert uri.startswith('s3://')

    # the URI contains only the bucket name
    if len(uri.split('/')) == 3:
        return uri[5:], ''

    tmp = uri[5:].split('/', 1)
    return tmp[-2], tmp[-1]
