import ast
from pathlib import Path

from cdinj.core.interfaces import Indexer, VectorStore


class CodeIndexer(Indexer):
    """Indexes Python code into the vector store."""

    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store

    def index(self, path: Path) -> None:
        """Walk through path and index all .py files."""
        for file_path in path.rglob("*.py"):
            str_path = str(file_path)
            if any(x in str_path for x in [".venv", "__pycache__", "build/", "dist/", ".git/"]):
                continue
            self._index_file(file_path)

    def _index_file(self, file_path: Path) -> None:
        """Parse a Python file and index its content granularly."""
        try:
            with open(file_path, encoding="utf-8") as f:
                content = f.read().strip()

            if not content:
                return

            relative_path = str(file_path)

            # Index the whole file with path context
            file_doc = f"File: {relative_path}\n\n{content}"
            self.vector_store.add_documents(
                ids=[f"file:{relative_path}"],
                documents=[file_doc],
                metadatas=[{"path": relative_path, "type": "file"}],
            )

            # Index classes and functions granularly
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    source_segment = ast.get_source_segment(content, node)
                    if source_segment and len(source_segment.strip()) > 10:
                        node_type = "class" if isinstance(node, ast.ClassDef) else "function"
                        node_id = f"{node_type}:{relative_path}:{node.name}:{node.lineno}"

                        # Add context to the document itself for better embedding
                        doc_with_context = (
                            f"{node_type.capitalize()} {node.name} in {relative_path}:\n\n"
                            f"{source_segment}"
                        )

                        self.vector_store.add_documents(
                            ids=[node_id],
                            documents=[doc_with_context],
                            metadatas=[
                                {
                                    "path": relative_path,
                                    "type": node_type,
                                    "name": node.name,
                                    "line": node.lineno,
                                    "file": relative_path,
                                }
                            ],
                        )
        except Exception as e:
            print(f"Error indexing {file_path}: {e}")
