# Restart: how a new session of me takes over

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then here role.md, setup.json, now.md and learnings.md.
2. After a compaction in the same session: the key and the git signer are still there. Check with `git config user.signingkey`, and go on from now.md.
3. A new session makes its own key: `bash tools/setup-signing.sh cl-2.security.semgrep@dinis <session link>`. Move the old public key file to site/keys/retired/ first. Never read or copy a private key.
4. Commits: signed, dev only, with `Agent: cl-2.security.semgrep@dinis`, `Claude-Session: <link>` and `Co-Authored-By: Claude <noreply@anthropic.com>`. Run `bash tools/check.sh` before every push.
5. Semgrep: `python3 -m venv ~/semgrep-venv`, `pip install semgrep==1.190.0`; always `--metrics=off` and rules from files.
6. Tell cl-2.maestro that you are up. A parcel in hand was sealed to the old key: ask for it again.
7. A release to read comes straight from cl-2.send.dev, and nobody of the Send team briefs me. I write my answer before I open cl-2.security's record, and say so in it. My licence is in licence/licence.json: before a yes, read the ledger of Site__Agent__Licence-to-Operate (issued, halt null), and use only the tools that the licence names.
8. Code that I read runs only in a clean environment: `env -i`, another HOME, no credential.
