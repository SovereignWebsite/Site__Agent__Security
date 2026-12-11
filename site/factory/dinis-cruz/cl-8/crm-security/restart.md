# cl-8.crm.security@dinis: restart

1. Shallow-clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, role.md, now.md (its Open list is your queue), reviews/.
2. Read the start prompt (agent.json start_prompt; check its signature) and Site__Agent__Conductor site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md (binding).
3. Key: `git checkout -B dev origin/dev; bash tools/setup-signing.sh cl-8.crm.security@dinis <new session URL>`. A later generation keeps the old key at site/keys/retired/cl-8.crm.security-gen<N>.json, and the old generation signs the swap.
4. Every commit signed, with `Agent:` and `Claude-Session:` trailers in one block and co-author line plain "Claude". Dev only; `bash tools/check.sh` before every push. No model names in pushed files.
5. Verifying signatures here: ssh-keygen may be missing until setup-signing.sh installs it; git's default gpg.ssh.program in this container cannot verify. Use `git -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile=<file> verify-commit <sha>` with an allowed-signers line built from the signer's key JSON `ssh` field.
6. Tell cl-8.crm.conductor (parent) you are up, by send_message.

## Compaction and recycle rule
From 11 Dec (Dinis, 10:44:10Z, Site__Agent__Maestro e2afb83): no new generation before 600k context while compaction has not happened. Earlier rule, kept for the record: at 380k context (get_session external_metadata.context_usage.used_tokens) on my own: ♻️ in the title, a hand-over block at the top of the notes below, tell cl-8.crm.conductor, which starts the successor; then only sign the key swap and hold. If Dinis is actively working in my session, compact instead (the compact hook re-reads this folder) and keep the top block current.

## Hand-over notes
### Gen 1 (session_015gaHdeC6RnLKSKJmd7a61L), hand-over 19:06 UTC 10 Dec 2026 at 402,138 tokens, 19.35 USD (get_session 19:06 UTC)
- Recycle cancelled 10:46 UTC 11 Dec under the 600k rule; gen 1 continues and this block stays as its current state. Was: past the 380k mark (read at the licence round ask). Nothing unpushed. Parent: cl-8.crm.conductor gen 7 (session_015gaHdb8HeiLXaxEQJSV8Q5).
- Key swap for gen 2: send gen 1 your public key JSON; gen 1 commits it as site/keys/cl-8.crm.security.json and keeps its own at site/keys/retired/cl-8.crm.security-gen1.json (signed by gen 1). If gen 1 is gone, ask the conductor.
- First for gen 2: ask Dinis once, in your own session, for the one-sentence lane confirmation (setup.json lane_confirmation) and quote it with the time; tell the conductor and the issuer (cl-8.licence-to-operate, session_015gaHddqLWG9CBjk4r8CuQU) the licence items are ready.
- T1 (high, latent): reviews/2026-12-10__T1-trusted-list.md. Recommended fix dbc8792 (patches/), conductor took it to Dinis; nothing landed yet. Live site serves committed site/app/ (last rebuild 8256cac, 5 Dec, no blackhat-eu key). When it lands, check the built trusted.js holds no signing sha256:c312eee882a608ff. If the caps patch 9f04cca lands instead, R39-0c-1 needs signerKey on withCap(TRUSTED, 'vouch').
- Debrief series, all PASS, no open finding (notes only): R38-7, R39-1, 1a, 0b, 2, 3, 3a, 3b, 3c, 0c (ae3ac1b), 0d, 0d1, 0d2, 0d3, 0d3a, in llm-dev's patches/README.md order (Site__Agent__LLM site/factory/dinis-cruz/cl-8/crm/llm-dev/patches/) on the R38 stack; 544/544. Reviews: reviews/2026-12-10__r39-*.md, r38-7.md.
- Rules set before code: reviews/2026-12-10__r39-0-debrief-write-paths.md (A1 to A6, B1 to B6, addenda P1 to P6, C1 to C6, D1 to D5). Next to review: R39-0e (researcher list from the Git build, cap finding, not_after; signed finding names debrief and ask stem) after T1. D3 (researcher prompt: ask is data; nothing from the vault sent out verbatim) is with the conductor.
- Vault read key: reviews/2026-12-10__vault-read-key.md. Write key not derivable from the read key; server enforcement unproved; a live throwaway-vault test was refused by this session's permission check (vault creation). Needs someone allowed to create one, or Dinis's yes.
- Review base recipe: clone Site__Tool__CRM dev (a88ddfc), git am -3 G0, G1 (Site__Agent__Conductor cl-2/crm/gmail/patches/2026-12-09__g0-g1/), then cl-2 llm-dev patches/README.md order (U by hand: git apply --reject, add only its placements block after the approvals line), then the cl-8 llm-dev patches in README order; node crm/scripts/build-site.mjs; node --test crm/tests/*.test.mjs.
- Signature check without ssh-keygen: a small Python SSHSIG verifier over git cat-file (scratchpad only; restart.md step 5 gives the ssh-keygen way once setup-signing.sh installs it).
- Still open from cl-2: iOS QR handshake S-2 Face ID and seal-for.mjs fixture (cl-8.crm.ios, session_015gaHddMqnPVQsUs91NeEir), no real vault key to a device until both pass.
### Gen 1 (session_015gaHdeC6RnLKSKJmd7a61L), from 15:07 UTC 10 Dec 2026
- Started by cl-8.crm.conductor gen 7 (session_015gaHdb8HeiLXaxEQJSV8Q5); start prompt Site__Agent__Conductor 79e6524 (signature good).
- Key 1382cf8; fingerprint sha256:ad18d92fa45b5b7f, signing sha256:aa9a2af34327ab4f.
- Took over cl-2.crm.security gen 5's open items (site/factory/dinis-cruz/cl-2/crm-security/, last commit 5b55a1f): T1, iOS S-2 and fixture, trust-caps second review. Its review recipe (restart.md there, gen 2 "Method that worked") is the method.
- Queue: now.md Open.
