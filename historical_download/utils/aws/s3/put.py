import gzip
import io
import json
from typing import List, Optional
from botocore.client import BaseClient

from historical_download.utils.aws.s3.others import create_s3_client, \
    parse_s3_uri


def save_dicts_as_json_gz(
        dicts: List[dict],
        dest_uri: str,
        s3_client: Optional[BaseClient] = None,
) -> None:
    mem_file = io.BytesIO()
    lines = [json.dumps(d) + '\n' for d in dicts]
    with gzip.GzipFile(fileobj=mem_file, mode='w') as gz:
        gz.writelines((line.encode() for line in lines))

    mem_file.seek(0)

    bucket, key = parse_s3_uri(dest_uri)
    s3_client = s3_client or create_s3_client()
    s3_client.upload_fileobj(
        Fileobj=mem_file,
        Bucket=bucket,
        Key=key,
    )
