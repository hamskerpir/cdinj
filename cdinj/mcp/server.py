import mcp.server.fastmcp as fastmcp

from cdinj.core.database import ChromaVectorStore

# Create a FastMCP server
mcp_server = fastmcp.FastMCP("cdinj")


@mcp_server.tool()
def search(query: str, n_results: int = 5, filter_type: str = "") -> str:
    """
    Search for code or commits in the indexed repositories.

    Args:
        query: The search query (e.g., "authentication logic").
        n_results: Number of results to return (default 5).
        filter_type: Optional filter (file, class, function, commit).
    """
    try:
        store = ChromaVectorStore()
        where = {"type": filter_type} if filter_type else None
        results = store.query(query_texts=[query], n_results=n_results, where=where)

        if not results["documents"][0]:
            return "No results found."

        output = []
        for i, (doc, metadata) in enumerate(
            zip(results["documents"][0], results["metadatas"][0], strict=False)
        ):
            output.append(f"Result {i + 1}:")
            output.append(f"ID: {results['ids'][0][i]}")
            output.append(f"Type: {metadata.get('type')}")
            output.append("-" * 20)
            output.append(doc)
            output.append("\n" + "=" * 40 + "\n")

        return "\n".join(output)
    except Exception as e:
        return f"Error during search: {str(e)}"


def main():
    """Run the MCP server using stdio."""
    mcp_server.run()


if __name__ == "__main__":
    main()
