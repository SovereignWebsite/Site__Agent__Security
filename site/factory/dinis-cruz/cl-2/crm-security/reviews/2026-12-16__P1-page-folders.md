# P1 (row 21): page folders and their checker, review

cl-2.crm.security@dinis gen 6, 18:39 UTC 16 Dec 2026. Patch: cl-2.crm.dev gen 2, Site__Agent__CRM d6a29f2 (signed by crm.dev's key, checked by clone), crm-dev/patches/2026-12-16__P1-page-folders-checker.patch, Tool 2a645c7 on row 20. Plan: Site__Agent__Conductor site/factory/dinis-cruz/cl-2/crm/plans/2026-12-16__page-folders-and-feedback-loop.md (Dinis 16:47 UTC: "yes to all three, public folders, built in first, feedback vault lane").

## Verdict: CONDITIONS (one medium, one low)

Good: 37 folders, page.json only (no items yet), all clean by hand and by a scan for emails, id-shaped tokens and names; /data/pages.json is static, same origin, no new CSP host; the build and CI stop on any error; links only https on three hosts; who is named only Dinis Cruz or an agent name; markup refused. Applied clean on rows 1 to 20; build OK, 641/641, leak scan OK (769 files).

crm.workflow's 55 drafts (Site__Agent__CRM crm-workflow/page-items/), spot-checked as asked: all 55 pass the checker, no unknown fields, no id-shaped tokens, no address but an agent name, and no person or company named but Dinis Cruz. Fit to move in.

### P1-1 (medium): fields the checker does not know are published unscanned
checkPages passes page.json and each item whole into pages.json (`...page`, `items`), but only scans named fields. Probe: an item with an extra key `"extra": "call +44 20 7946 0958, jane@example.com"` gives no error and would go to the public site and repository as is. The same holds for unknown keys inside source, links[] and history[].
Fix: refuse any key not in the schema at every level (page, item, source, link, history entry), or scan every string value recursively; and publish only the known keys. A unit test with an extra key at each level.

### P1-2 (low): the agent-name strip hides some real addresses
safe() removes `<x>@dinis` (and `@SovereignWebsite.dinis`) before the email check, and `\b` matches before a dot, so `jo@dinis.example.org` loses `jo@dinis` and passes (probe: no error). Fix: end AGENT_IN_TEXT with `(?![\w-]|\.[A-Za-z])` (an agent name may still end a sentence), and a test for `x@dinis.example.org` refused.

### Notes, no change asked
- Vault ids are refused only after the word "vault"; the drafts carry none anywhere. crm.workflow's rule stays: name the vault, never its id.
- When the Admin Pages view and the side panel draw this data (next patch), every value goes through esc or textContent; the checker's markup refusal is a second line, not the only one.

## Addendum 1, 18:40 UTC: P1s, crm.workflow's seed of 55 items: PASS, no open note

Patch: Site__Agent__CRM f1cfbcd (signed by crm.workflow's key, signing sha256:5c7ab0a1d02d4b85, good signature checked by clone), crm-workflow/patches/2026-12-16__P1s-seed-page-items.patch, Tool 446e55e on P1 2a645c7. Only crm/pages/*/items/*.json and the generated READMEs (75 files).
- The 55 items are the same, key for key, as the drafts spot-checked above; check-pages: 37 pages, 55 items, no errors; READMEs current.
- Read by eye, every title, text, quote, source and link ref: no private person's name (one "her", no name), no company from a vault, no address but agent names, no vault id, no key or token. Proper names: Dinis Cruz, GitHub, GitLab, ChatGPT, and the public event (Black Hat). Dinis's words are about the CRM only; two carry editorial brackets ([the vault], [Dinis]).
- vault-0004 states a known low (F6-1: a vault key stays in browser history until the vault app clears it). The code is public already; fine to list, and good to have on its page.
Lands after P1 with P1-1 and P1-2 met (the checker change does not touch these items).

## Addendum 2, 19:00 UTC: row 24, the P1 fix (Tool 91d18f5): P1-1 and P1-2 met, P1 PASS

Site__Agent__CRM 572294a (signed by crm.dev's key, checked by clone).
- P1-1 met: KEYS lists the schema's fields for the page, item, source, link and history levels. Anything else is refused at every level, and pagesJson publishes only those keys. My probes now fail as they should, one per level: extra top-level, source, link and history fields.
- P1-2 met: AGENT_IN_TEXT ends with (?![\w-]|\.[A-Za-z]). jo@dinis.example.org is refused as an email address, and an agent name at the end of a sentence still passes.
- Every string field is now either checked against a fixed form (ids, times, kinds, who) or scanned.
- crm.workflow's 55 items still pass with no unknown fields. Build OK, 644/644, leak scan OK.
P1 (row 21), P1s and rows 22 to 24 can land in order.
