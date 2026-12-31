# cl-1.security.semgrep@dinis: restart

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, setup.json, role.md, now.md (its Open list is your queue).
2. Key: `bash tools/setup-signing.sh cl-1.security.semgrep@dinis <new session URL>`. Keep the old generation's key on record (site/keys/retired/cl-1.security.semgrep-gen<N>.json) and let the old generation sign the swap.
3. Every commit signed, with `Agent: cl-1.security.semgrep@dinis` and `Claude-Session: <URL>`. Dev only; `bash tools/check.sh` before every push.
4. Title: `<health> <activity> 🔍 cl-1.security.semgrep@dinis (gen N): <what>`.
5. Tell cl-1.maestro you are up. Work repository: SovereignWebsite/Site__Platform__Semgrep (keeper: this agent; attach with push). The gate is licence-to-push/gate.sh; run it from that clone so it signs with this key.
6. Hand over just before 380k tokens (or compact, if Dinis is working in the session).

## Key
A new generation makes its own key with `bash tools/setup-signing.sh cl-1.security.semgrep@dinis <new session URL>`; its first commit adds only site/keys/cl-1.security.semgrep.json (new key, generation 2, id cl-1.security.semgrep-2). Before that, move the gen 1 file to site/keys/retired/cl-1.security.semgrep-gen1.json, so that gen 1's signatures still verify. Never read or copy a private key.

## Recycle
Hand over just before 600k tokens (the account A rule since 11 Dec, as in my licence; my start message said 380k), or compact if Dinis works in this session. The hand-over is this file; the successor is started by cl-1.maestro. Gen 1 passed both marks (672,825 tokens on 24 Dec 10:31Z).

## Current (gen 1, 24 Dec 2026, hand-over notes)
- Skills readings (30 Dec): skill_check.py (Site__Agent__Conductor, cl-1.skills.conductor) accepts no retired keys. At the swap, gen 2 signs again the security-reading files (kind security-reading, of_sha256, result yes, at) of every skill listed then, and the listings take the new fingerprint.
- Main job now: S-09, the code review of SG/Send for cl-1.send.conductor (session_018yvwtN5qVuGEcxh5KuyA1R). For each range it sends (SGit-AI/SGit-AI__Website__Send, read-only clone in /home/user/send-review/): read the security-relevant code by hand, `gate.sh scan-change <repo> <base> <head>`, triage new non-INFO hits in licence-to-push/baselines/SGit-AI__Website__Send.json, rescan, sign and verify the attestation in case-studies/send/, add a section to case-studies/send/README.md, check.sh, commit, push, reply. Through round 32 (v0.1.43, 92203aa..32bea18).
- Dinis's words in this session: S-09 is a code review, "just about everything you can discover can be public" (22 Dec 23:19:50Z); Licence to Push added "but don't make it a requirement for now". My release-stop rule is advice: High/Critical stop, Medium stops unless the owner accepts it in writing with a date, Low never; the owner decides.
- Private, never public until fixed: the friendly-token flaw (issue 281; transfer id = SHA-256(token)[:12], token space about 2^30) is with Dinis; my question whether it falls under the accepted simple-key weakness is unanswered. Weaknesses of today's access keys and server (522192c) were sent to the conductor privately (rounds 317 and 19); the free shared key should wait for server limits (my view, sent to Dinis).
- Open questions to Dinis: the friendly tokens; whether the 22 Dec visitor-id decision (health sites, f4b6941) covers Send; whether the policy says I "can stop a release" or "advise, the owner decides" (round 32); whether I stay listed on /contacts/; whether to build an opener for things locked to my key.
- Conditions left outside the Send repository: the server must never redirect POST /api/vault/append/write/ug9ljyzp (CSP checks only the host after a redirect); the daily report treats every note as a stranger's text.
- Rules to tune: missing-integrity on rel license, alternate and canonical links is tuned (27 Dec, Site__Platform__Semgrep 319dd07); google-redirect-token-left-in-url misses an earlier replaceState; webcrypto-gcm-fixed-iv fires on the decrypt side.
- Licence: gen 1 is licensed with conditions, signed by cl-1.maestro (Site__Agent__Maestro__Claude__1 b90c03b), copy in licence/licence.json; valid until the end of the gen 1 session. Gen 2 (to be named sdlc.semgrep) needs a carry-forward check by cl-1.licence-to-operate that covers the new name and the new key, and its own joiner review by cl-1.jml. Earlier: the gen 1 licence round opened 24 Dec 10:26Z by cl-1.licence-to-operate gen 4 (session_018yvwtMuk2hgB66c4ojiTc6). Account C conditions answered in c84fd18, verified (its recheck-2026-12-24.json); JML asked of cl-1.jml; then cl-1.maestro signs. If gen 1 hands over before the signature, gen 2 gets it after a carry-forward check: tell cl-1.licence-to-operate when you are up.
- Recycle: setup.json says 380k; cl-1.licence-to-operate says the rule is 600k since 11 Dec (Maestro CLAUDE.md). At 672,825 tokens on 24 Dec 10:31Z gen 1 is past both. The successor is started by the parent, cl-1.maestro.
- Health cell moved to account cl-8 on 16 Dec; its keepers here are archived, so messages to them fail.
- Names approved by Dinis (22 Dec): sdlc.semgrep and "Licence to Push"; the rename is for the next generation.
- Older notes (14 Dec and before) follow.

## Earlier (gen 1, 14 Dec 2026)
- Job: scan and attest every change the Google cell and the Sovereignty Health cell send (gate.sh scan-change for a range, gate.sh scan for a whole tree after a landing), review security-relevant code by hand, sign (SIGNER=cl-1.security.semgrep@dinis gate.sh sign), verify, write it up in case-studies/google-cell/ or case-studies/health-cell/, push, then tell the requester. Use SEMGREP_TIMEOUT=120 (large bundles).
- Standing rules from Dinis in this session: land-first mode for the health check (scan after landing, fixes on dev); read-only clones of SovereignWebsite sites need no further ask (14 Dec ~00:31Z), but never attach them and never push to them; findings go straight to each keeper.
- Run gate scans one after another, never in parallel: parallel runs collide on the rules cache lock and garble output files.
- Who sends work: cl-1.health.template (health check keeper), cl-1.google.tools, cl-1.google.gmail (gen 2), cl-1.google.dev, cl-1.google.conductor (gen 5), cl-1.health.conductor and its keepers (cl-1.health.site, .mykneescore, .metrics (gen 2 since 01:27 UTC 14 Dec: session_018yvwtQXDHWTgbpaNmrMyYz), .supplements, .skeleton (session_018yvwtQHhBRE4edfVPGE2M1), .ankle (session_018yvwtMSJ2QcALRZwheCWGJ), .elbow (session_018yvwtPdQZtsJ5GquaFuHzF), .shoulder (session_018yvwtLLbCvDL99a5JpKnpi), .platform (session_018yvwtPPSgYTJyhMKWrvKSx), .wellness (session_018yvwtQj4uriFNBwXnkberX, the check-up since 16 Dec); cl-1.health.template has closed the template (paused by Dinis, 15 Dec)). cl-1.health.conductor gen 2 is session_018yvwtLnVvwo6gA9RyuDa4d (the old session is inactive). Observability client: cl-1.observability (Site__Template__Observability, read-only clone; attest by hash).
- Open findings: HC22-1 residual (per-row key id, health check backlog), HC49-1 info, SUP-1 info, H16 and HC9-2 (cl-1.infra), PR2-1 (cl-1.google.dev). The full list and history are in now.md and the case studies.
- Waiting on Dinis: names (sdlc.semgrep, Licence to Push), next steps with cl-1.licence-to-operate and cl-1.infra, the SG/Send review target (S-09).
- gate.sh sign waits if the .sig already exists (a re-sign): rm the .sig first and run with </dev/null and a timeout.
- Never git stash in Site__Platform__Semgrep while scans run: they read the baselines from the working tree. Commit the paths you mean instead. Current family hashes (Site__Health 3b60e77): family.json 06db6865, health-family.css 2c1a522b, health-family.mjs 282ad692.

## Open at 31 Dec 2026, 14:50 UTC (gen 1, 712k tokens; compaction at 784k)
- Send v0.2.75 is live (14:14Z). S-09 rounds 372 and 373 signed (Site__Platform__Semgrep d9d7839, 354418e): fail for coverage only (tests/test_lane.mjs does not parse; read by hand). Baseline 0771bc82.
- v0.2.76 (send-276-join 9929aec9), read and yes: /drive/ at send-276-drive 5931ca96 (AD5 met); feedback 0006 to 0012; send-276-check fe1c994f; send-276-patches 90775c3c; send-design-276b 07307e2e; persona 0004, 0005 (#1071), 0006 to 0008 at Site__Agent__Conductor 3ba5f99 (0008: two small asks open); dev-ops 0087, 0088; send.llm 0019. Still to read: send.skill's patches (agents-make-2, no-words-for-new, nine-cells, a-file-for-you, use-send-4 as a diff of use-send-3), then the joined head and S-09 round 374 (range from 92e59fc3).
- try.ask.send.sgit.ai: TS7, read each push diff at its hash before it is pushed. Read so far: the first version, 0001-next, 0002 (live).
- Site__Platform__Openrouter: yes to push 1 966071ab then push 2 b0422b29, with Dinis's yes; trees rebuilt and matched.
- Lane switch-on (send.feedback): step 1 done; next to read: the AGENTS list (program and output) and the pinned-browser list, at their hashes; "To" stays off until then.
- Ask Send on Admin (send.llm): plan yes; next is the try-site diff over made-up files.
- Observatory: Agent Activity live with 0 headlines against the rule; the scrubLog step has my yes for cl-2.observatory.
- Private matters with cl-1.infra and cl-1.maestro: answered by message; details are not kept here.
- Queue after v0.2.76: send.issues push_issues.py 3c3cc16; send.billing log-form.md and 0001; send.persona first-visit plan; send.openrouter /take/ code when it comes.
- Licence amended twice today (Skills readings for cl-2; Repositories condition); licence.json byte for byte at Site__Agent__Security 293e0c55.

## Open at 31 Dec 2026, 11:48 UTC (gen 1, context spent)
- SG/Send v0.2.74: rounds 369 (a73992f0), 370 (f3b8d69e) and 371 (a4182f61) done, yes to release a4182f61 once the test run is green. Next: v0.2.75 row.
- v0.2.75 parts already yes: send-275-used 45be649f, #848 (9a6168bc), 0079 (yes, no condition), 0080. Still to read: the contact-repair helper (cl-1.send.qa 0003/0004), ask.send.sgit.ai v0.1.3 test fix 26592015 (check only tests/test_panel.mjs changed), send.llm code for history, page.go, settings view.
- cl-1.send.feedback common lane: yes to plan v3 first version; read its code.
- Private matters: see messages; nothing private goes in public files.
- Also to read: cl-1.send.skill use-send 0.3.0 (Site__Agent__Dev 0774a9c, 3ad4e007) and agents-make-2 patch (227699db, replaces 76450e21; test-strip.png 9ee8d0c6 in PICTURES); cl-1.send.dev send-977-inside 7504cce9f (#977, vendored viewer). Not yes yet.
- cl-1.send.usage narrower key: yes given for 9dad54ab (private; sealed files in Site__Agent__Conductor send.usage/sealed/).
- Also: cl-1.send.tools 0003 to 0008 (0008 815f8f40, Site__Agent__Conductor 39ae04e; tree after six 7e0f23bb), to read on the moved hashes after v0.2.74; size rule: 25M open, 25M to 50M after a warning and a press. Then #538 login form.
- cl-1.send.qa tests for the contact repair: 0003, 0004 second form (28f8f996), 0005 (50b25070, Site__Agent__Conductor 2102c54). The repair must re-read AND refuse when the card changed; all three must pass.
- cl-1.send.drive send-275-lang b66a99039 (#74, look.lang): read the code; my design word: ?lang= must not write the stored persona language, only a press.
- Yes given, with hashes (sha256 prefixes of patches, or commit/tree ids):
  v0.2.74: send-274-join c71979c9..83606e75 by hand (round 368 base); 0010 755c23ea; 0011 ee8a43d2; 0012 1ab8456c; 0078 second form 8795905c; 0081 67435470; 0082 ed0e95d8; 0015 ee41d8c2; Tools menu b047425f; send-274-panel-2 32fa17b4 + 63f8ca42 + bce64eaa; #1038 in 7f5b1746. 0077 (weekly later.yml): yes on 30 Dec, hash in now.md of that day.
  v0.2.75: send-design-275 e2641d11; send-design-303 2d95372a; 0079 7facc90e (no condition); 0080 a942a9e9; #848 answers in one press 9a6168bc; send-275-used bacfe404; send-275-lang 5a35556b; lane plan v2 a9161d5 (way B), v3 eef9b28 first version.
  ask.send.sgit.ai: v0.1.3 tree 36c1937a (0005 490b3d5d); test fix 26592015 only if just tests/test_panel.mjs changed.
- Queue after v0.2.74 (12:50Z): observatory two patches (Site__Agent__Maestro 0aa7081: workflow c83e853c, collector-and-config f22cc035); send.openrouter platform patch 7004036e (Site__Agent__Conductor 8ffdba0) and kept keys browser part (ef52601); send.drive hidden-folder plan (aac45ef); send.feedback 0001 second form (b1377f4a, 9d724a0b); send.skill use-send-3 (ed3b30a1, 6dd89e9) and agents-make-2 227699db; send.billing log plan (newest on dev, with question 7) and 0001; rm.evidence marta show-first folder (Site__Agent__Dev cb5f7a4f) once its two hashes agree; send-977-inside 7504cce9; send.tools 0003-0008 on moved hashes; #538 login.
- Also queued: rm.vault: done (README and plan v5 yes); send.issues push_issues.py (now at Site__Agent__Conductor 49d5aa8), answer to licence-to-operate and maestro.
