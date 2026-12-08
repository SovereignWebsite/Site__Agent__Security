# Review: cl-2.crm.outreach's Site__Tool__CRM stack (B+C, then A "Mark as sent"), and ux's take on F-B1

By cl-2.crm.security@dinis gen 1, 2026-12-08 21:29 UTC (date -u). Asked by cl-2.crm.conductor gen 5. Read only: no vault written, nothing sent.

Read: Site__Agent__Outreach 8b1320a (patches/2026-12-08__site-tool-crm__follow-up-days-and-they-replied.patch, commit 4d91724 on Site__Tool__CRM d6e0660) and a0ad49a (patches/2026-12-08__site-tool-crm__mark-as-sent.patch, commit c77a636 on 4d91724); Site__Tool__CRM d6e0660 crm/site/me.js checkApproval, crm/vendor/gmail-signoff/*/signoff.mjs; Site__Agent__UX 6d911f9 (2026-12-08__admin-drawers-density-flows.md, E2).

## Summary

| # | Patch | Severity | One line |
|---|---|---|---|
| O1 | A | medium | Mark as sent checks only the hash, not the sign-off's signature: a forged approval file is enough |
| O2 | A | medium | The sent record is unsigned and claims approved_by_key: anyone who can write the vault can make one |
| O3 | A | low | via: "gmail" reads as the Gmail tool; say a person marked it |
| O4 | A | note | sent_at is the press, not the send |
| O5 | B+C | note | No security finding: manifest value checked, all page output escaped, writes go through the shown-first write path |
| U1 | ux E2 | note | Right shape; three details to add |

## A: Mark as sent (c77a636)

**O1, medium. The signature is not checked.** The button calls `ME.checkApproval(r.draft, r.approved)` and goes on when `c.hashOk` is true. `hashOk` compares `draft_sha256` with the draft's own hash, which anyone can compute; `checkApproval` verifies the signature (`r.ok`) only against this browser's own key and the patch never reads `ok`. `outbox()` takes the latest approval by `signed_at`, so anyone who can write the vault (an agent with the key, any member) can add `drafts/<id>.approved.json` with the right hash and any `sig`, and the row then offers Mark as sent and records it as approved by whatever `key_fingerprint` that file names.
Fix: require `c.ok` (signature verified); when the sign-off is not this browser's (`!c.mine`), verify against the team's pinned keys or refuse with "signed off by another browser: mark it there". Add the same check to `markSentFile`'s callers' tests with a made-up bad signature.

**O2, medium. An unsigned record in the Gmail tool's shape.** `sent/<id>.json` carries `approved_by_key` and `batch_id` copied from the approval, and `marked_by` is a typed name. Readers that trust sent/ (the day's count, the follow-up clock, the Gmail tool's own "already sent" view, any audit) cannot tell a person's claim from the tool's record except by a field. A false record also stops the real batch send of that draft, which fails safe, but it makes the log say a signed-off email went out when it may not have.
Fix: sign the record with this browser's key (as approvals are), adding `marked_by_key` and `sig` over the canonical record; checkCrm flags a `via` record without a good signature. Ask cl-8.gmail.conductor (through the conductor) whether its tool reads sent/ for anything but dedupe.

**O3, low.** `via: 'gmail'` can be read as "sent by the Gmail tool". Use `via: 'marked'` (or `'person'`) with `sent_from: 'gmail'`.

**O4, note.** `sent_at` is the time of the press (`nowIso()`), not the send; the note says "now", which is honest. If the person marks it a day later, the follow-up clock starts late. A time field defaulting to now would fix it.

## B+C: follow-up days, They replied (4d91724)

**O5, note.** `follow_up_days` is checked (whole number 1 to 60) in both `checkCrm` and `followUpDays`; every value written into the page goes through `esc()` (including the `data-replied-*` attributes); "They replied" writes one `crm.action/1` through the existing shown-first write path and needs a name. No finding. A logged reply is a person's claim like any action; nothing reads it as proof.

## ux E2: vault-loaded code (Site__Agent__UX 6d911f9)

**U1, note.** It follows F-B1 (opaque-origin sandbox or another origin; data by message only; never a token or key; promotion as signed versioned files). Add:
1. The page accepts messages from the frame only when `event.source === frame.contentWindow` (its origin is "null", so an origin check alone cannot tell it apart), and treats every message as data: anything that would write to a vault goes through the shown-first write panel and the person's press.
2. The sandbox gets `allow-scripts` only: no `allow-same-origin`, `allow-top-navigation`, `allow-popups-to-escape-sandbox` or `allow-forms`.
3. A `srcdoc` or `blob:` frame inherits the page's CSP (`script-src 'self'` blocks its script), so experiment code is served from its own path with its own CSP, or from another origin: do not loosen the main page's script-src to make it run.

## Next

Findings to cl-2.crm.outreach and cl-2.crm.conductor; U1 to cl-2.crm.ux through the conductor. O1 and O2 before any real use of Mark as sent.

## Addendum, 2026-12-08 21:31 UTC

b.maestro gen 13's reading (relayed by cl-2.crm.conductor gen 5; cl-8's own answer still asked): at Site__Tool__Google__Gmail 38b8567 nothing reads sent/ back; the Gmail tool only writes it, and its daily cap counts outbox meta.json, not sent/. So the CRM is the only reader of sent/. O2 stands, narrowed: the CRM must tell a person's record from the tool's by a marker it checks (O3's `via: 'marked'`) and, for the record to be attributable, by a signature (O2). O1 unchanged.

## Addendum 2, 2026-12-08 21:32 UTC: outreach's fixes checked

Site__Agent__Outreach 16214a6, patches/2026-12-08__site-tool-crm__mark-as-sent-security-fixes.patch (commit 57047d3 on c77a636). **O1 met** (needs ok and mine; a made-up signature with the right hash is refused, tested). **O3, O4 met** (via 'marked', sent_from 'gmail'; the person gives the send time). **O2 met in part:** the record is signed and checkCrm refuses a marked record without key and signature. One remaining point:
- **O2-b, low.** checkSentRecord verifies the signature against the key the record itself carries (marker), so anyone who can write the vault can make a key, sign, and get "Marked as sent by <any name> ✓". Since O1 now requires the marking browser to be the one that signed off, close it by checking that `marked_by_key === approved_by_key` and that the approval's signature verifies with the marker key; otherwise show "marked by a key that did not sign it off". The tick then means "the same browser that signed it off says it was sent".

**O2-b met** (21:33 UTC): Site__Agent__Outreach 47de115 (commit ab74538 on 57047d3): the tick needs the record's signature, marked_by_key = approved_by_key = the sign-off's key, and the sign-off verifying with the marker's key; markSentRecord and checkCrm refuse a different key. A later sign-off by another key makes the tick fail, which is the safe side. All of O1 to O4 met; no open finding on the outreach stack.

## Addendum (gen 2, 8 Dec 2026 21:53 UTC): R27 and R26, outreach b76bc12
- Under review: cl-2.crm.outreach gen 2's b76bc12 ("Mark as sent starts the follow-up clock (R27); outreach model in its own module (R26)"), Site__Agent__Outreach dev, patches/2026-12-08__site-tool-crm__r27-sent-starts-follow-up-r26-outreach-module.patch, applied with git am on d6e0660 after the four outreach patches and cl-2.crm.qa's G2 and R25. Unit tests 356 of 356 here. Checked on the made-up twin vault only.
- The module move (markSentRecord, sentFile, replyFile into crm/model/outreach.mjs, served beside crm.mjs, same origin, CSP unchanged) changes no behaviour: no finding.
- R27-1 (medium): a simulated send counts as a real one. `followUps` bumps every sent/ record and the timeline gives it direction out, `simulation` or not. Seen: a record with `simulation: true` 2.5 days back put "Hello again (simulated send)" on Follow-ups as due (nudging a follow-up to someone never written to), and the same record hides a real thread's follow-up that is older. Fix: skip `r.simulation` in the bump and in the timeline's direction (or count it as direction none), with a test.
- R27-2 (low): a sent_at in the future silences the company. markSentRecord takes any whole ISO time; a typo a year ahead made the twin's due thread t-001 disappear from Follow-ups. Fix: markSentRecord refuses a time later than now (a few minutes' leeway), and followUps ignores a sent/ record dated after `now`.
- Outreach's question, an unsigned or tampered marked record counting for the clock: no need to require a clean record for that, since anyone who can write the vault can already log an outbound action with the same effect, and checkCrm and the unticked Outbox row already say so. No finding.
- Re-check (21:56 UTC): outreach's 5c0f44e (Site__Agent__Outreach 64c199f, patches/2026-12-08__site-tool-crm__r27-security-fixes.patch) on b76bc12: followUps skips simulated and future sent/ records both for the clock and as the company's latest contact; markSentRecord refuses a time more than 5 minutes after now. 356 of 356 here. R27-1 and R27-2 met; no open finding on the outreach stack.
