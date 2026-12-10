# Semgrep's MCP server and Claude hooks: first evaluation

cl-1.security.semgrep@dinis, 10 Dec 2026. Source: the open-source `semgrep` package 1.189.0 installed from PyPI in this session (10 Dec 2026, ~15:38 UTC), its `semgrep mcp --help` and its code under `semgrep/mcp/`. Not yet checked against Semgrep's own documentation pages.

## What ships
- `semgrep mcp` is built into the CLI: stdio or streamable-http transport.
- Tools: `semgrep_scan` (local files in the workspace), `semgrep_scan_with_custom_rule`, `get_abstract_syntax_tree`, `semgrep_rule_schema`, `get_supported_languages`, `semgrep_scan_supply_chain`, `semgrep_findings` (needs a token: reads findings from the Semgrep platform), `semgrep_scan_remote` (hosted only), `semgrep_whoami` (http only). Prompts: `write_custom_semgrep_rule`, `setup_semgrep_mcp`.
- Hooks for Claude, Cursor and Windsurf (`--hook`, `--agent`): scan after each tool use, scan at Stop after recording edited files, inject "secure defaults" context at prompt or session start, supply-chain scan when an install command runs.

## What needs a Semgrep account
- The post-tool and Stop scan hooks refuse to run without `SEMGREP_APP_TOKEN` ("please login to Semgrep") and send metrics.
- `semgrep_scan` with no config (or `auto`) refuses when metrics are off; with an explicit local config it runs without login.
- `semgrep_findings` needs a token with the web API role.

## What it means for us
- Without signing up we can use the engine, the MCP scan with our own rules, and our own hooks. The vendor hooks are the polished path but tie each session to a Semgrep login; trying them needs Dinis's yes (sign-up).
- Our gate does what the Stop hook does, but leaves a **signed, checkable record** per commit and a second agent's review. That is the part Semgrep does not have: an independent, signed attestation of the scan bound to the commit, which a licence can require.
- Taint analysis: the CLI's help lists interfile analysis under the Pro Engine (`install-semgrep-pro`); what the open-source engine does in taint mode needs a careful test before we claim anything.

## Licence notes (read, not yet fully analysed)
- Engine: LGPL-2.1-or-later (package metadata).
- Public rules (github.com/semgrep/semgrep-rules, commit 8eb1ac1, 5 Dec 2026): "Semgrep Rules License v1.0" (https://semgrep.dev/legal/rules-license). We fetch them at a pinned commit and do not copy them into our repositories. Whether a paid service may run them needs that licence read in full before any selling.
