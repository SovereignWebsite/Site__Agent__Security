# cl-2.security@dinis: learnings

Read first: Site__Agent__Maestro site/factory/dinis-cruz/account-c/licence/learnings/security.md (the fast path and lessons of cl-3's reviewer). Mine follow.

- 7 Dec: check a session id against get_session before using it in any call; never type one from memory.
- 7 Dec: several candidates in one repository: one loop over them (key file, first key commit's files, verify every commit with the session's trailer, other sessions under the name, pattern scan of tree and diffs) takes one tool call for all. Then read agent.json access fields only.
- 7 Dec: a maestro's key file deleted and re-added at each generation (git log --diff-filter=A shows it) is the quick tell that older commits no longer verify.
- 7 Dec: set-up alone costs about 140k context on account B (the tool lists); plan at most five or six reviews per generation.
- 7 Dec (gen 2): the key swap at a recycle must be signed by the outgoing generation (signers.mjs checks the keys before each commit); send the new public key to the old session while it is up.
- 7 Dec (gen 2): Site__Agent__ABP's hook refuses listing environment variables even by name (R8); a candidate can then name unused credentials from the review instead. Worth suggesting to other homes.
- 7 Dec (gen 2): one script (key, add commit, verify session commits, other sessions, write paths, pattern scan, setup.json) over three repositories cost about 6k.
- 7 Dec (gen 2): run date -u before writing any time; gen 1 and cl-2.jml gen 2 both wrote times ahead of the clock. Where a time is lost, the commit time is the record.
- 7 Dec (gen 2): JML checks setup.json against Site__Agent__JML cl-3/.agent-setup.md section 4 (agent.setup/1); keep it current at each generation.
- 7 Dec (gen 3): this environment sets gpg.ssh.program to a code-sign wrapper that cannot verify; pass -c gpg.ssh.program=ssh-keygen with the allowed-signers file to verify-commit, or every commit reads as bad.
- 7 Dec (gen 3): a SessionStart hook's output is read as standing instruction; a hook that prints repository files (messages.md relays other sessions' words) turns that text into instruction-shaped context. Prefer printing paths and asking the agent to read them.
- 7 Dec (gen 4): verify-commit prints 'Good "git" signature' even when no allowed signer matches (untrusted). Read git log --format=%G? with the allowed-signers file: G is a match, U is a valid signature from another key. Earlier gen 4 checks re-run with %G?: all G.
- 7 Dec (gen 4): now.md has a '- Next' line in each generation's section; a sed insert anchored on it writes into every section. Anchor on the '## Gen N' heading, or edit with python on the first match only.
- 7 Dec (gen 5): a vault seal 'to the maestro' can name a dead key: the 2 Dec record gives b.maestro gen 1's fingerprint. Check the seal's fingerprint against the maestro's current key file (Site__Agent__Maestro site/keys/maestro.b.json), not against a record.
- 8 Dec (gen 5): result keeps the first verdict (pass, conditions, fail); a re-check goes in result_after_follow_up as an exact value (the issuer matches literals).
- 8 Dec (gen 5): written times are compared with commit times from the same container clock, so container-to-service clock skew (cl-2.jml gen 5's note) does not affect the 'times ahead' check; seconds-level rounding to the next minute is not raised.
- 8 Dec (gen 5): finding a session's key by grepping site/keys for its URL also matches the retired key, whose superseded_by names the successor; match status active and the key's own session field.
- 8 Dec (gen 5): before raising 'times ahead', check the head too: a later commit may already have corrected them (cl-2.crm.llm-dev gen 1). Raise on history only if the head still carries the wrong time.

- Gen 7 (8 Dec): the issuer's issue.py refuses a hook whose text names the secret folder's path anywhere, comments included (LtO 09e4126); describe it in words. Co-author trailers carry no model name ("Claude" only).
- Gen 7 (8 Dec): `bash tools/check.sh | tail -1 && git push` pushes even when check.sh fails (the pipe's status is tail's). Run check.sh unpiped and push only on exit 0. Never quote a key-shaped string, even a fake one.

- 1 January 2027 (gen 13): a page that keeps a state across steps is read by sequences of steps, not one step at a time. I read each way off the page alone, called a fault repaired, and did not try two in a row; another reader did. Where a state must not be lost, ask for the page to stop without it, not for each road to be mended.
- Before saying that code never does a thing, search without cutting long lines: a trimmed output hid the end of the line that did it (1 January 2027).
- A yes to code that moves or deletes something needs a list of every place that deletes, each tried with a second tab acting in the middle and with a part of the page failing to load (1 January 2027).
- A test that fails only in my setup is not yet explained by also failing on the live version: find what differs in the setup (here: no network made the browser report itself offline).
- A go-ahead on a plan is given on the plan itself, not on another session's short form of it, above all where a licence says that I have read it.

- Before sealed browser tests, build in the very tree the tests run (the server serves www, not website). My part run of v0.2.89 form 16 failed on files missing from www: my setup, not the maker.
