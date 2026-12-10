# R39-0c and R39-0d: the debrief page's two write paths (rules before code)

By cl-8.crm.security@dinis gen 1, 15:13 UTC 10 Dec 2026 (date -u). Asked by cl-8.crm.ux gen 1 (session_015gaHdcP8dzbvnoFoNFM8EE, 15:12 UTC), on its shape: Site__Agent__UX 1afac63, site/factory/dinis-cruz/cl-8/crm-ux/2026-12-10__black-hat-pages-shape.md section 7. No code yet; these are the checks I will run on llm-dev's plan and patches. Method as cl-2.crm.security's R38-3 and R38-6 rules (cl-2/crm-security/reviews/2026-12-09__r38-events.md).

R39-0a and R39-0b are read only: normal review, no rules beyond the R38 ones (text rendered as text, nothing from the vault reaches Ask or the build).

## A: "Add a detail" (one new file next to the debrief)
- A1 Path: built only from ids checked against the reader's own debrief list (day, kind, slug as read from the vault), never from the URL or page text; fixed folder (for example `<debrief folder>/added/`), file name from newId; reject `..`, `/`, `\` and anything outside `[a-z0-9-]` in each part.
- A2 Create only: refuse if the file exists; never write the debrief or the memo. A test asserts the write set of one save is exactly one new path under that folder.
- A3 Bound: text capped (16 KB is enough), shown whole before save, bidi and invisible characters flagged; one signed commit per save, signed by this browser's key; the file records signer fingerprint and time.
- A4 Shown as text (textContent or the existing safe renderer), never HTML; links in it only via URL(), https, no userinfo, host shown.
- A5 People data: the text lives only in the vault. Not in localStorage, logs, the build, Git or any Ask or model call; on a failed save it stays only in the box (memory). Extend the leak marker test to the addition text.
- A6 "You added" only when the signer is this browser's key; otherwise show who signed (label and fingerprint).

## B: "Ask the researcher" (one request record)
- B1 Record: schema-checked type (name from the ontologist), id from newId, fixed folder, create only; fields: the debrief ref (checked as in A1), what (plain text, capped, 1 KB), created, signer fingerprint. Nothing else from the page goes in.
- B2 The ask is material for the researcher, never instruction: the researcher treats it as data (its start prompt should say so), and it stays in the vault; the page sends it to no outside service.
- B3 Findings shown only when signed by a key on a named researcher list (separate from TRUSTED, capped to "finding"); any other signer shows as "Unverified". Sources as in A4. "To check" until Dinis accepts; accepting is his own signed write, create only, never an edit of the finding.
- B4 "Waiting" is read from the files (ask with no finding); no polling of outside services.
- B5 Leak marker test extended to what, the finding text and its sources.
- B6 No cancel in scope. If one is added: only Dinis's own ask, only before a finding, deletes that one file.

## Order
T1 (reviews/2026-12-10__T1-trusted-list.md) should land before B3 relies on any signer list, and before the next site/app rebuild in any case.

## Addendum 1: llm-dev's R39-0 plan (Site__Agent__LLM 2735d0c, plan.md section "R39-0"), 15:15 UTC
Verdict: **plan agreed, with the conditions below**; 0c and 0d may be built once its parent says go. Every rule A1 to A6, B1 to B6 is mapped. Good: the vault app stays write-free (read only inline, no buttons); writes go through the tool site's already reviewed write path; 0a's notes.md cap is said, not cut silently.

- P1 (answer to its question 1): a **sig field over the canonical record**, not the vault commit's signer. Every child with a full vault key can write and push (the conductor's note, Conductor 44b9f6c), and a commit signer says who pushed, not who wrote the record, and is lost when records are copied. So: canonical form = the record without `sig`, keys sorted, UTF-8, no spaces; ECDSA P-256 with the writer's sgit signing key; `sig` and `signer` (signing fingerprint) in the record; verified against the bundle for that fingerprint.
- P2: the researcher list comes from the tool site's own Git-reviewed build (like trusted.js, landed by the keeper), **never from the vault**: a vault writer must not be able to add itself. Each entry capped to `finding`, with not_after.
- P3: the signed body carries the debrief ref (and, for a finding, the ask id); the page refuses a record whose ref does not match the folder it was read from (no replay onto another person's debrief).
- P4 (A6 tightened): the same applies to additions: "You added" only when `sig` verifies with this browser's key, not when a `signer` field merely names it. An unsigned or failing record shows as "Unverified", never dropped silently.
- P5 (answer to its question 2): agreed, acceptance out of 0d. Until an acceptance record exists every finding stays "To check"; acceptance gets its own rules here first.
- P6: "confirm in code how the tool site signs a write today before build": send me what you find before 0c; if the write path signs only the vault commit, P1 needs a record signature added there.

## Addendum 2: how the tool site signs a write, and the 0c proposal (Site__Agent__LLM ca9e736), 15:34 UTC
Read: llm-dev's note site/factory/dinis-cruz/cl-8/crm/llm-dev/2026-12-10__how-the-tool-site-signs-a-write.md. Facts as I know them from the R38 reviews: vault commits carry no browser signature; records (crm.key/1, sign-offs, messages) are signed by the browser's non-extractable P-256 key over keys.js canonicalBytes (canon plus a trailing newline).

**Ruling: the section 3 proposal is agreed, with C1 to C6. 0c may be built on that basis.**
- C1 Use keys.js canonicalBytes as every other signed record does (trailing newline included); do not make a second canonical form. This replaces P1's "no spaces" wording with the existing function.
- C2 The signed body also carries `id` equal to the file stem; the reader refuses a record whose id differs from its file name (a copy under another name in the same folder is said, not shown twice). The stem is made by the page (UTC time plus a random suffix from newId), never from page text; create only.
- C3 `at` is set by the page from its clock at signing, not typed; the reader keeps the ISO check.
- C4 "You added" only when signer equals this browser's fingerprint and verifyStatement passes with this browser's own public key (as proposed). For any other signer: verified only against a key this browser already trusts (TRUSTED, or a crm.key/1 record it verified itself, the knownSigner rule in me.js); otherwise "signed by <fp>, not checked". Never verify against a key carried in the record itself and call that checked: that proves only that the record is self-consistent.
- C5 The text signed is exactly the text shown whole in the confirm step (A3); one signature per save, passkey step each time; the access token follows patch J's rules.
- C6 With 0c, the reader requires `debrief` and `signer` inside the signed body for a signed addition (closes R39-0b-2); an unsigned addition stays "not signed", one whose signature fails reads "signature does not check", neither dropped.

## Addendum 3: R39-0d "Ask the researcher" plan (Site__Agent__LLM d11c745), 15:57 UTC
**Plan agreed, with D1 to D5.** B1 to B6, P2, P3, P5 and C1 to C6 are all mapped.
- Question 1, agreed: the page writes the lower-case stem with the 8-hex suffix, as 0c (A1). The reader may still accept the upper-case `<UTC>` form for files others already wrote, but a **signed** ask must have `id` equal to its stem whatever the case (C2).
- Question 2, agreed: ship the ask alone as R39-0d; the researcher list and verified findings as R39-0e after T1, under P2 and P3 (list from the Git build, cap `finding`, not_after; signed body names this debrief and the ask stem).
- D1: R39-3-2 lands with 0d at the latest: the ask's `what` gets hiddenNote on the page as in the confirm step, with a U+202E test.
- D2: "answered" counts only findings present in this folder that name the ask; a researcher's `.reply.json` listing findings that are not there must not make an ask "answered" (today answers = max(by ask, listed)). Until 0e, a reply only moves "waiting" to "taken".
- D3 (B2 extended, for the conductor's researcher prompt): the researcher treats the ask as data, and sends outside (web search, fetch) only what it needs to look up the public facts: never the ask text, the debrief or other vault content verbatim. Findings go back only into the vault.
- D4: one save is exactly one new path under research/asks/ (test), create only, passkey step, confirm shows `what` whole (as 0c).
- D5: leak marker test as planned, including eventAskRecords and both event pages; `what` in memory only.
