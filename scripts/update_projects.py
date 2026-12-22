#!/usr/bin/env python3
"""Synchronize the GitHub project archive in the profile README."""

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
API_URL = "https://api.github.com/users/{username}/repos"
README_PATH = Path(__file__).resolve().parents[1] / "README.md"


class GitHubAPIError(RuntimeError):
    """Raised when GitHub cannot provide a usable repository response."""


def fetch_repositories(username: str, token: str | None) -> list[dict]:
    """Fetch every repository visible in the user's public repository list."""
    repositories: list[dict] = []
    page = 1

    while True:
        url = (
            f"{API_URL.format(username=username)}"
            f"?type=owner&per_page=100&sort=updated&page={page}"
        )
        request = Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "HADES-profile-project-updater",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        if token:
            request.add_header("Authorization", f"Bearer {token}")

        try:
            with urlopen(request, timeout=30) as response:
                payload = json.load(response)
        except HTTPError as error:
            remaining = error.headers.get("X-RateLimit-Remaining", "unknown")
            try:
                details = json.loads(error.read().decode("utf-8"))
                message = details.get("message", str(error))
            except (OSError, json.JSONDecodeError):
                message = str(error)
            raise GitHubAPIError(
                f"GitHub API request failed ({error.code}): {message}. "
                f"Rate-limit remaining: {remaining}."
            ) from error
        except URLError as error:
            raise GitHubAPIError(f"Could not reach the GitHub API: {error.reason}") from error
        except TimeoutError as error:
            raise GitHubAPIError("The GitHub API request timed out.") from error

        if not isinstance(payload, list):
            raise GitHubAPIError("GitHub API returned an unexpected response shape.")

        repositories.extend(payload)
        print(f"Fetched API page {page}: {len(payload)} repositories.")

        if len(payload) < 100:
            break
        page += 1

    return repositories


def clean_markdown(value: object, fallback: str) -> str:
    """Escape user-controlled repository text for a Markdown table cell."""
    if value is None or str(value).strip() == "":
        return fallback
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("|", "&#124;")
        .replace("\r", " ")
        .replace("\n", " ")
        .strip()
    )


def select_projects(
    repositories: list[dict], username: str, profile_repo: str
) -> tuple[list[dict], dict[str, int]]:
    """Keep public, non-fork repositories except the profile repository itself."""
    selected: list[dict] = []
    excluded = {"profile repository": 0, "private": 0, "fork": 0, "invalid": 0}
    profile_full_name = f"{username}/{profile_repo}".lower()

    for repository in repositories:
        name = repository.get("name")
        full_name = str(repository.get("full_name", "")).lower()

        if not name or not repository.get("html_url"):
            excluded["invalid"] += 1
        elif full_name == profile_full_name or str(name).lower() == profile_repo.lower():
            excluded["profile repository"] += 1
        elif repository.get("private", False):
            excluded["private"] += 1
        elif repository.get("fork", False):
            excluded["fork"] += 1
        else:
            selected.append(repository)

    return selected, excluded


def render_projects(repositories: list[dict]) -> str:
    """Render all eligible repositories as the profile's project table."""
    if not repositories:
        return "_No public, non-fork projects found yet._"

    lines = [
        f"**{len(repositories)} public project(s) detected.**",
        "",
        "| PROJECT | DESCRIPTION | LANGUAGE | STARS |",
        "|:--|:--|:--|--:|",
    ]
    for repository in repositories:
        name = clean_markdown(repository.get("name"), "Unnamed project")
        description = clean_markdown(
            repository.get("description"), "No description added yet."
        )
        language = clean_markdown(repository.get("language"), "Other")
        stars = repository.get("stargazers_count", 0)
        url = repository["html_url"]
        lines.append(f"| [{name}]({url}) | {description} | {language} | {stars} |")

    return "\n".join(lines)


def update_readme(readme_path: Path, project_section: str) -> bool:
    """Replace only the content between the unique project markers."""
    try:
        readme = readme_path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError(f"Could not read {readme_path}: {error}") from error

    start_positions = [
        position for position in range(len(readme)) if readme.startswith(START_MARKER, position)
    ]
    end_positions = [
        position for position in range(len(readme)) if readme.startswith(END_MARKER, position)
    ]
    if len(start_positions) != 1 or len(end_positions) != 1:
        raise ValueError(
            "README must contain exactly one PROJECTS:START marker and one "
            "PROJECTS:END marker."
        )

    start = start_positions[0] + len(START_MARKER)
    end = end_positions[0]
    if start > end:
        raise ValueError("Project markers are in the wrong order.")

    updated = readme[:start] + f"\n\n{project_section}\n\n" + readme[end:]
    if updated == readme:
        print("README project section is already up to date; no file change needed.")
        return False

    try:
        readme_path.write_text(updated, encoding="utf-8")
    except OSError as error:
        raise ValueError(f"Could not write {readme_path}: {error}") from error
    print("README project section updated.")
    return True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--username",
        default=os.getenv("GITHUB_USERNAME", DEFAULT_USERNAME),
        help="GitHub username to read (default: %(default)s)",
    )
    parser.add_argument(
        "--profile-repo",
        default=None,
        help="Profile repository to exclude (default: same as username)",
    )
    parser.add_argument(
        "--readme", type=Path, default=README_PATH, help="README path to update"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the generated section without changing the README",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    profile_repo = args.profile_repo or args.username
    print(f"Fetching repositories for {args.username}...")

    try:
        repositories = fetch_repositories(args.username, os.getenv("GITHUB_TOKEN"))
        projects, excluded = select_projects(repositories, args.username, profile_repo)
        print(f"Repositories discovered: {len(repositories)}")
        for reason, count in excluded.items():
            if count:
                print(f"Excluded ({reason}): {count}")
        print(f"Repositories included: {len(projects)}")
        for project in projects:
            print(f"Included repository: {project['name']}")
        project_section = render_projects(projects)

        if args.dry_run:
            print("--- generated project section ---")
            print(project_section)
            print("--- end generated project section ---")
            return 0

        print("Updating README...")
        update_readme(args.readme, project_section)
        print("Project archive refresh completed.")
        return 0
    except (GitHubAPIError, ValueError) as error:
        print(f"Project portfolio refresh failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
