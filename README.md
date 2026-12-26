# Open Source Repo Audit — an Agent Skill

**Stars survive long after projects die.** This skill teaches your AI agent to audit a GitHub project before you build on it, install it, or recommend it: is it still alive, can you legally use it, does it fit your machine, and does it actually run?

Born from real audits — including recommending a famous scraper whose official repo had already been deleted, and catching a "free" tool whose useful features were cloud-only. The checklist exists so that happens once, not twice.

## What you get

- **`SKILL.md`** — the full audit workflow for Claude Code, Cursor, Codex, and other SKILL.md-compatible agents: liveness check, license & commercial-use risk, machine fit, pre-install source audit, and a prove-it-runs step.
- **`scripts/audit.py`** — zero-dependency Python script that snapshots repo metadata from the GitHub API and returns an **ADOPT / TRIAL / AVOID** verdict with flags.

## Quick start

```bash
python3 scripts/audit.py psf/requests yt-dlp/yt-dlp
```

```
## psf/requests — ADOPT (100/100)
- Stars 53k · License: Apache-2.0 · Last push: 2 days ago
Flags: None from metadata. Still read the code before installing.
```

Unauthenticated GitHub API allows 60 requests/hour per IP. For more, set a free token:

```bash
GITHUB_TOKEN=ghp_xxx python3 scripts/audit.py owner/repo
```

## The five checks

1. **Alive?** Official repo, not archived, recent commits/releases. Deleted or silent = dead, however famous.
2. **Licensed?** Permissive vs copyleft vs source-available vs none. Open-source edition vs cloud edition. Tool vs the data it consumes.
3. **Fits?** Memory, GPU, idle-pause, ports, latency — matched to the real target machine, with limits named up front.
4. **Safe to install?** Outbound connections, token storage, command execution, update channel, artifact hashes, private network over public tunnel.
5. **Proven?** Smallest real job run end to end, pinned version, contained and reversible.

## Use as an agent skill

Copy `SKILL.md` (and `scripts/`) into your agent's skills directory, then ask:

> Audit github.com/owner/repo before I install it on my server.

## Limitations

Metadata audit is a first filter, not a security review or legal advice. A clean score means "worth a closer look", not "safe". Always read the code that will touch your files, tokens, or network.

## License

MIT — use it, fork it, improve it. Issues and PRs welcome.

## Roadmap

- **Milestone 1:** broader documented rules engine over public metadata, per-rule rationale and false-positive notes, fixture test suite.
- **Milestone 2:** machine-readable JSON report with versioned schema, Markdown report, CI integration with exit codes and example workflow, offline cached snapshots.
- **Milestone 3:** documentation, at least five worked examples, community trial with small maintainers, iteration release from trial feedback.

All results MIT-licensed, runnable offline, no account, no telemetry. Worked examples: see `examples/worked-examples.md`. Tests: `python3 -m unittest discover -s tests`.
