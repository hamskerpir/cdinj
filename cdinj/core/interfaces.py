from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class VectorStore(ABC):
    """Abstract base class for vector store operations."""

    @abstractmethod
    def add_documents(
        self,
        ids: list[str],
        documents: list[str],
        metadatas: list[Any] | None = None,
    ) -> None:
        """Add documents to the vector store."""
        pass

    @abstractmethod
    def query(
        self,
        query_texts: list[str],
        n_results: int = 10,
        where: dict[str, Any] | None = None,
    ) -> Any:
        """Query the vector store."""
        pass


class Indexer(ABC):
    """Abstract base class for indexing logic."""

    @abstractmethod
    def index(self, path: Path) -> None:
        """Index the content at the given path."""
        pass
