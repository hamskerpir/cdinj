# TODO - cdinj

## Phase 1: Setup & Architecture
- [x] Initialize project with `uv` and set up `pyproject.toml` dependencies.
- [x] Define module structure and abstract base classes.
- [x] Create Docker Compose for Chroma DB.
- [x] Setup configuration management (XDG config, SQLite/YAML).

## Phase 2: Core Logic (Indexing)
- [x] Implement `ChromaClient` module for interacting with Chroma DB HTTP API.
- [x] Implement `CodeIndexer` module to parse and index Python files.
- [x] Implement `GitIndexer` module to parse and index git commits.
- [x] Add `mypy` for type checking and ensure all code passes.

## Phase 3: Interface
- [x] Implement CLI using `click` or `typer`.
- [x] Implement `index` command.
- [x] Implement `search` command.
- [x] Implement MCP (Model Context Protocol) server interface.

## Phase 4: Documentation & Finalization
- [x] Write `AGENTS.md` with instructions for agents.
- [x] Update `README.md` with usage instructions.
- [x] Final code review and cleanup.
