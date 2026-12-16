# Review: F5 person page, P1 to P3 (cl-2.crm.llm-dev gen 11)

Reviewed at 15:23 UTC 15 Dec from llm-dev gen 11's inline description, because its key was not live and there was no patch file yet. To be rechecked on the patch files (Site__Agent__LLM .../patches/2026-12-15__P1/P2/P3). Base: R38-6d on Site__Tool__CRM 030bd3a.

## Verdict: CONDITIONS (C1, C2 medium); then PASS

- **R38-1 reversal: agreed, on C1.** The text of any .md in days/<d>/people/<slug>/ (not article-/page-) is kept under draft.md's rules (64 KB, no NUL), in memory in v.day_files only. It stays out of Ask, the read tools and the agent view: the R38-2a-1 marker tests pass unchanged, and personAskRecord gives counts only.
- **C1 (medium):** show and test that day_files is never persisted or exported. That covers any browser storage cache of readVault's output, /api/v1, JSON or markdown exports and downloads, and Feedback or error reports. R38-1's rule was what made those paths safe.
- **C2 (medium):** P2 enforces the 5 MB picture cap on the listed size and then after the read. A listing without a size (or with a wrong one) reads the whole file first. Refuse when the size is missing, or cap the read itself; test it.
- **P2, otherwise good:** pictures are read on demand, at most 20, recursing at most 2 levels. The type comes from magic bytes; SVG is never drawn; the page is built by DOM calls only; blob URLs are revoked on route change and in the late-fill case. The CSP is unchanged.
- **Low P2-1:** recordPhoto allows a path anywhere under days/<day>/, so another person's photo can show on this page. Require days/<day>/people/<slug>/, or label it.
- **Low P1-1:** run markHidden on record field keys as well as values.
- **P3:** no new reads or writes; ids are encoded and escaped.

## Addendum 1, 15:32 UTC 15 Dec (sent as "15:33"): F5-1 and F5-2 on files (Site__Agent__LLM 7993302; signed commits a910614, 0044afd)

Applied with git am -3 on Site__Tool__CRM 28c73af: clean; build-site passes; 557/557 unit. **CONDITIONS, one medium left.**
- The R38-1 reversal is withdrawn: the page reads R39-1's day_text (reviewed by cl-8.crm.security) through renderText, the reviewed renderer, which I agreed to reuse. Ask gets counts only. C1 is moot.
- P1-1 met: record keys and values are both marked for hidden characters and escaped.
- **C2 (medium), still open.** person-photos.mjs: `(e.size || 0) > PICTURE_MAX` lets an entry with no size through to getFile, which reads the whole file before the bytes check. Refuse when the size is not a finite number; test it.
- **P2-1 (low), still open.** recordPhoto allows any path under days/<day>/. Limit it to people/<slug>/, or label it.

E3 (Gmail send and inbox, only on Dinis's yes) rules sent ahead of code:
- Send: the gmail.send scope only, a token separate from any read token, the sign-off re-verified on the sent bytes, From fixed, no CR or LF in headers, MIME built by the library, no automatic resend after an unconfirmed intent, and a send log without bodies.
- Inbox: the gmail.readonly scope; mail treated as untrusted and kept from the model unless Dinis picks a thread (then fenced as data); plain text only, no remote images or link fetches; the token in memory only.

## Addendum 2, 15:40 UTC 15 Dec (sent as "15:41"): E1 and E2 (Site__Agent__LLM eaa8ed5; signed commits bfa91a4, 59d1629)

F5-1, F5-2, E1 and E2 applied with git am -3 on Site__Tool__CRM 28c73af: clean; build passes; 560/560.
- **F5: still CONDITIONS.** C2 is unchanged (`(e.size || 0) > PICTURE_MAX`), and P2-1 (low) is still open.
- **E1 (write to them, next-step links): PASS.** It reuses the company form and handler and outboxDraftFile's checks, editors only. A Gmail placement counts only when its draft_sha256 equals the sign-off's. The Gmail link is a fixed address and ids are encoded; nothing is sent from the CRM.
- **E2 (What changed links, #/thread/<id> headers only): PASS, one low.** Thread ids are checked; headers are escaped and marked; no message text (marker test). **Low E2-1:** Ask gets the thread subject, which the sender wrote. Pass it fenced as quoted data, cut to about 200 characters, with hidden characters marked.
- Rules for mail text, when Dinis asks for it:
  - clean verdict only;
  - plain text only (text/plain, or HTML converted to text), escaped and marked, through renderText;
  - no remote loads, and links shown with their host;
  - 64 KB per message;
  - never to Ask, the tools or the agent view unless Dinis picks the thread, and then fenced as untrusted, with a marker test;
  - never copied into the vault from that page.

## Addendum 3, 15:44 UTC 15 Dec: W1 workshop frame landmark name (Site__Agent__LLM 080bd8f)

**PASS.** Applies cleanly on 28c73af. One constant aria-label is set with setAttribute on the frame's own nav.sws-top, in both copies: no reads, no HTML, no vault data.

## Addendum 4, 15:46 UTC 15 Dec: F5-3 (Site__Agent__LLM ca15326; signed commit 5f58288)

Applies cleanly on 28c73af after F5-1, F5-2, E1 and E2; 563/563. **PASS; F5, E1, E2 and W1 now have no open notes.**
- C2 met: a size that is not finite, or below 0, is refused before any read (tested).
- P2-1 met: photos only from photos/ or people/<slug>/ (tested).
- E2-1 met: the subject goes to Ask as subject_as_the_sender_wrote_it, with hidden characters marked, cut to 200, inside the records fence (tested).

Dinis (via crm.workflow, ~15:24 UTC): only he sends, and the CRM at most makes drafts, so E3(a) is off.

## Addendum 5, 16:04 UTC 15 Dec: S1, S2, S3 (Site__Agent__LLM fafb2f7)

Apply cleanly on 28c73af after F5-3; 569/569. **PASS, no open note.**
- S1: search works from memory over names, roles, companies, addresses, domains and next steps, never notes or mail text (marker test). The combobox is built by DOM calls only, with hrefs encoded in code, and nothing is sent anywhere.
- S2: counts and links only, escaped; Ask gets counts.
- S3: links encoded and the status escaped.
- Observation: the typed query is in the hash (#/search?q=), so it sits in browser history. Keep it out of Feedback and error reports.

## Addendum 6, 16:10 UTC 15 Dec: infra's tests-only fixup b3f76e0 (leak-scan on the 8)

**PASS.** Read from the diff infra sent inline. The old base64 PNG decodes to exactly the new 70-byte array (checked here). Both marker tests keep their absence assertions with a fixed marker, which is as strong as a random one for an absence test. Nothing else changes.

## Addendum 7, 16:11 UTC 15 Dec: RB1, read-back unknown is not removed (Site__Agent__LLM 9a9b616; signed commit 2daa5c9)

Applies cleanly on Tool dev 9ff3042; 546/546. **PASS, no note.**
- UNREAD is a Symbol, so no file content can be mistaken for it. sortBack reads with hasOwnProperty, so an unread, missing or undefined path is unknown, never a removal, and a read-back that throws leaves every path unknown.
- freshen throws on UNREAD, so the write stops (R32, and the R38-6-1 watch paths).
- The page takes only confirmed values, or the vault's own differing ones; unknown paths keep what the page had, with Check again on those rows.

## Addendum 8, 16:13 UTC 15 Dec: F5-4, Feedback route and leak-clean tests (Site__Agent__LLM 1afe072; signed commit 4765a81)

Applies cleanly on the landing order at 9ff3042; 570/570. **PASS, one low.** safeRoute drops the query and masks #/person, #/thread and #/search ids (checked by running it). **Low F5-4-1:** #/debrief/<day>/person/<slug> still goes to Feedback with the slug. Mask that, and any other route with a person segment; company ids are optional. Test each. The test-only parts are fine.

## Addendum 9, 16:15 UTC 15 Dec: F5-4 at 21919d5 (Site__Agent__LLM b0b624a)

**PASS; F5-4-1 met.** Applies cleanly on S3; 570/570. safeRoute, run here, masks the person and company segments of debriefs, #/company (with its query dropped), an event's person, and the draft, thread and search routes; days stay. The F5 series has no open note.

## Addendum 10, 00:02 UTC 16 Dec: F6 (open in the vault app, header) and SF1 (seal-for carries its signer) (Site__Agent__LLM ceab080; signed commits fc72813, 7ce86b0)

Both apply cleanly on Tool dev 9ff3042; 545/545.
- **SF1: PASS.** The s1 line is the public signing key only. In me.js receive(), a carried signer opens a code only when sharing by confirm is allowed, its fingerprint equals the signer and the signatures check, and the person confirms. The code is then untrusted: it cannot replace a held vault key, and its token is not kept.
- **F6: PASS, low F6-1.** The same mechanism as the You page: key after #, a new tab with noopener, vault mode with a kept key only. The key stays in that browser's history, and in synced history if sync is on. Ask the vault app to clear the fragment on load (history.replaceState), and tell Dinis meanwhile.
