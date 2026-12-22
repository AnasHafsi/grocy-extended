"""Prepend a "### <version> (<date>)" section to fork-changelog.md, built from the
PRs merged into the current branch since the last version tag.

Usage: prepare_changelog.py <version> <last_tag>
Needs: git, an authenticated gh CLI (GH_TOKEN), run from the repo root.
"""
import datetime
import json
import os
import re
import subprocess
import sys

PATH = "fork-changelog.md"


def run(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def main():
    version, last_tag = sys.argv[1], sys.argv[2]
    text = open(PATH).read()

    subjects = run("git", "log", "--first-parent", "--merges", "--format=%s", f"{last_tag}..HEAD").splitlines()
    numbers = []
    for subject in subjects:
        m = re.match(r"Merge pull request #(\d+) ", subject)
        if m:
            numbers.append(int(m.group(1)))

    entries = []
    for number in sorted(numbers):
        if f"(#{number})" in text:
            continue  # already listed by hand
        repo_args = ["--repo", os.environ["GITHUB_REPOSITORY"]] if os.environ.get("GITHUB_REPOSITORY") else []
        pr = json.loads(run("gh", "pr", "view", str(number), *repo_args, "--json", "title,author"))
        title = " ".join(pr["title"].split())
        if "dependabot" in pr["author"]["login"].lower() or title.startswith("docs(changelog)"):
            continue
        entries.append(f"- {title} (#{number})")

    if not entries:
        print(f"No new PRs since {last_tag}; nothing to add.")
        sys.exit(1)

    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    section = f"### {version} ({today})\n" + "\n".join(entries) + "\n\n"
    open(PATH, "w").write(section + text)
    print(f"Added {len(entries)} entries under {version}")


main()
