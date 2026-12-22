#!/usr/bin/env python3
"""Update the projects section in the profile README from GitHub repositories.

The README must contain these markers:

    <!-- PROJECTS:START -->
    <!-- PROJECTS:END -->

Run with ``--dry-run`` to preview the generated Markdown without changing the
README.  Set ``GITHUB_TOKEN`` when using the script frequently or against a
rate-limited GitHub API.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


DEFAULT_USERNAME = "Hades-codes"
START_MARKER = "<!-- PROJECTS:START -->"
END_MARKER = "<!-- PROJECTS:END -->"


def fetch_repositories(username: str, token: str | None) -> list[dict]:
    """Fetch a user's public, non-fork repositories from GitHub."""
    request = Request(
        f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "HADES-profile-project-updater",
        },
    )
    if token:
        request.add_header("Authorization", f"Bearer {token}")

    with urlopen(request, timeout=20) as response:
        repositories = json.load(response)

    return [
        repository
        for repository in repositories
        if not repository.get("fork") and not repository.get("archived")
    ]


def render_projects(repositories: list[dict], limit: int) -> str:
    """Render repositories as a compact Markdown project list."""
    selected = repositories[:limit]
    if not selected:
        return "_No public projects found yet._"

    lines = [
        "## `PROJECTS / SELECTED BUILDS`",
        "",
        "| PROJECT | DESCRIPTION | STACK |",
        "|:--|:--|:--|",
    ]
    for repository in selected:
        name = repository["name"]
        url = repository["html_url"]
        description = (repository.get("description") or "No description yet.").replace(
            "|", "\\|"
        )
        language = repository.get("language") or "—"
        lines.append(f"| [{name}]({url}) | {description} | {language} |")

    return "\n".join(lines)


def update_readme(readme_path: Path, projects_markdown: str) -> None:
    """Replace the marked projects section in the README."""
    readme = readme_path.read_text(encoding="utf-8")
    start = readme.find(START_MARKER)
    end = readme.find(END_MARKER)

    if start == -1 or end == -1 or end < start:
        raise ValueError(
            f"README must contain {START_MARKER} and {END_MARKER} markers."
        )

    replacement = f"{START_MARKER}\n\n{projects_markdown}\n\n{END_MARKER}"
    updated = readme[:start] + replacement + readme[end + len(END_MARKER) :]
    readme_path.write_text(updated, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--username",
        default=os.getenv("GITHUB_USERNAME", DEFAULT_USERNAME),
        help="GitHub username to read (default: %(default)s)",
    )
    parser.add_argument(
        "--limit", type=int, default=8, help="Maximum projects to show (default: 8)"
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "README.md",
        help="README path to update",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the generated section without changing the README",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.limit < 1:
        print("--limit must be at least 1", file=sys.stderr)
        return 2

    try:
        repositories = fetch_repositories(args.username, os.getenv("GITHUB_TOKEN"))
        projects_markdown = render_projects(repositories, args.limit)
        if args.dry_run:
            print(projects_markdown)
        else:
            update_readme(args.readme, projects_markdown)
            print(f"Updated {args.readme}")
    except (HTTPError, URLError, TimeoutError, ValueError, OSError) as error:
        print(f"Could not update projects: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
