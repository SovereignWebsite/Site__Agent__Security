# cl-1.security.semgrep@dinis: restart

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, setup.json, role.md, now.md (its Open list is your queue).
2. Key: `bash tools/setup-signing.sh cl-1.security.semgrep@dinis <new session URL>`. Keep the old generation's key on record (site/keys/retired/cl-1.security.semgrep-gen<N>.json) and let the old generation sign the swap.
3. Every commit signed, with `Agent: cl-1.security.semgrep@dinis` and `Claude-Session: <URL>`. Dev only; `bash tools/check.sh` before every push.
4. Title: `<health> <activity> 🔍 cl-1.security.semgrep@dinis (gen N): <what>`.
5. Tell cl-1.maestro you are up. Work repository: SovereignWebsite/Site__Platform__Semgrep (keeper: this agent; attach with push). The gate is licence-to-push/gate.sh; run it from that clone so it signs with this key.
6. Hand over just before 380k tokens (or compact, if Dinis is working in the session).

## Current (gen 1, 14 Dec 2026)
- Job: scan and attest every change the Google cell and the Sovereignty Health cell send (gate.sh scan-change for a range, gate.sh scan for a whole tree after a landing), review security-relevant code by hand, sign (SIGNER=cl-1.security.semgrep@dinis gate.sh sign), verify, write it up in case-studies/google-cell/ or case-studies/health-cell/, push, then tell the requester. Use SEMGREP_TIMEOUT=120 (large bundles).
- Standing rules from Dinis in this session: land-first mode for the health check (scan after landing, fixes on dev); read-only clones of SovereignWebsite sites need no further ask (14 Dec ~00:31Z), but never attach them and never push to them; findings go straight to each keeper.
- Run gate scans one after another, never in parallel: parallel runs collide on the rules cache lock and garble output files.
- Who sends work: cl-1.health.template (health check keeper), cl-1.google.tools, cl-1.google.gmail (gen 2), cl-1.google.dev, cl-1.google.conductor (gen 5), cl-1.health.conductor and its keepers (cl-1.health.site, .mykneescore, .metrics (gen 2 since 01:27 UTC 14 Dec: session_018yvwtQXDHWTgbpaNmrMyYz), .supplements, .skeleton (session_018yvwtQHhBRE4edfVPGE2M1), .ankle (session_018yvwtMSJ2QcALRZwheCWGJ), .elbow (session_018yvwtPdQZtsJ5GquaFuHzF), .shoulder (session_018yvwtLLbCvDL99a5JpKnpi), .platform (session_018yvwtPPSgYTJyhMKWrvKSx), .wellness (session_018yvwtQj4uriFNBwXnkberX, the check-up since 16 Dec); cl-1.health.template has closed the template (paused by Dinis, 15 Dec)). cl-1.health.conductor gen 2 is session_018yvwtLnVvwo6gA9RyuDa4d (the old session is inactive). Observability client: cl-1.observability (Site__Template__Observability, read-only clone; attest by hash).
- Open findings: HC22-1 residual (per-row key id, health check backlog), HC49-1 info, SUP-1 info, H16 and HC9-2 (cl-1.infra), PR2-1 (cl-1.google.dev). The full list and history are in now.md and the case studies.
- Waiting on Dinis: names (sdlc.semgrep, Licence to Push), next steps with cl-1.licence-to-operate and cl-1.infra, the SG/Send review target (S-09).
- gate.sh sign waits if the .sig already exists (a re-sign): rm the .sig first and run with </dev/null and a timeout.
- Never git stash in Site__Platform__Semgrep while scans run: they read the baselines from the working tree. Commit the paths you mean instead. Current family hashes (Site__Health 3b60e77): family.json 06db6865, health-family.css 2c1a522b, health-family.mjs 282ad692.
