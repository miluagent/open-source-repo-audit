#!/usr/bin/env python3
"""Audit a public GitHub repository before you depend on it.

Zero dependencies, no token required for public repos.
Usage: python3 audit.py owner/repo [owner/repo ...]
Prints a Markdown due-diligence report per repo.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

API = "https://api.github.com/repos/{}"
PERMISSIVE = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "Unlicense", "0BSD"}
COPYLEFT = {"GPL-2.0", "GPL-3.0", "AGPL-3.0", "LGPL-2.1", "LGPL-3.0", "MPL-2.0", "EPL-2.0"}


def fetch(slug):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "repo-audit-skill"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    req = urllib.request.Request(API.format(slug), headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def days_since(iso):
    if not iso:
        return None
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return (datetime.now(timezone.utc) - dt).days


def audit(slug):
    d = fetch(slug)
    flags, score = [], 100
    if d.get("archived"):
        flags.append("ARCHIVED by owner — treat as dead unless you plan to fork and maintain it.")
        score -= 50
    pushed = days_since(d.get("pushed_at"))
    if pushed is None:
        flags.append("No push timestamp — cannot verify activity.")
        score -= 20
    elif pushed > 365:
        flags.append(f"Last push {pushed} days ago — likely abandoned.")
        score -= 35
    elif pushed > 180:
        flags.append(f"Last push {pushed} days ago — maintenance slowing down.")
        score -= 15
    lic = (d.get("license") or {}).get("spdx_id")
    if not lic or lic == "NOASSERTION":
        flags.append("No clear license — default copyright applies; do not reuse code commercially.")
        score -= 30
    elif lic in COPYLEFT:
        flags.append(f"Copyleft license ({lic}) — check obligations before commercial use.")
        score -= 10
    elif lic not in PERMISSIVE:
        flags.append(f"Non-standard license ({lic}) — read it before depending on this.")
        score -= 10
    if d.get("fork"):
        flags.append("This is a fork — audit the upstream original too.")
        score -= 5
    issues = d.get("open_issues_count", 0)
    stars = d.get("stargazers_count", 0)
    if issues > 500 and pushed and pushed > 90:
        flags.append(f"{issues} open issues and slow pushes — maintainer may be overwhelmed.")
        score -= 10
    verdict = "ADOPT" if score >= 80 else "TRIAL" if score >= 55 else "AVOID"
    lines = [
        f"## {d['full_name']} — {verdict} ({max(score, 0)}/100)",
        "",
        f"- {d.get('description') or 'No description.'}",
        f"- Stars {stars} · Forks {d.get('forks_count', 0)} · Open issues {issues}",
        f"- License: {lic or 'none detected'} · Language: {d.get('language') or 'n/a'}",
        f"- Last push: {pushed} days ago · Created: {d.get('created_at', '')[:10]}",
        f"- Homepage: {d.get('homepage') or 'none'}",
        "",
        "**Flags**",
    ]
    lines += [f"- {f}" for f in flags] or ["- None from metadata. Still read the code before installing."]
    lines += ["", "_Metadata audit only — not a security review or legal advice._", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for slug in sys.argv[1:]:
        try:
            print(audit(slug.strip().removeprefix("https://github.com/").strip("/")))
        except Exception as e:  # noqa: BLE001 - report and continue
            hint = ""
            if "403" in str(e):
                hint = ("\nUnauthenticated GitHub API is rate-limited (60 req/hour per IP). "
                        "Set GITHUB_TOKEN to a free personal access token and retry.\n")
            print(f"## {slug} — ERROR\n\nCould not fetch: {e}\n{hint}")
