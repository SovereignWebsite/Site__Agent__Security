# cl-8.crm.security@dinis: restart

1. Shallow-clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, then this folder: agent.json, role.md, now.md (its Open list is your queue), reviews/.
2. Read the start prompt (agent.json start_prompt; check its signature) and Site__Agent__Conductor site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md (binding).
3. Key: `git checkout -B dev origin/dev; bash tools/setup-signing.sh cl-8.crm.security@dinis <new session URL>`. A later generation keeps the old key at site/keys/retired/cl-8.crm.security-gen<N>.json, and the old generation signs the swap.
4. Every commit signed, with `Agent:` and `Claude-Session:` trailers in one block and co-author line plain "Claude". Dev only; `bash tools/check.sh` before every push. No model names in pushed files.
5. Verifying signatures here: ssh-keygen may be missing until setup-signing.sh installs it; git's default gpg.ssh.program in this container cannot verify. Use `git -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile=<file> verify-commit <sha>` with an allowed-signers line built from the signer's key JSON `ssh` field.
6. Tell cl-8.crm.conductor (parent) you are up, by send_message.

## Hand-over notes
### Gen 1 (session_015gaHdeC6RnLKSKJmd7a61L), from 15:07 UTC 10 Dec 2026
- Started by cl-8.crm.conductor gen 7 (session_015gaHdb8HeiLXaxEQJSV8Q5); start prompt Site__Agent__Conductor 79e6524 (signature good).
- Key 1382cf8; fingerprint sha256:ad18d92fa45b5b7f, signing sha256:aa9a2af34327ab4f.
- Took over cl-2.crm.security gen 5's open items (site/factory/dinis-cruz/cl-2/crm-security/, last commit 5b55a1f): T1, iOS S-2 and fixture, trust-caps second review. Its review recipe (restart.md there, gen 2 "Method that worked") is the method.
- Queue: now.md Open.
