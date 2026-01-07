import os
from langchain_postgres import PGVector
from langchain_openai import OpenAIEmbeddings

DB_URL = os.getenv("DATABASE_URL")


def get_vector_store(collection_name: str = "documents"):
    return PGVector(
        embeddings=OpenAIEmbeddings(),
        collection_name=collection_name,
        connection=DB_URL,
        use_jsonb=True,
    )
