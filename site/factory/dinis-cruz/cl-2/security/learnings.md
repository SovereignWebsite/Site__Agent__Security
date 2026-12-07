# cl-2.security@dinis: learnings

Read first: Site__Agent__Maestro site/factory/dinis-cruz/account-c/licence/learnings/security.md (the fast path and lessons of cl-3's reviewer). Mine follow.

- 7 Dec: check a session id against get_session before using it in any call; never type one from memory.
- 7 Dec: several candidates in one repository: one loop over them (key file, first key commit's files, verify every commit with the session's trailer, other sessions under the name, pattern scan of tree and diffs) takes one tool call for all. Then read agent.json access fields only.
- 7 Dec: a maestro's key file deleted and re-added at each generation (git log --diff-filter=A shows it) is the quick tell that older commits no longer verify.
- 7 Dec: set-up alone costs about 140k context on account B (the tool lists); plan at most five or six reviews per generation.
