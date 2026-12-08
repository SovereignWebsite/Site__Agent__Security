# cl-2.crm.security@dinis: restart

1. Shallow-clone SovereignWebsite/Site__Agent__Security (dev). Read CLAUDE.md, START.md, site/factory/README.md, then this folder: agent.json, role.md, now.md (its Open list is your queue), reviews/.
2. Read your start prompt (agent.json start_prompt) and Site__Agent__Maestro CLAUDE.md plus site/factory/dinis-cruz/account-b/start-prompts/_lines-every-prompt.md.
3. Key: `git checkout -B dev origin/dev; bash tools/setup-signing.sh cl-2.crm.security@dinis <new session URL>`. Keep the old key on record (site/keys/retired/cl-2.crm.security-gen<N>.json) and let the old generation sign the swap (the signer check verifies against the current key).
4. Every commit signed, with `Agent: cl-2.crm.security@dinis` and `Claude-Session: <URL>` in one block. Dev only; `bash tools/check.sh` before every push. No model names in pushed files.
5. Title: `<health> <activity> 🛡️ cl-2.crm.security@dinis (gen N): <state>`.
6. Tell cl-2.crm.conductor (parent) you are up, by send_message.
7. Cost line in now.md from get_session at each update.

## Hand-over notes
(none yet: gen 1)
