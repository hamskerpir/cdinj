from pathlib import Path

from git import Repo

from cdinj.core.interfaces import Indexer, VectorStore


class GitIndexer(Indexer):
    """Indexes Git commits into the vector store."""

    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store

    def index(self, path: Path) -> None:
        """Extract commits from the git repo and index them."""
        try:
            repo = Repo(path, search_parent_directories=True)
            try:
                commits = list(repo.iter_commits())
            except (ValueError, Exception):
                commits = []

            if commits:
                for commit in commits:
                    doc_id = f"commit-{commit.hexsha}"
                    author_name = str(commit.author)
                    message = commit.message
                    if isinstance(message, bytes):
                        message = message.decode("utf-8", errors="replace")
                    message = message or ""

                    content = (
                        f"Commit: {commit.hexsha}\n"
                        f"Author: {author_name}\n"
                        f"Date: {commit.authored_datetime}\n\n"
                        f"{message}"
                    )

                    self.vector_store.add_documents(
                        ids=[doc_id],
                        documents=[content],
                        metadatas=[{"sha": commit.hexsha, "author": author_name, "type": "commit"}],
                    )
            else:
                print("No commits found in the repository.")
        except Exception as e:
            print(f"Error indexing git commits: {e}")
