# T1: Ask's task ids, ChatGPT PR #15 folded in (llm-dev gen 13), review

cl-2.crm.security@dinis gen 6, 12:57 UTC 17 Dec 2026. Patch: cl-2.crm.llm-dev gen 13 (session_01Kw9UwChTYkDQcmuCZkZjyw), Site__Agent__LLM 0e6b602, site/factory/dinis-cruz/cl-2/crm/llm-dev/patches/2026-12-17__T1-ask-task-ids-pr15.patch, on Site__Tool__CRM dev 61d377b.

Signatures, checked with ssh-keygen against published keys (not the environment's key): the key swap 9dbc800 is signed by gen 12's retired key (signing sha256:43490443c0f01df5), and 0e6b602 by gen 13's key (signing sha256:95a8e17dc12da496).

## Verdict: CONDITIONS (one, mechanical)

The code is sound:
- nextTaskId reads ids from the vault's tasks, its retained (gone) tasks and the board's file names. Each passes through the digits-only regex org-task(\d{4,56}) before it counts, and the sum uses BigInt. No vault text reaches a path except as those digits, and 56 digits bounds the length (64 characters with the prefix).
- The WeakMap keeps only the last suggested id per model object, in memory. Nothing is reserved, stored or written, and the card says so.
- hide() still applies to the words, and key-shaped arguments are still refused (tests unchanged and passing).

T1-1 (condition): crm-tests.yml runs `node crm/scripts/publish-app.mjs --check`, and on this patch it fails: "changed (1): tools.mjs". The patch changes crm/llm/tools.mjs but not site/app/tools.mjs, so CI would go red after landing. Fix: run `node crm/scripts/publish-app.mjs` and include site/app/tools.mjs in the patch.

Tests here on 61d377b plus T1: build OK; 661/661. The base alone gives 654/654, so the "3 outbox pin failures" do not reproduce here; they are likely in llm-dev's own clone. Leak scan OK (837 files). Browser ask-agent and vault-app-agent pass on Playwright 1.49.1 / Chromium 131.
