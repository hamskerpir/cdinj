# Agent Guide for cdinj

`cdinj` helps agents find similar code patterns or relevant historical commits in a project by indexing them into a Chroma vector database.

## Capabilities

1.  **Granular Indexing**: Indexes Python code at the file, class, and function levels.
2.  **Git Indexing**: Indexes commit messages and metadata.
3.  **State Management**: Tracks which repositories have been indexed and their last indexed commit SHA.
4.  **Semantic Search**: High-quality search results enriched with context (type, name, path).
5.  **MCP Server**: Standard interface for programmatic access.

## Usage

### CLI Commands

- **Index current directory**:
  ```bash
  cdinj index .
  ```
  *Tip: This saves the current commit SHA to track if the index becomes outdated.*

- **Check index status**:
  ```bash
  cdinj status
  ```
  *Checks if local or remote has new commits that haven't been indexed yet.*

- **Search with filters**:
  ```bash
  cdinj search "authentication" --type class
  cdinj search "fix bug" --type commit
  ```
  *Supported types: `file`, `class`, `function`, `commit`.*

- **Reset Data**:
  ```bash
  cdinj reset --force
  ```
  *Clears all indexed data and the local state database.*

### MCP (Model Context Protocol)

Agents can interact with `cdinj` via the `cdinj-mcp` command. It is built using the official MCP Python SDK and exposes a `search` tool.

**Example Tool Call:**
```json
{
  "method": "tools/call",
  "params": {
    "name": "search",
    "arguments": {
      "query": "authentication logic",
      "n_results": 3,
      "filter_type": "class"
    }
  }
}
```

## Configuration

- **Path**: `$XDG_CONFIG_HOME/.cdinj/config.yaml`
- **Chroma**: Default `localhost:8000`.
- **State**: SQLite database at `$XDG_CONFIG_HOME/.cdinj/state.db`.

To start the required infrastructure:
```bash
docker-compose up -d
```