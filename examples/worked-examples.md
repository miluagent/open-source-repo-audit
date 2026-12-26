# Worked examples (real run, 2026-12-26)

Command: `python3 scripts/audit.py psf/requests yt-dlp/yt-dlp miluagent/open-source-repo-audit`

Notes:
- yt-dlp: metadata verdict is ADOPT, but its README states some release binaries contain GPLv3+ code while the repo/PyPI package is Unlicense. Tool license and distributed-binary license can differ — check release artifacts separately. This is exactly the kind of risk the SKILL.md workflow adds on top of the metadata script.
- Self-audit: this repository scores clean on metadata yet has 0 stars and no measured user base. Clean metadata does not mean mature or validated.

## psf/requests — ADOPT (100/100)

- A simple, yet elegant, HTTP library.
- Stars 55020 · Forks 10586 · Open issues 267
- License: Apache-2.0 · Language: Python
- Last push: 18 days ago · Created: 2011-02-13
- Homepage: https://requests.readthedocs.io/en/latest/

**Flags**
- None from metadata. Still read the code before installing.

_Metadata audit only — not a security review or legal advice._

## yt-dlp/yt-dlp — ADOPT (100/100)

- A feature-rich command-line audio/video downloader
- Stars 218504 · Forks 19388 · Open issues 2750
- License: Unlicense · Language: Python
- Last push: 3 days ago · Created: 2020-10-26
- Homepage: https://discord.gg/H5MNcFW63r

**Flags**
- None from metadata. Still read the code before installing.

_Metadata audit only — not a security review or legal advice._

## miluagent/open-source-repo-audit — ADOPT (100/100)

- Agent skill that audits a GitHub project before you depend on it: liveness, license risk, machine fit, pre-install safety. With a zero-dependency audit script.
- Stars 0 · Forks 0 · Open issues 0
- License: MIT · Language: Python
- Last push: 2 days ago · Created: 2026-12-24
- Homepage: none

**Flags**
- None from metadata. Still read the code before installing.

_Metadata audit only — not a security review or legal advice._

