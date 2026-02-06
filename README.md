# cdinj (Code Injection)

A powerful CLI tool to index and search Python code and Git commits using Chroma DB. Built for developers and AI agents to find patterns and context across projects.

## Features

- **🎯 Granular Indexing**: Automatically indexes Python files by classes and functions, providing context-aware search results.
- **📜 Git History**: Indexes commit messages and metadata to help find historical context.
- **🔍 Advanced Search**: Semantic search with type filtering (`file`, `class`, `function`, `commit`).
- **📊 Status Tracking**: Track indexed repositories and check if they are outdated compared to local HEAD or remote branches.
- **🎨 Fancy UI**: Rich, colorful CLI output with emojis and structured snippets.
- **🤖 MCP Ready**: Serve as a Model Context Protocol server for seamless AI agent integration.
- **⚙️ XDG Config**: Store settings and state in a standard, configurable location (`$XDG_CONFIG_HOME/.cdinj`).

## Installation

Ensure you have [uv](https://github.com/astral-sh/uv) installed.

```bash
uv sync
```

To install as a global tool:
```bash
uv tool install .
```

## Getting Started

1.  **Start Chroma DB**:
    ```bash
    docker-compose up -d
    ```

2.  **Index your project**:
    ```bash
    uv run cdinj index .
    ```

3.  **Check Status**:
    ```bash
    uv run cdinj status
    ```

4.  **Search**:
    ```bash
    uv run cdinj search "how to implement a singleton" --type class
    ```

5.  **Reset**:
    ```bash
    uv run cdinj reset
    ```

## Development

### Prerequisites

- Python 3.13+
- `uv` package manager
- Docker & Docker Compose

### Type Checking

```bash
uv run mypy cdinj
```

## License

MIT