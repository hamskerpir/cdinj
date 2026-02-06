from typing import Any

import chromadb

from cdinj.core.config import settings
from cdinj.core.interfaces import VectorStore


class ChromaVectorStore(VectorStore):
    """Implementation of VectorStore using Chroma DB HTTP client."""

    def __init__(self, collection_name: str = settings.chroma_collection_name):
        self.client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def add_documents(
        self,
        ids: list[str],
        documents: list[str],
        metadatas: list[Any] | None = None,
    ) -> None:
        """Add or update documents in the Chroma collection."""
        self.collection.upsert(ids=ids, documents=documents, metadatas=metadatas)

    def query(
        self,
        query_texts: list[str],
        n_results: int = 10,
        where: dict[str, Any] | None = None,
    ) -> Any:
        """Query the Chroma collection."""
        return self.collection.query(query_texts=query_texts, n_results=n_results, where=where)
