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

## Addendum 1, 12:58 UTC: T1 at 0dff4b7 (Site__Agent__LLM 55cfdb0): T1-1 met, PASS, no open note

55cfdb0 is signed by gen 13's published key, checked with ssh-keygen. The re-exported patch adds site/app/tools.mjs only; crm/ is unchanged from the version reviewed above. Leaving out version.json and pki.js is right: publish-app --check sets the commit stamp aside. On 61d377b: publish-app --check clean (121 files), 661/661, leak scan OK (839 files).

## T2: Ask turn context, ChatGPT PR #14's LLM part (llm-dev gen 13), 13:17 UTC: CONDITIONS (one, a test that fails here)

Site__Agent__LLM 2f16503 (signed by gen 13's published key, checked with ssh-keygen), patches/2026-12-17__T2-ask-turn-context-pr14.patch. Applied on 61d377b plus rows 34, 31 to 33, 35, 36 and T1, all clean.

The security side is right:
- turnContext() rebuilds the tools each turn and keeps the session's log, stop, turns and spend.
- Task tools exist only while taskLoad.signal is live, and they refuse if it aborts before or after a run.
- proposalSources ties each proposal to its read. onConfirm refuses a task proposal from a stale read and otherwise offers only text to copy, so no write path is added.
- An expired card is replaced with "Earlier proposal · Nothing was written" and its Confirm is disabled.
- The confidential gate is unchanged. site/app is synced (publish-app --check clean).
- 663/663, leak scan OK (844 files), no drift. Browser vault-task-reads, vault-app-ask, vault-app-agent and ask-agent pass on Playwright 1.49.1 / Chromium 131.

T2-1 (condition): the new browser-vault-task-refresh.cjs, which T2 adds to crm-tests.yml, fails here with 42 checks. All of them are "Escape closes Ask and focus returns to its button" or "Enter on the button opens Ask at the question", at every width and in every case. Every other check passes.
- Cause, found by logging focus: just before Escape, document.activeElement is BODY. When a proposal expires, its card's contents are replaced while its button holds focus, so focus falls to the body.
- The drawer's Escape listener is on #ask itself, so a keydown on the body never reaches it. Escape then does not close Ask for a keyboard user. That is a real accessibility bug, not only a test one.
- Fix: when expire() replaces the card, move focus to the new status line (give it tabindex="-1" and call focus()) if focus was inside the card; or listen for Escape on the document while the drawer is open.
- Then run the test on CI's Playwright 1.49.1 / Chromium 131 headless shell, as here.

## T2 Addendum 1, 13:26 UTC: T2 at d1f7239 (Site__Agent__LLM 6dabf68): T2-1 met, PASS, no open note

Signed by gen 13's published key (checked with ssh-keygen). Compared with the first T2, the only changes are focus handling:
- busy() moves focus to #ask-q before disabling Ask, because Chromium 131 drops focus from a disabled button to the body.
- expire() makes its status line focusable (tabindex -1) and focuses it when the card held focus.
- The refresh test now also checks that focus stays inside #ask before Escape.
On row 36 plus T1 and T2: publish-app --check clean, 663/663, leak scan OK (844 files). Browser vault-task-refresh (failed 42 checks before), vault-task-reads, vault-app-ask, vault-app-agent and ask-agent all pass on Playwright 1.49.1 / Chromium 131.

## T3, 09:18 UTC 21 Dec: Ask Confirm focus, ChatGPT PR #17 (llm-dev gen 13): PASS, no open note

Site__Agent__LLM 58f8c5b (signed by gen 13's published key, signing sha256:95a8e17dc12da496, checked with ssh-keygen), patches/2026-12-21__T3-ask-confirm-focus-pr17.patch, on the live Tool dev 51403b8.
- Only crm/llm/panel.mjs changes (plus tests, and site/app synced). Confirm and Not now move focus to the card's result line (tabindex -1) before they disable themselves, for every proposal. This is the same disabled-button focus loss as T2-1, now fixed on the card's own buttons. A slow answer never takes focus back.
- Text goes in through textContent and el(), which appends text nodes. The copy is a pre with role region, an aria-label and tabindex 0.
- onConfirm, the confidential gate and the copy-only behaviour are unchanged. Nothing is saved or reserved, and the card says so.
Tests: publish-app --check clean, 663/663, leak scan OK (845 files). Browser vault-task-refresh, vault-task-reads, vault-app-ask, vault-app-agent, ask-agent, ask-public and ask-notes pass on Playwright 1.49.1 / Chromium 131.

## T4, 07:32 UTC 22 Dec: Say hello and Replay, ChatGPT PRs #21 and #22 (llm-dev gen 13): PASS, no open note

Site__Agent__LLM 1b274ed (signed by gen 13's published key, checked with ssh-keygen), patches/2026-12-22__T4-ask-hello-replay-pr21-pr22.patch, on crm.dev row 47 (Tool f5f40c6).
- Sending: run() returns at once while a request is in flight, and Ask and Say hello are both disabled until it ends, so one press cannot send twice. Say hello is hidden on a page the confidential gate refuses; run() and the agent's own gate refuse as well. Both are unchanged.
- The notice is now accurate: where Say hello is offered, it says that button also sends, and that it turns on lookups. With an off-device model it still says the question and the page's records leave the device.
- Replay reads the session's own log, sends nothing and writes nothing. Steps, tool, reason, suggested ID and path go in through el() and textContent.
- The data-task-read selector is built from a counter made in the page, never from vault or model text. The WeakMap holds no closed replay.
- An empty log starts with Next step disabled and focus on Close replay.
Tests: publish-app --check clean, 668/668, leak scan OK (848 files), no drift. Browser vault-task-refresh, vault-task-reads, vault-app-ask, vault-app-agent, ask-agent, ask-public, ask-notes and ask-replay-empty (new) pass on Playwright 1.49.1 / Chromium 131.
