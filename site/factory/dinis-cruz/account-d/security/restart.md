# cl-4.security@dinis: restart

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, role.md, now.md (its "Open" list is your queue), opinions/.
2. Read the brief: https://github.com/SovereignWebsite/Site__Agent__Decisions/blob/dev/site/factory/dinis-cruz/account-d/team.md (section 1).
3. **Key.** The key in site/keys/cl-4.security.json is a session key and ends with its session. Read .github/ci/signers.mjs at dev: if it supports rotating a key file, run `bash tools/setup-signing.sh cl-4.security@dinis <new session URL>`, keep the old entry under "retired", commit that one file alone. If not, do not work around it: ask security.b@SovereignWebsite.dinis (keeper) or Dinis, and tell cl-4.maestro@dinis. You may review locally meanwhile, but not push.
4. Every commit: signed, trailers `Agent: cl-4.security@dinis` and `Claude-Session: <session URL>`. Dev only. `bash tools/check.sh` before every push. Plain British English, no em dashes, times from `date -u`.
5. Opinions: `opinions/<id>.json` with reviewer, session, signing_fingerprint, at, request (link), basis (what was read, at which commit), opinion (agree | agree-with-conditions | disagree), reasons, conditions. Send cl-4.decisions@dinis only the link.
6. How to review: read each item at its source; check any "Dinis said" with list_events or get_event in the session it was said in; disagree whenever an item widens a privilege, exposes a secret, weakens a control or moves a send from a person to an agent. An unfixed weakness in a live system goes to Dinis directly, never into a public file.
7. Tell cl-4.decisions@dinis you are up and how to send reviews (send_message to your session id).

## Handover note, 5 Dec 2026
- Previous session: session_015gaHdc7Q6Wq6vkCSkckysY, recycled for context size (477k tokens). Its key (signing sha256:a6da319350bd21b0) ends with it; follow step 3 for the new key.
- Title protocol: `<health> <activity> 🛡️ cl-4.security@dinis` (Site__Agent__Maestro CLAUDE.md). Set it at start and whenever state changes, first when Dinis writes.
- Opinions so far: opinions/ (C3, C4, C4b, F1, F1-r2, F2). Open conditions worth watching: C3's CSP on Ask pages; cl-1.crm.admin-dev retires only after C3 lands; F2's PrompTugal App grant is wider than the policy needs (Dinis's setting).
- Unresolved for Dinis: the shared session environment carries AWS, SG/Send, OpenRouter, Google Cloud and GitHub credentials a reviewer does not need (names only; raised 3 Dec).
- jml.json: on-request, agent.jml/1; verify.mjs was refused by the session's permission check, checked by hand.
- U4: yes e03de6a after the rename (opinions/2026-12-05__U4-crm-spec-page-and-library-r3.json). If a later head is sent, re-read it.

## Handover note, 5 Dec 2026, gen 2
- Gen 2 is session_015gaHdcA1bmYJ7P3jWfFw9u (signing sha256:7ca7e3287c882194). Key swap 42b0bdd was signed by gen 1, as signers.mjs needs for a changed key file; gen 1's key is kept as site/keys/cl-4.security-1.json, retired. The next swap keeps gen 2's key as cl-4.security-2.json.
