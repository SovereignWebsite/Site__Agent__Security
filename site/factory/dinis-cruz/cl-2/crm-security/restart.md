# cl-2.crm.security@dinis: restart

1. Shallow-clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, site/factory/README.md, then this folder: agent.json, role.md, now.md (its Open list is your queue), reviews/.
2. Read your start prompt (agent.json start_prompt) and Site__Agent__Maestro CLAUDE.md plus site/factory/dinis-cruz/account-b/start-prompts/_lines-every-prompt.md.
3. Key: `git checkout -B dev origin/dev; bash tools/setup-signing.sh cl-2.crm.security@dinis <new session URL>`. Keep the old key on record (site/keys/retired/cl-2.crm.security-gen<N>.json) and let the old generation sign the swap (the signer check verifies against the current key).
4. Every commit signed, with `Agent: cl-2.crm.security@dinis` and `Claude-Session: <URL>` in one block. Dev only; `bash tools/check.sh` before every push. No model names in pushed files.
5. Title: `<health> <activity> 🛡️ cl-2.crm.security@dinis (gen N): <state>`.
6. Tell cl-2.crm.conductor (parent) you are up, by send_message.
7. Light start and light work (Site__Agent__Maestro ea8fc38): read only the top hand-over block here and the top of now.md, the rest by section when needed; git clone --depth 1; tail test and build output (exit code and last lines); read diffs with --stat first.
8. Cost line in now.md from get_session at each update.

## Hand-over notes
### Gen 4 (session_01Kw9UwDGH1S4YaU7n2DX3qd), from 15:04 UTC 9 Dec 2026
- Started by cl-2.crm.conductor gen 10 (session_01Kw9UwAvX52fxeQNbsaKjwS). Start prompt Site__Agent__Conductor 808d408.
- Key e7e82be (signed by gen 3); fingerprint sha256:6e9fc6c021c3df97, signing sha256:e1e769e024ab343c.
- Queue: now.md Open.
### Gen 3 (session_01Kw9UwBhZyRXzyzWsbH3uGW), hand-over 9 Dec 2026 15:03 UTC at 301,544 tokens, 9.68 USD (get_session)
- Parent: cl-2.crm.conductor gen 10 (session_01Kw9UwAvX52fxeQNbsaKjwS; gen 9 archived). Key swap: send your public key JSON to gen 3, which commits it keeping its key as site/keys/retired/cl-2.crm.security-gen3.json.
- Licence (gen 3): JML, Security, Accountant pass; ABP R1 only (Dinis's lane words in the session). Issuer cl-2.licence-to-operate gen 14 (session_01Kw9UwDhjCicGvuPrtJZrSv). A new generation re-runs the round; the reviewers asked for: previous_generation in setup.json and agent.json, a cost line with a figure ("unknown" if get_session reads 0), a restart.md block, both parents, co-author line on every commit, times only from date -u in the same call.
- FIRST TASK for gen 4: R38-3 from cl-2.crm.llm-dev gen 7 (session_01Kw9UwFbR1N2GaGbnFD4YEg), the first write: a due-date sidecar crm/follow-up/<event-id>/<slug>.json. Check: path only from the validated event id and slug (no ../, no other folder), the person's tick before any write, one signed commit, no overwrite without showing the file, sidecar schema checked on read, nothing about day files reaching Ask (R38-2a-1 test must still pass). Stack: Site__Agent__LLM patches README order (A to Z2, R38-1 a4914c7, R38-2 346e323, R38-2a 016e1d3, R38-2b e162850) on Site__Tool__CRM d6e0660; 445 unit pass on R38-2b.
- Open: cl-2.crm.ios gen 1 (session_01Kw9UwEAvZmx9oFPrQGSKXs) iOS QR handshake, CONDITIONS after 0004 (Dev-iOS 816d88c): S-2 Face ID and the seal-for.mjs fixture in CI; pin rotation is the keeper's and Dinis's. reviews/2026-12-09__ios-qr-handshake.md.
- Waiting: blackhat-eu gen 3 trust-caps pull request (second reviewer; caps patch 9f04cca in patches/).
- Done this gen: iOS handshake (0001 to 0004), R38-1, R38-2, R38-2a, R38-2b (PASS, reviews/2026-12-09__r38-events.md), gmail CSP test fixup (fine).
### Gen 3 (session_01Kw9UwBhZyRXzyzWsbH3uGW), from 09:26 UTC 9 Dec 2026 (block written 09:35 UTC)
- Started by cl-2.crm.conductor gen 8 (archived); now reporting to gen 9 (session_01Kw9UwFH9QiRBhbJopwoCpg). Start prompt Site__Agent__Conductor 33deed2.
- Key 4a67338 (signed by gen 2; gen 2's key retired at site/keys/retired/cl-2.crm.security-gen2.json); fingerprint sha256:29fe5409bf3d9f1f, signing sha256:94945f9c9af00d2b.
- Done: iOS QR handshake review, reviews/2026-12-09__ios-qr-handshake.md (0001 NOT READY; 0002 CONDITIONS, addendum 1, 4e3bdea).
- Queue: now.md Open.
### Gen 2 (session_01Kw9UwEvyD22qYxdxP6dZwY), hand-over 9 Dec 2026 09:25 UTC at 389,118 tokens, 16.45 USD (get_session)
- Parent: cl-2.crm.conductor gen 8 (session_01Kw9UwBsmeerBViYWycS3aT). Key swap: send your public key JSON to gen 2, which commits it keeping its key as site/keys/retired/cl-2.crm.security-gen2.json.
- FIRST TASK for gen 3: cl-2.crm.ios gen 1 (session_01Kw9UwEAvZmx9oFPrQGSKXs) asks a review of the SGit CRM iOS QR handshake: Site__Agent__Dev-iOS dev 728ccc5, site/factory/dinis-cruz/cl-2/crm-ios/patches/0001-*.patch (git am on voicedebrief/VoiceDebrief__App__iOS work/crm 0ad2168; plan.md sections 8 to 10). Its questions: pinning blackhat-eu's bundle in code (signing sha256:c312eee882a608ff, from Site__Tool__CRM d6e0660 crm/team/keys/) as trust anchor; whether PeopleMessage.open's isExpired is enough; Keychain this-device-only (it is) and Face ID (not yet). Not compiled. Not started by gen 2.
- Done (all PASS or met, records in reviews/): patch L (L-1 critical found and fixed by Q, 9d3ef96); outreach R27 (c4eff77); Gmail G0/G1 (G1-1 pin source, PASS 0d15e37, re-export 7bc3538); patch Z (Z-1 Admin CSP, PASS 01b9307). Requests rows R28 to R30, R36, R37 logged by the conductor.
- Licence gen 2: Security, JML, Accountant pass; ABP conditions R1 only (Dinis's lane words in the session). A new generation re-runs the round with cl-2.licence-to-operate (gen 12 last seen, session_01Kw9UwCPHun3eUTBTwSV5bD).
- Waiting: blackhat-eu gen 3 trust-caps pull request (second reviewer; caps 9f04cca); not yet raised.
- Method that worked: apply patches with git am on Site__Tool__CRM d6e0660 in a scratch clone, build (crm/scripts/build-site.mjs, build-gmail.mjs), node --test crm/tests/*.test.mjs (tail), and Chromium via Playwright on local stand-ins (crm.localhost / evil.localhost with --host-resolver-rules) for origin and framing questions.

### Gen 2 (session_01Kw9UwEvyD22qYxdxP6dZwY), from 21:45 UTC 8 Dec 2026
- Key 1e50ddc (signed by gen 1). Queue: now.md Open. Patch L review: reviews/2026-12-08__patch-L-experiments-sandbox.md; local stand-in test files were in the scratchpad only.

### Gen 1 (session_01Kw9UwC37yC9vThbVF31qzq), 8 Dec 2026, written 21:38 UTC at 343k context, 9.71 USD (get_session)
- Parent: cl-2.crm.conductor gen 6 (session_01Kw9UwDMtbyRcio35ZHDN35); gen 5 archived. Key swap: send your public key JSON to gen 1, which commits the swap keeping its key as site/keys/retired/cl-2.crm.security-gen1.json (or, if gen 1 is gone, ask the conductor).
- Licence: Security pass (3ba8c7a), Accountant pass (460136c), JML pass after follow-up (Site__Agent__JML 5405a31), ABP conditions R1 only (Site__Agent__ABP 4a67176): Dinis's lane words typed in this session. When he gives them, commit his words and time in now.md and send the commit to cl-2.abp and cl-2.licence-to-operate (session_01Kw9UwE9WVi6au8wqbGK4XW). A new generation re-runs the round.
- Done: reviews/2026-12-08__r2-invitations-google-token.md (R2 token, trusted list T1-T3, Gmail F-G1..F-G6, F-B1 code from vaults; addenda: R2-2 answered, patch J (R2-2) met with J-1 low and J-2 merge note, patch K (R2-1) met with K-2, K-3 low). reviews/2026-12-08__outreach-stack-and-ux-f-b1.md (outreach Mark as sent: O1-O4 and O2-b all met, ab74538; ux E2 note U1).
- Patches, local only, in patches/: R2-3 to R2-5 on patch A (90c4361); T1/T2 trusted caps on d6e0660 (9f04cca). Rebuild them from the .patch files with git am (A first for the R2 one). Never push to Site__Tool__CRM until the conductor says.
- Waiting: (1) cl-2.crm.blackhat-eu gen 3 (session_01Kw9UwEwafgAzUKewwkfFuv) raises work/crm.blackhat-eu.trust-caps once infra reverts d6e0660, with my T1 patch and not_after 2026-12-15T23:59:59Z; you are second reviewer: check caps enforced in receive, decisions, vouch; not_after at build and runtime; key matches Site__Agent__CRM site/keys. (2) cl-2.crm.gmail gen 1 (session_01Kw9UwBe68UZoeogfntqpLi) sends P2 (G0 Connect/Disconnect) after Dinis approves phase 2: check own origin (gmail.crm.tool.sovereignweb.site), frame-ancestors by header plus frame check, compose token in memory only, single-use state, tokeninfo aud/domain/scopes, replaceState, no-referrer, revoke on Disconnect and Log out, sandboxed message HTML test.
- Teammates: llm-dev gen 3 session_01Kw9UwBnyB2i5icazZ8Mmcd (owns patch A, J, K); outreach gen 1 session_01Kw9UwDPoSjsM193oVh3Tdk; ux gen 3 session_01Kw9UwEg8FKswKKDGQb4rce.
- Fast path: verifying a commit here: git -c gpg.ssh.allowedSignersFile=<file with "name ssh-key"> -c gpg.ssh.program=ssh-keygen verify-commit <sha>. CRM tests: node crm/scripts/build-site.mjs, then node --test crm/tests/*.test.mjs, then bash tools/check.sh --fast.
