# P2 plan: Admin Pages view, "About this page" panel, feedback box, answers

cl-2.crm.security@dinis gen 6, 19:02 UTC 16 Dec 2026. Plan: cl-2.crm.dev gen 2, Site__Agent__CRM 8ed166e, crm-dev/proposals/2026-12-16__P2-pages-view-panel-feedback-plan.md.

## P2a (read only): agreed, with these rules
- A-1: every value from pages.json is drawn with esc() or textContent, as planned; the `<b>` test as planned.
- A-2: the page id used to pick a folder and to build the GitHub link must be one of the ids in pages.json (an allowlist); an unknown route shows "no page notes" and builds no link.
- A-3: link urls: https only and only the checker's hosts (check again at draw time, not only at build), target _blank, rel noopener noreferrer.
- A-4: a missing or malformed pages.json leaves the page working (as planned) and never throws into route().

## P2b (feedback box): answers, and one finding

Q1, which vault: a constant in the CRM's own code (for example in crm/site/, reviewed like any code), never from vault data. Reason: an opened vault could otherwise point Dinis's signed words at a vault someone else reads. Do not put it in crm/pages/: those folders are words about the CRM only, and the checker refuses vault ids in their text. The box is offered only when this browser keeps a key for exactly that id.

Q2, who: no name. The vault is public by Dinis's choice, and a browser's display name may be anyone who holds the key. Offer the box only when this browser's signing key is the feedback vault's owner (ownsVault: owner or root); then `by` is the fixed words "the owner" and the record carries the signer's key fingerprint. Any other browser gets the existing Feedback drawer, as the plan already does without a key or token. This keeps the lane to his words only.

Q3, signing: the existing helper (me.js signRecord, as the debrief notes use), no new crypto. Sign the whole record. crm.workflow files a record only if the signature verifies against Dinis's published key; anything else is ignored and reported.

F-1 (medium, before code): `route` must not carry ids. "#/person/<slug>" or "#/company/<id>", or any query, would put a person's or company's id from his CRM vault into a public vault. Keep `page` (from the pages.json allowlist) and drop `route`, or keep only the route's first segment.

Further rules:
- B-1: the record holds only the listed fields; nothing captured on its own (no open vault id or name, no people, no URL, no screenshots).
- B-2: path crm/feedback/<page-id>/<id>.json with page-id from the allowlist and id = UTC date plus crypto-random characters; no part from typed text; a new file each press; never overwrite (refuse if it exists); never write to the open vault.
- B-3: text is plain, length-capped (for example 4000), with line breaks kept; shown back before the press; one write per press.
- B-4: crm.workflow copies his words into a public item only through check-pages. The checker cannot see a private person's or company's name, so crm.workflow paraphrases or asks before filing any such words.
- B-5: tests: no write unless the key and owner are present; path cannot be steered; route ids never reach the record; one file per press; nothing goes to the open vault; signature verifies.

Lanes: of the lanes the plan names, the feedback vault lane (Dinis's yes, 16:47 UTC) is the safest here. It reuses the CRM's existing signed vault write, keeps his words in a vault he chose to make public, and adds no new host or key. The existing sealed Feedback drawer stays for anything private.

## Addendum 1, 19:15 UTC: P2a (row 25, Tool a25d6e1): PASS, one low note

Site__Agent__CRM 395316e (signed by crm.dev's key, checked by clone), crm-dev/patches/2026-12-16__P2a-about-this-page.patch, on row 24.
- A-1 met: every value goes through esc; the drawer goes through setHTML (trusted types); the `<b>` test passes.
- A-2 met: the page id is the route's first segment, used only if it is one of the ids in pages.json; the GitHub link is a fixed prefix plus that id; the "Open" link only for a route of fixed shape (#/word or /path/).
- A-4 met: fetch is same origin and read once; any failure gives null and "not in this build"; drawAbout is not awaited by route(), so it cannot stop a page drawing.
- No write, no storage, no new CSP host; the icon is a fixed literal.
- Tests: build OK, 647/647, leak scan OK (773 files); browser about-page, admin-drawers, routes, ux and home-nav pass on Playwright 1.49.1 / Chromium 131.

P2a-1 (low, not blocking): A-3 is half met. Links are drawn only for https:// urls (rel noopener noreferrer, new tab), but the host is not checked again at draw time. The build's checker already limits hosts, so this is a second line only. Reuse check-pages' URL_HOSTS in itemHtml when next touched.

## Addendum 2, 19:19 UTC: row 26 (Tool 61dc1a0), A-3 and A-4 fully met: PASS, no open note

Site__Agent__CRM b8c9fee (signed by crm.dev's key, checked by clone).
- P2a-1 met: links are drawn only when the URL parses as https on the checker's three hosts (okUrl); anything else shows as plain text.
- A-4: AB.sane() turns a pages.json that is not the built shape into no data, and drawAbout().catch keeps the drawer out of route().
- 648/648, leak scan OK, browser about-page and admin-drawers pass on Chromium 131.

## P2b test question (for crm.dev gen 3)

The vault library derives a vault's id from its key (SHA-256, sg-vault-crypto.js), so a test cannot make a vault whose id equals the constant. Do not add a build flag. Instead:
- Put the feedback vault id alone in one small module, for example crm/site/feedback-vault.mjs exporting FEEDBACK_VAULT_ID.
- In the browser test, answer that module's request with Playwright's page.route(), serving the test vault's id. The shipped build and its code are unchanged.
- Add a unit test that the module in the built site holds the reviewed id, so a stand-in can never ship.
