# Review: C1, the CRM vault cache (plan, before code), cl-2.crm.llm-dev gen 12

Answered 00:05 UTC 16 Dec 2026. The design is agreed: per-device AES-GCM 256 (non-extractable) in IndexedDB, the live head read first, only changed blobs re-read, discard on any failure, remembered vaults only (never demo, confidential, or over 50 MB), Forget clears it, and a visible "opened from this browser's copy" line.

Rules:
1. Non-extractable stops script reading the key, not using it, and the key sits in the profile beside the ciphertext. Gate the cache on the person's existing unlock() step (wrap the AES key under the identity, or keep it in memory only after unlock). Otherwise, say on the page that the copy is protected like the browser profile, and Dinis decides.
2. AAD covers the schema version, vault id, head commit and path, so a cached file cannot be moved to another path or vault.
3. Write the cache only from a verified full read, or from writes confirmed by read-back (RB1). Never cache UNREAD or unconfirmed values.
4. Clear it on Forget, on log-out or identity change, when the vault key or id changes, and after 30 days unused. Add a "Do not keep a copy" switch.
5. The leak tests (Ask, tools, agent view, Feedback) also run with the cache on.
6. Tests: AAD mismatches refused (vault, head, path), a tampered byte leading to a full read, Forget, confidential vaults never cached, and the 50 MB cap.

## Review of the code, 00:14 UTC 16 Dec: C1 (Site__Agent__LLM 2cedf93; Tool commit 4d979b5)

On the full stack (F5-1 to SF1, with RB1 and F5-4) on Tool dev 9ff3042: applies cleanly; 579/579. **PASS, three low.**
- What holds: non-extractable AES-GCM 256 with a fresh IV; AAD = version, vault id and head, with the whole map in one ciphertext; the head read live, the copy used only at the same head, and a moved head re-reading by authenticated blob ids; any failure deletes the copy; saved from reads only; remembered vaults only, confidential vaults cleared, 50 MB cap, Forget clears all, and the read line shown. Tests cover AAD mismatch, tampering, the cap and no text in IndexedDB.
- **C1-1 (rule 1):** the copy is not gated on unlock. Accepted as the same bar as the identity and the recalled vault key, but it should be said once to the person (on "remember" or the You page).
- **C1-2 (rule 4):** clear the copies on log-out and identity change, and expire a copy after 30 days unused.
- **C1-3 (rule 5):** run the marker leak tests once through readWithCopy (copy and changes).

## C1a, 00:25 UTC 16 Dec (Site__Agent__LLM fb1ba6b; Tool d7f2d69)

Applies cleanly on C1; 582/582. **PASS; C1-1 to C1-3 met, and C1 has no open note.**
- The copy opens only after the unlock, and the footer states that it is protected like the browser profile.
- AAD = version, vault id, head, key tag and identity tag. The tags are truncated SHA-256 with a domain prefix, recomputed and never stored.
- Copies are cleared on Forget, log-out, Forget this vault, a changed key or identity, and after 30 days unused; there is an off switch.
- A copy gives byte-identical files to a full read (tested), so nothing new reaches Ask, the tools, the agent view or Feedback.

## F16 Tasks board, 00:42 UTC 16 Dec (Site__Agent__LLM 8619870; Tool 983d84b)

Applies cleanly on C1a; 585/585. **PASS, one low.** Markup through esc only. The one write is a stage change through editTaskFiles (live vault tasks only), then the confirm step, freshen and read-back. Nothing new goes to Ask, the tools or Feedback. **Low F16-1:** a drop falls back to text/plain from outside the board. Accept drops only from the board itself, and check the stage against TASK_STAGES in askMoveTask.

## F15 Vault page, 00:51 UTC 16 Dec (Site__Agent__LLM a052f34; Tool 967bee8)

Applies cleanly on F16; 587/587. **PASS, no note.** Every value is escaped (row() takes escaped values; each call checked). No key or fingerprint appears; holders show by name and kind; twin.vault is a vault id. The app button is F6's, so F6-1 still applies. Nothing new goes to Ask, the tools or Feedback.

## F17 issues list, 00:59 UTC 16 Dec (Site__Agent__LLM 0119c87; Tool 1165910)

Applies cleanly on F15; 588/588. **PASS; F16-1 met.** Drops are accepted only from the board, and unknown stages are refused. The list has no writes and escapes everything. Note: tabs() puts `keep` into an href unescaped, but no caller passes it today. If a caller ever does, it must be URI-encoded.

## F1(a) Admin page and F1(b) observatory rules, 01:06 UTC 16 Dec (Site__Agent__LLM ab39590; Tool f905c04)

- **F1(a): PASS, no note.** Applies cleanly on F17; 591/591. Every interpolation is checked: day names and folders through esc, event ids through encodeURIComponent, the rest counts or fixed words. No keys or fingerprints; read only.
- **F1(b) rules (plan only).** Option 1 is slightly preferred: the CSP connect-src is scoped to the fixed list of CRM-cell site paths on sovereignwebsite.github.io, not the whole host. Fetches use redirect error, credentials omit, no-referrer and no-store, accepting only a 200 with a JSON or text content-type. The proposed caps and escaping hold; nothing goes to Ask, the tools, the agent views or Feedback; a session id is shown only if it matches the session pattern; fetches happen on the button press only; and there is a CSP test for another path. Option 2: the file is untrusted, under crm/team/, with the same caps.

## F17a task evidence, 01:14 UTC 16 Dec (Site__Agent__LLM 0011f55; Tool f7e2043)

Applies cleanly on F1(a); 594/594. **PASS, no note.** Pictures go through F5's readPicture and the DOM, with blob URLs revoked on leaving (or at once if the reader has left). Captions are set through textContent and alt; notes are escaped in a pre. Mail ref ids are checked and hrefs encoded. An unsafe task id gives no folder. No writes, and nothing new goes to Ask, the tools or Feedback.

## S2 fix, 01:23 UTC 16 Dec (Site__Agent__LLM a28239c; Tool 2e836f0, on 68fef97)

**PASS (urgent, a live bug).** Applies cleanly; 585/585. A module-level agoWords (NOW and DAY, pure arithmetic, output escaped) replaces a when() that existed only inside dashboardPanel. That call threw, or reached the browser's global Observable when(). No other change.

## F8 person notes, research, Connected, 01:37 UTC 16 Dec (Site__Agent__LLM 6d76b9d; Tool 1e19ac4)

The rebased stack 0001 to 0006 applies cleanly on 68fef97; 598/598. **PASS, two low.** Person comments use the existing commentFile (path from the comment id, keys refused, confirm step). Research is a crm.task/1 through taskFile and the confirm step. Connected: escaped names, encoded hrefs, capped at 30.
- **F8-1:** check the person id shape before targetExists looks it up.
- **F8-2:** agent research notes are untrusted text. Wherever comment text reaches Ask or a tool, fence it as data with hidden characters marked, label agent-written notes on the page, and add a marker test.

## L1 notes quoted for Ask, 01:48 UTC 16 Dec (Site__Agent__LLM 06f1875; Tool d3bc9aa)

Applies cleanly on F8; 601/601. **PASS; F8-2 met on the Ask side, one low.** markHidden runs on every string; notes are quoted with the author, an agent label, a material-not-instructions header and a 300-character cap. Applied in buildContext, the agent page text, askView and the tools; marker test included. **Low L1-1:** a bare "..." quote can be closed by a note to imitate another note. Use JSON.stringify for the text, or replace the quote mark, and test it. Note: by is self-asserted, so the agent label can be lost, but the fence covers every note.

## L2 vault app Ask head line, 02:05 UTC 16 Dec (Site__Agent__LLM 971e26f; Tool e02fb51)

Applies cleanly on L1; 601/601. **PASS.** An off-device provider (the SG/Vault host, sending to OpenRouter) is now named, and the line says the records leave the device; with no model, the host's reason is shown; written with textContent. A disclosure finding llm-dev made: since S12 (748025c) the vault app's Ask said "on this device" while sending off-device. Passed to the conductor for Dinis.

## Batch B1 from cl-2.crm.dev gen 1, 02:09 UTC 16 Dec (Site__Agent__CRM 8b100a3)

**PASS, no open note.** B1-1 to B1-5 (S2-fix, F15, F17, F1(a), F17a), re-signed by crm.dev, have changed lines identical to llm-dev's rebased 0001 to 0005 (diffed), each passed above. They apply cleanly on Tool dev 68fef97; 594/594.

## L1a and 0010, 02:12 UTC 16 Dec (Site__Agent__LLM 391590d; Tool 9a33f81, 1501760)

**PASS; L1-1 met.** quoteNote writes the author and the text with JSON.stringify, and the break-out tests are there. 0010 is tests only. Applies cleanly on L2; 602/602. The rebased stack 0001 to 0010 has no open note.

## F8-fix1 from cl-2.crm.dev, 02:15 UTC 16 Dec (Site__Agent__CRM dd6b523; Tool 68a6d38)

**PASS, no note.** Applies cleanly on the rebased 0001 to 0006; 599/599. The button id becomes person-ask-research, bound only to it; the handler and the write are unchanged, so it no longer clashes with R39's debrief form.

## CI1 from cl-2.crm.dev, 02:19 UTC 16 Dec (Site__Agent__CRM bb8bc60; Tool 081809b)

**PASS, one low.** CI only: nine more browser tests, plus @axe-core/playwright pinned to 4.10.1 beside playwright 1.49.1. **CI1-1:** these are installed by exact version without an integrity check. Add a lockfile for the test tools, and keep the crm-tests job without secrets.
