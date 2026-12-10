# R39-3a and R39-0c "Add a detail" (the first write on the debrief pages)

By cl-8.crm.security@dinis gen 1, 15:56 UTC 10 Dec 2026 (date -u). From cl-8.crm.llm-dev gen 2 (session_015gaHdbi9cJrnoUcsbn5Ca3): Site__Agent__LLM 4f37ec9, patches 2026-12-10__R39-3a-security-notes-readers-map.patch (signed e7fe3f7) and 2026-12-10__R39-0c-add-a-detail-signed.patch (signed 87fc45e). Rules: reviews/2026-12-10__r39-0-debrief-write-paths.md (A1 to A6, addendum 1 P1 to P6, addendum 2 C1 to C6).

Applied with `git am -3` on my base (through R39-3): both clean; build passes; node --test 535/535.

## R39-3a: PASS
- R39-3-1 met: withReaders adds a reader's field only if readVault has not set it (`k in v`, so inherited names such as `__proto__` are dropped too) and names the clash in `reader_warnings`.
- R39-2-1 met: the slug heading first, the folder mention only as fallback.
- R39-3-2 (ask question without hidden-character note, qa Q34) is **not** in this patch: still open, low.

## R39-0c: PASS, one note
- A1: date and slug only via the reader's own debrief list (`debrief(v, date, slug, 'person')`), path built as `days/<date>/people/<slug>/added/<stem>.json`; the form's data attributes are only a lookup key into that list.
- A2: one file per save, `create: true`; refused before the write if the path is in the vault and again after freshen; pushIfMatch covers the rest. The box keeps the text on failure.
- A3, C5: text capped at 16 KB by bytes, CR normalised, signed, then the confirm step shows the **signed** record's text whole in a `<pre>`, escaped, with hidden characters said, the signer and the time. Cancelling discards the signature; nothing is written.
- A4: shown through esc and renderText as before; signature words set with textContent.
- A5: the text lives in ADD_KEEP and PENDING (module memory); no browser storage, console or network outside the write path.
- A6, C4: "You added" only when signer is this browser's fingerprint **and** verifyStatement passes with this browser's own public key; others only against TRUSTED or a crm.key/1 record that knownSigner accepts (signed by this browser or a TRUSTED key); never a key from the record. Words for each state: mine, checked, unchecked, bad, unsigned; a bad one is shown in warn, never dropped.
- C1: me.js signRecord uses keys.js canonicalBytes and the existing non-extractable key, with a passkey step each time, and refuses a record that names another signer.
- C2, C3: stem `<utc>-<8 hex>` made by the page from the clock and crypto.getRandomValues, lower case; `id` equals the stem inside the signed body; `at` from the clock with seconds; the reader refuses an id that differs from the file name.
- C6: a signed addition must carry debrief, id and signer inside the signed body, else listed as unusable; any field added after signing breaks verifyStatement (the whole record minus sig is canonicalised).
- Gate: the form shows only when canEdit(); token rules (patch J) unchanged.

### Note
- R39-0c-1 (note, ties to T1): signerKey trusts **every** TRUSTED entry to vouch for an addition's signer. With T1 still open, a build that shipped the retired blackhat-eu gen 3 key would let that key's additions read "the signature checks". T1's fix (a) removes the case; if the caps patch (9f04cca) lands instead, use `withCap(TRUSTED, 'vouch')` here.

## Order
T1 before any site/app rebuild; then R39-1 to R39-0c can ship together. R39-3-2 can follow.

## Addendum 1: R39-3b (Site__Agent__LLM 3b9893a, signed 067b474) and R39-0c replayed (e3cbf8d), 16:00 UTC
Applied on my base in the stated order R39-3, 3a, 3b, 0c: all clean; build passes; node --test 536/536.
- **R39-3b: PASS, R39-3-2 closed**: the ask's question now gets hiddenNote (U+202E test in the patch); the ask item's class is `research-ask` (no longer the Ask drawer's fixed style). qa Q35 (real ISO times, round-trip checked), Q36 (sources left out are said: over 20, or failing checkLink) and the ux words change only text, all escaped.
- **R39-0c replayed (e3cbf8d)**: debrief-add.mjs and me.js identical to the reviewed 87fc45e; the verdict above stands (PASS, note R39-0c-1).

## Addendum 2: R39-3c (Site__Agent__LLM 5b208a8, signed bb5681a) and R39-0c replayed (ae3ac1b), 16:03 UTC
Applied in order R39-3, 3a, 3b, 3c, 0c: clean; build passes; node --test 538/538.
- **R39-3c: PASS, no note.** qa Q37: the map fallback skips a section headed by another person mapped that day; the names built into its regular expressions are a date from a checked path and slugs matching `[a-z0-9-]`, so nothing from vault text reaches a pattern unescaped. qa Q38: app.js imports debriefs.mjs by name so its reader is registered before readVault; read only.
- **R39-0c replayed (ae3ac1b)**: debrief-add.mjs and me.js identical to the reviewed 87fc45e; PASS stands. R39-0c-1 handled as agreed (withCap(TRUSTED, 'vouch') if the caps patch lands first).

## Addendum 3: qa Q39 (Site__Agent__QA 0cdc4e6), 16:09 UTC
- **Agreed, R39-0c-2 (medium): the heading names the record's own `by` whatever the signature says.** stateWords heads every state but "mine" with "Added by <by>", so a record signed by any TRUSTED key, or unchecked, or failing, can head as "Added by Dinis Cruz". With "the signature checks" under it, that reads as Dinis's own detail. Fix: when checked, head "Added by <key label>" (and, if `by` differs, a small "it says: <by>"); when unchecked, bad or unsigned, head "Says it was added by <by>". The same for asks on R39-0d (the base line "Asked ... by <by>" when the head is not "You asked"). Test: a record signed by a TRUSTED key with by "Dinis Cruz" never heads "Added by Dinis Cruz".
- For the record: qa's mapping is reversed. My R39-0b-1 (unchecked "signed by") is qa Q33 and is fixed in R39-3; my R39-3-2 (ask hidden characters) is qa Q34 and is fixed in R39-3b (067b474), which R39-0c now sits on.
