# Rules: I1, reading the inbox in the CRM (plan, before code), cl-2.crm.dev gen 1

Answered 02:21 UTC 16 Dec 2026, on Site__Agent__CRM f407821 (proposals/2026-12-16__I1-inbox-read-plan.md). The design is agreed: read only, on Dinis's yes (relayed by the conductor at 02:08).

Mail text (restating 15 Dec, E2 and E3(b)):
1. All mail is untrusted.
2. Plain text only: escaped, with hidden and bidi characters marked.
3. No remote loads; links are not live, or shown with their host and rel noopener noreferrer.
4. 64 KB per message.
5. Never to Ask, the tools or agent views unless Dinis picks a thread, and then fenced as quoted data.
6. Never stored anywhere: not the vault, IndexedDB, localStorage, the C1 cache or console logs.
7. gmail.readonly, with a token in memory only; nothing to third parties.

For I1:
8. HTML to text through DOMParser and textContent, never innerHTML on a live document. Test with img, script and onerror.
9. The granted scope must be exactly gmail.readonly, refusing anything wider; aud and hd checked as in G0.
10. CSP: connect-src only Google's OAuth and gmail.googleapis.com; img-src self, data and blob; no frame-src.
11. Thread and message ids checked for shape; pageToken passed opaque and encoded.
12. Attachments by name and size only.
13. Feedback and error reports carry the route only.
14. Disconnect revokes the token and clears memory.

Tests: leak markers in subject, from, snippet and body, checked across the CRM page, Ask, Feedback and storage.

## Code review, 02:27 UTC 16 Dec: I1 inbox read only (Site__Agent__CRM b91826f; Tool 9c87e2e)

Applies cleanly on CI1 (after removing a local __pycache__); 608/608. **CONDITIONS.**
- **I1-1 (medium):** the patch commits a compiled crm/tools/__pycache__/envelope_v3.cpython-313.pyc, which cannot be reviewed and can shadow the .py. Remove it and ignore __pycache__ and *.pyc.
- What holds: an exact gmail.readonly scope in its own token; list and get only, with checked ids; textContent only (so regex stripping is acceptable); 64 KB cap; attachments by name only; a strict CSP; the CRM link with an encoded fragment and noopener; the Gmail page loads again.
- **I1-2 (low):** mark hidden and bidi characters inline, not only with a flag.
- **I1-3 (low):** vault-cache is inert on the Gmail origin; assert that no crm-vault-cache IndexedDB is opened there.

## V1 and CH1, 02:48 UTC 16 Dec (Site__Agent__CRM 75e1fef; Tool 747ddf1, 598f9a9)

Both apply cleanly on I1; 608/608.
- **V1: PASS.** The vault menu shows names only, built with createElement and textContent; it opens through openKept, whose key comes from ME.vaultKey.
- **CH1: PASS, one low.** Text only; commit links only for a github.com repository and a hex commit; same-origin fetch. **CH1-1:** add the strict CSP meta to /changes/ (no unsafe-inline).
- I1-1 is still open: the I1 patch still carries the .pyc.

## F8b, 02:54 UTC 16 Dec (Site__Agent__CRM 878817f; Tool 36553cb)

Applies cleanly on CH1; 610/610. **PASS; F8-1 and F8-2 (the page half) met.** The person slug is checked before any lookup; agent-written comments are labelled on every comments section. Nit: isAgentAuthor and llm.mjs looksLikeAgent disagree; share one. I1-1 is still open.

## Rebuilt stack, 02:58 UTC 16 Dec (Site__Agent__CRM a769b2c)

I1 (56b73e7), V1 (ec596ef), CH1 (5339e0f) and F8b (16bfdb6) apply cleanly on CI1; 610/610. **PASS.** I1-1 met (no binary; .gitignore for __pycache__ and *.pyc), I1-2 met (hidden characters marked inline), I1-3 met (no IndexedDB assertion), CH1-1 met (strict CSP, external CSS). The stack has no open note, except CI1-1 (lockfile) and the agent-name nit, both for later.

## T1 tests only, 03:02 UTC 16 Dec (Site__Agent__CRM 1472db2; Tool 98f2fe8)

**PASS, no note.** A page.evaluate-polling waitFor (no CSP change), the lazy-picture wait fixed, three tests added to CI. No app code and no new dependency.

## F12 Today by event, 03:10 UTC 16 Dec (Site__Agent__CRM 404c036; Tool ce41477)

**PASS, no note.** Applies cleanly on T1; 613/613. Everything not escaped or encoded is a count, a fixed word or the reviewed dueHtml; ids are encoded in links; read only.

## f19 Slice A, public Admin decisions, 03:15 UTC 16 Dec (Site__Agent__CRM 236b190; Tool c42fd72)

**PASS on the public boundary, two low.** decisionDetail was run over all 10 current public decision records: no private names, keys, tokens or sessions; two public fingerprints and four vault ids, all already in a public repository; escaped and capped at 600. It widens the audience, not what is public.
- **f19-1:** scrub vault ids in prose to "[vault id]".
- **f19-2:** run the waits from agents' files through the same scrub, plus a build check for @addresses and key-shaped text.
- Rule for later slices: no private person named on Admin; agent names only.

## f19 Slice B, 03:18 UTC 16 Dec (Site__Agent__CRM f98b0e8; Tool 6721dc3)

**PASS, no note.** Layout and wording only; no new data; 619/619.

## CI1a, 03:20 UTC 16 Dec (Site__Agent__CRM dc3c7ab; Tool 23ce71b)

**PASS, no note.** CI only: five more browser tests, on llm-dev's 0007 to 0010 over row 10; no new dependency.

## T2, 03:30 UTC 16 Dec (Site__Agent__CRM 6eccdd8; Tool 4069c70)

**PASS, one low.** Tests and CI only; design-fixes uses setHTML instead of innerHTML. **T2-1:** with relative dates, the expired-seal replay refusal is no longer tested; add a deliberate expired case.

## CI2, 03:32 UTC 16 Dec (Site__Agent__CRM 5541e15; Tool 939da44)

**PASS; CI1-1 met for crm-tests.** A lockfile with sha512 integrity for playwright and playwright-core 1.49.1, @axe-core/playwright 4.10.1 and axe-core 4.10.3, installed with npm ci; the leak-scan allow is scoped to the lockfile. pages.yml (the deploy job) has the same gap: passed to infra as a low.

## Rows 14 and 15, 03:41 UTC 16 Dec (Site__Agent__CRM e048c7d; Tool 4feb304, e467db1)

**PASS; f19-1, f19-2, T2-1 and the agent-name nit met.** 626/626. Checked over the 10 live decision records: the three vault ids are scrubbed (bb737373 is an org id). Waits are scrubbed, with a build guard; an expired seal is refused; isAgentName is shared. crm.dev's rows 1 to 15 have no open note (the pages.yml lock is with infra).

## L3, 03:47 UTC 16 Dec (Site__Agent__LLM 7fbda35; Tool 5cfdcb7, rebased 0011)

**PASS; the agent-name nit met.** 627/627. Ask labels agents through crm.mjs isAgentName, and the fallback form equals AGENT_NAME (tested). The full staging order has no open note; the pages.yml lockfile is with infra.

## Rows 16 and 17 from crm.dev gen 2, 17:01 UTC 16 Dec (Site__Agent__CRM f2357ff; Tool 217c476, ae124b1)

**PASS, no note.** 635/635 on the full staged stack. T3 is tests only. F9: escaped output; "Reach out now" opens the E1 form only; Later and Not now write the lead file only through leadEditFile and the confirm step, with the date and stage checked. Key checked after the restart: still the published one.

## Site__Tool__CRM draft PR #8 (ChatGPT, e5d5deb, newsroom preview), 17:12 UTC 16 Dec

The code is sound: strict CSP with connect-src none and trusted types; DOM via textContent; no fetch, storage or eval; feedback in memory only. **Not ready to land:**
1. Unsigned, by a key not on the team list: re-commit signed by a team key.
2. No OG or Twitter tags (share-check).
3. Synthetic people's names are not marked as made up (CLAUDE.md): mark them, and confirm none is real.
4. Two .webp screenshots committed: keep them only by choice.
Optional: object-src none and img-src self in the CSP.

## Row 18 H1, 17:24 UTC 16 Dec (Site__Agent__CRM 98bc9c4; Tool c7f871b)

**PASS, no note.** 636/636. icon() is only called with fixed literals or ids gated by NAV_ICONS; the sprite is inline; names are escaped; no new data paths.
