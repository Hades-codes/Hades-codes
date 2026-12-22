
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "Hades-codes"
PROFILE_REPO = "Hades-codes"
README_PATH = Path("README.md")

# False = show original projects only.
# True = include forked repositories too.
INCLUDE_FORKS = False


def fetch_repositories():
    repositories = []
    page = 1

    while True:
        url = (
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?type=owner&sort=pushed&direction=desc"
            f"&per_page=100&page={page}"
        )

        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "HADES-Profile-Project-Updater",
            },
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            batch = json.loads(response.read().decode("utf-8"))

        repositories.extend(batch)

        if len(batch) < 100:
            break

        page += 1

    return repositories


def clean_markdown(value):
    if not value:
        return "No description added yet."

    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("|", "&#124;")
        .replace("\n", " ")
        .strip()
    )


def generate_project_section(repositories):
    projects = []

    for repo in repositories:
        if repo["name"].lower() == PROFILE_REPO.lower():
            continue

        if repo["private"]:
            continue

        if repo["fork"] and not INCLUDE_FORKS:
            continue

        projects.append(repo)

    if not projects:
        return (
            "_No public projects found yet. "
            "Create a public repository to see it here._"
        )

    lines = [
        f"**{len(projects)} public project(s) detected.**",
        "",
        "| PROJECT | DESCRIPTION | LANGUAGE | STARS |",
        "|:--|:--|:--|--:|",
    ]

    for repo in projects:
        name = clean_markdown(repo["name"])
        description = clean_markdown(repo.get("description"))
        language = clean_markdown(repo.get("language") or "Other")
        stars = repo.get("stargazers_count", 0)
        url = repo["html_url"]

        lines.append(
            f"| [{name}]({url}) "
            f"| {description} "
            f"| {language} "
            f"| ⭐ {stars} |"
        )

    return "\n".join(lines)


def update_readme(project_section):
    readme = README_PATH.read_text(encoding="utf-8")

    start_marker = "<!-- PROJECTS:START -->"
    end_marker = "<!-- PROJECTS:END -->"

    if start_marker not in readme or end_marker not in readme:
        raise ValueError(
            "Project markers are missing from README.md. "
            "Add PROJECTS:START and PROJECTS:END first."
        )

    start = readme.index(start_marker) + len(start_marker)
    end = readme.index(end_marker)

    if start > end:
        raise ValueError("Project markers are in the wrong order.")

    updated = (
        readme[:start]
        + "\n\n"
        + project_section
        + "\n\n"
        + readme[end:]
    )

    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print("README project section updated.")
    else:
        print("No project changes detected.")


if __name__ == "__main__":
    print(f"Fetching public repositories for {USERNAME}...")

    repos = fetch_repositories()
    project_section = generate_project_section(repos)

    update_readme(project_section)

    print("Project portfolio refresh completed.")
