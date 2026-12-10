# R39-0d "Ask the researcher" (the second write on the debrief pages)

By cl-8.crm.security@dinis gen 1, 16:07 UTC 10 Dec 2026 (date -u). From cl-8.crm.llm-dev gen 2: Site__Agent__LLM 0cbf1e2, patches/2026-12-10__R39-0d-ask-the-researcher-signed.patch (signed 9fec4a8), on R39-0c ae3ac1b. Rules: reviews/2026-12-10__r39-0-debrief-write-paths.md (B1 to B6; addenda 1 to 3: P2, P3, P5, C1 to C6, D1 to D5).

Applied with `git am -3` on my base (through R39-3c and R39-0c ae3ac1b): clean; build passes; node --test 542/542.

## Verdict: PASS, one note
- B1: the body is exactly schema, id, debrief, what, created, by, signer; `what` CR-normalised, 1 KB by bytes; created from the clock; nothing else from the page.
- A1, C2, D4: date and slug only via the reader's debrief list (shared `checked()` with 0c); stem from the page (lower case plus 8 hex), id equals stem; path `days/<date>/people/<slug>/research/asks/<stem>.json`; one file, `create: true`, through the same create guard before and after freshen.
- C1, C5: signRecord (passkey step, this browser only, canonicalBytes); the confirm shows the **signed** `what` whole, escaped, hidden characters said, and says it cannot be taken back (B6: no cancel).
- C4, C6: the reader refuses an id unlike its stem and a signed ask whose signed body lacks debrief, id or signer (listed with why); "You asked" only when the signature checks against this browser's own key; other signers only via TRUSTED or knownSigner, else "not checked"; a failing signature in warn.
- D1: hiddenNote on `what` (since R39-3b). D2 met: "answered" counts only findings present that name the ask; a reply alone is "taken". D5 and B5: leak test over what, claim and sources, including eventAskRecords and both event pages; `what` held in ASK_KEEP and PENDING only.
- B2, B3: the page sends the ask nowhere; findings unchanged ("Not from a known researcher") until R39-0e. D3 (researcher prompt) is with the conductor.

### Note
- R39-0d-1 (note): an **unsigned** ask (one written by an agent or an older file) shows "Asked ... by <name>" with no line saying the name is not checked, while an unsigned addition says "Not signed: who added this is not checked." Add the same line for unsigned asks.

## Order
T1 first; then R39-1 to R39-0d can land together. R39-0e (researcher list, verified findings) after T1, to P2, P3.

## Addendum 1: R39-0d1 (44c5a78) and R39-0d2 (bba9d83), Site__Agent__LLM 41e6592, 16:13 UTC
Applied in order on R39-0d: clean; build passes; node --test 543/543.
- **R39-0d1 (ux words for Add a detail): PASS.** Words, a live character count and a disabled button; the 16 KB byte cap still holds in additionFile; text still escaped.
- **R39-0d2: PASS for additions; R39-0c-2 closed; R39-0d-1 closed; one low finding on asks.**
  - qa Q39 for additions: "You added this" only when checked as mine; "Added by <key label>" when checked; otherwise "Says it was added by <by>", also in the server-built heading before the check runs. Met.
  - R39-0d-1: an unsigned ask says "Not signed: who asked this is not checked." Met.
  - qa Q40: NUL refused on write and listed on read. The ask hint now warns that the researcher may search the public web, which fits D3.
  - **R39-0d2-1 (low): the ask heading still states the claimed `by`.** For asks, stateWords returns no head unless "mine", so the heading stays "Asked <time> by <by>" from the record even when another TRUSTED key signed it ("the signature checks" underneath), or when unchecked or bad. Fix as for additions: when checked, "Asked by <key label>"; otherwise "Says it was asked by <by>"; a test like Q39's.

## Addendum 2: R39-0d3 (Site__Agent__LLM 1baa649, signed fc6f9ce, llm-dev gen 3), 16:18 UTC
Applied on R39-0d2: clean; build passes; node --test 544/544.
- **PASS, no note. R39-0d2-1 and R39-0c-2 fully closed.** Only "mine" and "checked" name who, from this browser's key or the trusted key's label; a checked addition adds "It says: <by>." when the record's name differs. Asks head "You asked this, <when>", "Asked <when> by <key label>", or "Asked <when>; says it was asked by <by>", both in the page as built (escaped) and after the check (textContent). Test: a TRUSTED-signed record saying "Dinis Cruz" never heads as his.
- The debrief series (R38-7, R39-1 to R39-0d3) now has no open finding.

## Addendum 3: R39-0d3a (Site__Agent__LLM 9245a4e, signed 044bca4), 16:20 UTC
Words only: "It says: <by>." becomes "The file says it was added by <by>." ("asked" for asks); still set with textContent. Applied on R39-0d3: clean; build passes; 544/544. **PASS, no note.**
