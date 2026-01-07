import os
import boto3
from langchain_community.documents_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

s3_client = boto3.client("s3")


async def process_and_store(bucket: str, key: str, user_id: str, vector_Store):
    local_path = f"/tmp/{key.split('/')[-1]}"

    s3_client.
