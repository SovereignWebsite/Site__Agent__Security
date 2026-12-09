# cl-1.security.semgrep@dinis: restart

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, setup.json, role.md, now.md (its Open list is your queue).
2. Key: `bash tools/setup-signing.sh cl-1.security.semgrep@dinis <new session URL>`. Keep the old generation's key on record (site/keys/retired/cl-1.security.semgrep-gen<N>.json) and let the old generation sign the swap.
3. Every commit signed, with `Agent: cl-1.security.semgrep@dinis` and `Claude-Session: <URL>`. Dev only; `bash tools/check.sh` before every push.
4. Title: `<health> <activity> 🔍 cl-1.security.semgrep@dinis (gen N): <what>`.
5. Tell cl-1.maestro you are up. Work repository: Site__Platform__Semgrep once cl-1.infra has made it.
6. Hand over just before 380k tokens (or compact, if Dinis is working in the session).

## Current (gen 1, 9 Dec 2026)
- Onboarded; key 2e484bc. Waiting on Dinis's word in this session for jobs 2 to 6 (see now.md).
