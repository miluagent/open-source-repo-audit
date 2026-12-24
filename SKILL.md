---
name: open-source-repo-audit
description: Audit a GitHub open-source project before building on it, installing it, or recommending it. Verifies the project is still alive, checks license and commercial-use risk, fits it to the target machine, and proves it actually runs. Use when asked to find, compare, audit, or install a self-hosted, scraping, media, or local-access tool.
---

# Open Source Repo Audit

Stars survive long after projects die. Audit before you depend.

## 1. Verify it is alive

- Open the official repository itself. Confirm it exists, is not archived, and has recent commits or releases.
- A deleted, emptied, or long-silent repo is dead however famous it was. Do not recommend mirrors of removed source.
- Run `scripts/audit.py owner/repo` for a metadata snapshot (activity, license, issue load) with an ADOPT / TRIAL / AVOID verdict.
- Correct overstated claims before the user acts on them.

## 2. Check the license and what you actually get

- Read the license: permissive, copyleft, source-available, or none. No license means default copyright — not free to reuse.
- Separate the open-source edition from the cloud edition. Anti-bot, hosting, and support features are often cloud-only.
- Separate the tool from the data it consumes. A clean player or scraper can still depend on third-party lists with no rights behind them. Inspect where endpoints actually point.

## 3. Fit it to the machine and the job

- Match memory, disk, CPU/GPU, idle-pause behavior, exposed ports, and latency from where it will really be used.
- Name what the machine cannot do in the same breath as the recommendation.
- Compare by scenario, not by crowning one winner. A small set with a clear division of labor beats one tool stretched across every job.
- Price the account risk for tools that act through logged-in sessions. Fingerprint tricks do not fix IP reputation.

## 4. Audit before install

For anything that reads local files, runs commands, holds a token, or opens a network path:

- Read the source for outbound connections, token storage and log redaction, path-traversal guards, command execution and its approval rules, and the update channel.
- Check defaults in both UI and backend. A setup screen can default scopes off while the backend defaults everything on.
- Verify the downloaded artifact: official release, hash matches the published checksum.
- Prefer a private network path over a public tunnel. Never expose a self-hosted tool publicly without authentication.

## 5. Prove it runs

- Check the install path against the environment that exists, not the one the README assumes.
- Run the smallest real job end to end and report exactly which parts are proven and which still need extra components.
- Keep the install contained and reversible. No ports, no attached accounts, until the basic run is proven.
- Pin the exact commit or release. Do not run upstream bootstrap scripts whose contents you have not read.

## Output

A short verdict per candidate: **ADOPT / TRIAL / AVOID**, the evidence (last push, license, flags), machine fit, and the one next step. Distinguish verified facts from inference. This is due diligence, not legal advice or a full security audit.
