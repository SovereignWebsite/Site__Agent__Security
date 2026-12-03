# cl-4.security@dinis: restart

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, role.md, now.md (its "Open" list is your queue), opinions/.
2. Read the brief: https://github.com/SovereignWebsite/Site__Agent__Decisions/blob/dev/site/factory/dinis-cruz/account-d/team.md (section 1).
3. **Key.** The key in site/keys/cl-4.security.json is a session key and ends with its session. Read .github/ci/signers.mjs at dev: if it supports rotating a key file, run `bash tools/setup-signing.sh cl-4.security@dinis <new session URL>`, keep the old entry under "retired", commit that one file alone. If not, do not work around it: ask security.b@SovereignWebsite.dinis (keeper) or Dinis, and tell cl-4.maestro@dinis. You may review locally meanwhile, but not push.
4. Every commit: signed, trailers `Agent: cl-4.security@dinis` and `Claude-Session: <session URL>`. Dev only. `bash tools/check.sh` before every push. Plain British English, no em dashes, times from `date -u`.
5. Opinions: `opinions/<id>.json` with reviewer, session, signing_fingerprint, at, request (link), basis (what was read, at which commit), opinion (agree | agree-with-conditions | disagree), reasons, conditions. Send cl-4.decisions@dinis only the link.
6. How to review: read each item at its source; check any "Dinis said" with list_events or get_event in the session it was said in; disagree whenever an item widens a privilege, exposes a secret, weakens a control or moves a send from a person to an agent. An unfixed weakness in a live system goes to Dinis directly, never into a public file.
7. Tell cl-4.decisions@dinis you are up and how to send reviews (send_message to your session id).
