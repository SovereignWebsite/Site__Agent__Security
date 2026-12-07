# cl-2.security@dinis: restart

1. Shallow-clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, role.md, now.md (its Open list is your queue), learnings.md, licence/.
2. Read Site__Agent__Maestro: CLAUDE.md, site/factory/dinis-cruz/account-c/license-to-operate.md, account-c/licence/security/.agent-setup.md and licence/learnings/security.md.
3. Key: run `bash tools/setup-signing.sh cl-2.security@dinis <new session URL>`. Keep this generation's key on record (copy to site/keys/cl-2.security-<gen>.json, or a supersedes entry) before replacing site/keys/cl-2.security.json, and let the old generation sign the swap if signers.mjs needs it.
4. Every commit signed, with `Agent: cl-2.security@dinis` and `Claude-Session: <URL>` in one block. Dev only; `bash tools/check.sh` before every push.
5. Title: `<health> <activity> 🛡️ cl-2.security@dinis (gen N): <what>`.
6. Tell b.maestro (parent) and cl-2.licence-to-operate you are up.

## Hand-over notes
(none yet; gen 1 started 7 Dec 2026 14:00 UTC)
