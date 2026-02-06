from pathlib import Path

import click
from git import Repo

from cdinj.core.config import settings
from cdinj.core.database import ChromaVectorStore
from cdinj.core.state import StateManager
from cdinj.indexers.code import CodeIndexer
from cdinj.indexers.git import GitIndexer


@click.group()
def cli():
    """cdinj: Code Injection - Index and search code/commits."""
    pass


@cli.command()
@click.argument("path", default=".", type=click.Path(exists=True))
def index(path):
    """Index code and commits in the given path."""
    p = Path(path).resolve()
    store = ChromaVectorStore()

    click.secho(f"🚀 Indexing code in {p}...", fg="cyan", bold=True)
    code_indexer = CodeIndexer(store)
    code_indexer.index(p)

    click.secho(f"📜 Indexing git commits in {p}...", fg="cyan", bold=True)
    git_indexer = GitIndexer(store)
    git_indexer.index(p)

    # Update state with latest SHA
    try:
        repo = Repo(p, search_parent_directories=True)
        if repo.heads:
            sha = repo.head.commit.hexsha
            state = StateManager()
            state.update_repo(str(p), sha)
            click.secho("📍 Saved state: ", nl=False)
            click.secho(sha[:8], fg="yellow", bold=True)
    except Exception as e:
        click.secho(f"⚠️  Could not save repo state: {e}", fg="red")

    click.secho("\n✨ Indexing complete!", fg="green", bold=True)


@cli.command()
def status():
    """Check if indexed repositories are outdated."""
    state = StateManager()
    repos = state.get_repos()

    if not repos:
        click.secho("📭 No repositories indexed yet.", fg="yellow")
        return

    click.secho("📊 Repository Status Report", fg="white", bold=True, underline=True)

    for path_str, last_sha in repos:
        click.echo("\n" + click.style("● ", fg="blue") + click.style(path_str, bold=True))
        click.secho("  Indexed SHA: ", nl=False, dim=True)
        click.secho(last_sha[:8], fg="yellow")

        p = Path(path_str)
        if not p.exists():
            click.secho("  Status: ❌ Error - Path no longer exists.", fg="red")
            continue

        try:
            repo = Repo(p)
            current_local_sha = repo.head.commit.hexsha

            if current_local_sha != last_sha:
                click.secho("  Status: ⚠️  OUTDATED", fg="red", bold=True, nl=False)
                click.secho(f" (Local at {current_local_sha[:8]}, indexed {last_sha[:8]})")
            else:
                click.secho("  Status: ✅ Up-to-date with local HEAD.", fg="green")

            click.secho("  📡 Fetching remote...", fg="bright_black", nl=False)
            for remote in repo.remotes:
                remote.fetch()
            click.echo("\r", nl=False)  # Clear the fetching line

            active_branch = repo.active_branch
            tracking = active_branch.tracking_branch()

            if tracking:
                remote_sha = tracking.commit.hexsha
                if remote_sha != current_local_sha:
                    click.secho(
                        f"  Remote: ⬆️  New commits on {tracking.name} ({remote_sha[:8]})",
                        fg="magenta",
                    )
                else:
                    click.secho(f"  Remote: 🤝 Matches {tracking.name}", fg="green")
            else:
                click.secho("  Remote: ❓ No tracking branch.", fg="bright_black")

        except Exception as e:
            click.secho(f"  Status: ⚠️  Error checking status: {e}", fg="red")


@cli.command()
@click.argument("query")
@click.option("--n-results", default=5, help="Number of results to return.")
@click.option("--type", "filter_type", help="Filter by type (file, class, function, commit).")
def search(query, n_results, filter_type):
    """Search for similar code or commits."""
    store = ChromaVectorStore()
    click.secho("🔍 Searching for: ", nl=False)
    click.secho(f"'{query}'", fg="magenta", italic=True)
    if filter_type:
        click.secho(f"  [Filter: {filter_type}]", fg="bright_black")

    where = {"type": filter_type} if filter_type else None
    results = store.query(query_texts=[query], n_results=n_results, where=where)

    if not results["documents"][0]:
        click.secho("❌ No results found.", fg="yellow")
        return

    for i, (doc, metadata) in enumerate(
        zip(results["documents"][0], results["metadatas"][0], strict=False)
    ):
        click.echo("\n" + click.style("━" * 40, fg="bright_black"))
        click.secho(f"Result {i + 1}", fg="blue", bold=True)

        path_sha = results["ids"][0][i]
        m_type = metadata.get("type", "unknown")

        click.secho("  • Type: ", nl=False, dim=True)
        click.secho(m_type, fg="cyan")

        click.secho("  • Source: ", nl=False, dim=True)
        click.secho(path_sha, fg="white")

        click.echo(click.style("  " + "┈" * 10, fg="bright_black"))

        # Show first few lines of the document with indentation
        lines = doc.split("\n")[:10]
        for line in lines:
            click.echo(f"    {line}")
        if len(doc.split("\n")) > 10:
            click.secho("    ...", fg="bright_black")


@cli.command()
@click.option("--force", is_flag=True, help="Force reset without confirmation.")
def reset(force):
    """Clear all indexed data and state."""
    if not force:
        if not click.confirm("Are you sure you want to clear all indexed data and state?"):
            return

    # Clear Chroma
    try:
        store = ChromaVectorStore()
        # Chroma client doesn't have a direct 'clear' on collection easily
        # via HttpClient in all versions but we can delete the collection and recreate it.
        client = store.client
        client.delete_collection(settings.chroma_collection_name)
        client.get_or_create_collection(settings.chroma_collection_name)
        click.secho("🗑️  Chroma collection cleared.", fg="green")
    except Exception as e:
        click.secho(f"⚠️  Error clearing Chroma: {e}", fg="red")

    # Clear State
    try:
        state_db = settings.config_dir / "state.db"
        if state_db.exists():
            state_db.unlink()
            click.secho("🗑️  State database cleared.", fg="green")
    except Exception as e:
        click.secho(f"⚠️  Error clearing state: {e}", fg="red")


if __name__ == "__main__":
    cli()
