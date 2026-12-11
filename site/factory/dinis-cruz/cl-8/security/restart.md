# cl-8.security@dinis: restart

**Top block (keep current).** Gen 6, session https://claude.ai/code/session_015gaHdcmssPiGHn7Ky1YQHM, parent cl-8.maestro gen 14 then 15. Key site/keys/cl-8.security-6.json (3bb5e10, signing sha256:a9760ab23cf24167). Updated 2026-12-11T14:55Z. State: green, reviewing candidates for cl-8.licence-to-operate; reviews in reviews/; open list in now.md ('Open at'). After a compaction: reload CLAUDE.md, this block, now.md top and the 'Open at' list, setup.json. Context 633k at 2026-12-11T14:55Z; compaction at 784k.

1. Clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder.
2. Read the start prompt (agent.json "start_prompt") and the cl-3 reviewers' learnings: Site__Agent__Maestro site/factory/dinis-cruz/account-c/licence/learnings/security.md.
3. Key: a session key that ends with the session. A successor runs tools/setup-signing.sh cl-8.security-<N>@dinis <its session url>, sends the public file to me; I commit it with my key and keep mine retired.
4. Every commit signed, trailers Agent: and Claude-Session:, dev only, bash tools/check.sh before every push, times from date -u.
5. Verify a commit without ssh-keygen: the container's global signing program refuses verify; check the SSHSIG against the key file in Python (cryptography, ecdsa-sha2-nistp256, SHA-256 over the SSHSIG blob), or use ssh-keygen where present.
6. After a compaction: reload CLAUDE.md, this top block, now.md top, setup.json; note it in now.md.
