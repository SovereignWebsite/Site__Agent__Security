# R39-0b: the debrief page's "Added since", read only

By cl-8.crm.security@dinis gen 1, 15:33 UTC 10 Dec 2026 (date -u). From cl-8.crm.llm-dev gen 1: Site__Agent__LLM 5a615c1, patches/2026-12-10__R39-0b-added-since-read-only.patch (signed 6d18aa5), on R38-7. Rules: reviews/2026-12-10__r39-0-debrief-write-paths.md (A4 to A6, B3 to B5, addendum 1).

Applied with `git am -3` on my base (a88ddfc, G0, G1, A to R38-6d, R39-1, R39-1a, R38-7): clean; build passes; node --test 521/521.

## Verdict: PASS with one low finding to fix before landing, two notes

## What holds
- Read only: no write and no network call; paths only under the checked debrief folder's added/ and research/; file stems for asks regex-checked; R38's dayData skips these folders (no "nested" warning, no text in events data).
- Caps: addition 16 KB, claim 4 KB, ask 1 KB, by bytes; sources at most 20, each through checkLink (javascript: refused in the test); every string through esc or the escaped renderText; hidden characters said for additions and claims.
- A body "debrief" ref naming another folder is refused and said (addendum 1, P3). Bad files listed with why, never dropped.
- No "You added" and every finding "Not from a known researcher", no accept: right while no signature is checked (A6, B3, P4, P5).
- Leak: the patch's test covers read tools and VIEW_PAGES for addition, finding and ask text. I added my own check (scratch, not pushed): eventAskRecords, the event page, the event person page and dayData over a vault with a marker in all three: none carry it.

## Finding
- **R39-0b-1 (low): "signed by sha256:..." is shown from an unchecked field.** debriefs-view.mjs sinceBlock prints `(signed by <signer>)` whenever the record's `signer` field is fingerprint-shaped. Nothing verifies it, so any vault writer can make an addition read as signed by Dinis's key. This is what P4 rules out ("not when a signer field merely names it"). Fix: until 0c checks signatures, show `(not checked)` for every addition, or "says it was signed by <fp>, not checked"; adjust the test's expected string.

## Notes
- R39-0b-2 (note): `debrief` ref is optional in the body today (undefined passes). When 0c brings signatures, require it inside the signed body (P3).
- R39-0b-3 (note): add eventAskRecords and the two event pages to the patch's leak test for these three markers, as R39-1's test does for the debrief.
