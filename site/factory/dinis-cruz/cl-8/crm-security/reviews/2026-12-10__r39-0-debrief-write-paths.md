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
