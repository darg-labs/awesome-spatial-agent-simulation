#!/usr/bin/env python3
"""Build data/corpus.csv from the entries in README.md.

Uses only the Python standard library and the GitHub CLI (`gh`), which must be
installed and authenticated. For every entry that links to a GitHub repository,
the script asks the GitHub API for the canonical owner/name (following renames),
star count, licence, last push time, archive status and description. Entries
that link elsewhere (papers, other hosts) are written with those columns empty.

Usage:
    python3 scripts/build_corpus.py [--readme README.md] [--out data/corpus.csv]
"""

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

COLUMNS = [
    "section",
    "name",
    "url",
    "owner_repo",
    "stars",
    "license_spdx",
    "pushed_at",
    "archived",
    "description_from_github",
]

ENTRY_RE = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)")
GITHUB_RE = re.compile(r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/#?]+)/?$")
SKIP_SECTIONS = {"Contents"}


def parse_entries(readme: Path):
    section = None
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section is None or section in SKIP_SECTIONS:
            continue
        match = ENTRY_RE.match(line)
        if not match or match.group("url").startswith("#"):
            continue
        yield section, match.group("name"), match.group("url")


def github_metadata(owner: str, repo: str) -> dict:
    result = subprocess.run(
        ["gh", "api", f"repos/{owner}/{repo}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh api failed for {owner}/{repo}: {result.stderr.strip()}")
    data = json.loads(result.stdout)
    licence = data.get("license") or {}
    return {
        "owner_repo": data.get("full_name", f"{owner}/{repo}"),
        "stars": data.get("stargazers_count", ""),
        "license_spdx": licence.get("spdx_id") or "",
        "pushed_at": data.get("pushed_at") or "",
        "archived": str(bool(data.get("archived"))).lower(),
        "description_from_github": (data.get("description") or "").strip(),
    }


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=root / "README.md")
    parser.add_argument("--out", type=Path, default=root / "data" / "corpus.csv")
    args = parser.parse_args()

    rows = []
    failures = []
    for section, name, url in parse_entries(args.readme):
        row = {"section": section, "name": name, "url": url}
        match = GITHUB_RE.match(url)
        if match:
            try:
                row.update(github_metadata(match.group("owner"), match.group("repo")))
            except RuntimeError as err:
                failures.append(str(err))
        rows.append({col: row.get(col, "") for col in COLUMNS})

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}")
    for failure in failures:
        print(failure, file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
