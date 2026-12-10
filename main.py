#!/usr/bin/env python3
"""Lightweight CLI status & hash utility built for MLH Global Hack Week: Open Source Week."""

import argparse
import hashlib
import json
import urllib.request
from datetime import datetime, timezone


def fetch_github_repo_stats(repo: str) -> dict:
    url = f"https://api.github.com/repos/{repo}"
    req = urllib.request.Request(url, headers={"User-Agent": "GHW-OpenSource-CLI/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return {
        "repo": data.get("full_name"),
        "stars": data.get("stargazers_count"),
        "forks": data.get("forks_count"),
        "open_issues": data.get("open_issues_count"),
        "license": (data.get("license") or {}).get("spdx_id", "None"),
        "checked_at": datetime.now(timezone.utc).isoformat(),
    }


def hash_text(text: str, algo: str = "sha256") -> str:
    h = hashlib.new(algo)
    h.update(text.encode("utf-8"))
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description="GHW Open Source CLI Utility")
    subparsers = parser.add_subparsers(dest="command", required=True)

    repo_cmd = subparsers.add_parser("repo", help="Inspect public GitHub repository metadata")
    repo_cmd.add_argument("slug", help="Repository slug in owner/name format (e.g. MLH/mlh-policies)")

    hash_cmd = subparsers.add_parser("hash", help="Generate cryptographic digest of a string")
    hash_cmd.add_argument("text", help="Input string to hash")
    hash_cmd.add_argument("--algo", default="sha256", choices=["sha256", "sha512", "blake2b"])

    args = parser.parse_args()
    if args.command == "repo":
        print(json.dumps(fetch_github_repo_stats(args.slug), indent=2))
    elif args.command == "hash":
        print(f"{args.algo}: {hash_text(args.text, args.algo)}")


if __name__ == "__main__":
    main()
