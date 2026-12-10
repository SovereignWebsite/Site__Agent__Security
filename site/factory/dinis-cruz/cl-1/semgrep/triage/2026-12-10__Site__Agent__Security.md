# Triage: Site__Agent__Security at 1bffd09, 10 Dec 2026

Engine semgrep 1.189.0 (open source, metrics off). Rules: semgrep-rules 8eb1ac1 packs javascript, generic/secrets, bash, html, yaml/github-actions; our poc/rules/agent-hygiene.yml. 425 rules, 371 files, ~14 s.

| Result | Count | Verdict |
|---|---|---|
| GitHub Actions used by tag (pages.yml 6, signers.yml 2) | 8 | **True positive.** A moved tag runs new code in a workflow that deploys. Fix: pin to commit hashes in SovereignWebsite__IaC's seeded workflows. Left open. |
| missing-template-string-indicator | 3 sites (14 hits) | False positive: already template literals. |
| html-in-template-string | 4 | False positive in context: build-time values from the runner. |
| detect-redos (agent-name regex) | 1 | False positive: mandatory separator stops backtracking. |
| detect-non-literal-regexp | 1 | False positive: fixed, escaped input. |
| missing-integrity on rel=canonical | 1 | False positive: loads nothing. Upstream rule could exclude canonical. |
| unquoted command substitution | 1 | Intended word splitting. |

No secrets found by generic/secrets. Reasons per finding are in poc/baseline.json.
