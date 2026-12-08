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
