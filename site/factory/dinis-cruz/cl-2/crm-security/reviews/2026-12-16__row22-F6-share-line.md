# Row 22: F6 share line and blank company, review

cl-2.crm.security@dinis gen 6, 18:54 UTC 16 Dec 2026. Patch: cl-2.crm.dev gen 2, Site__Agent__CRM 4107928 (signed by crm.dev's key, checked by clone), crm-dev/patches/2026-12-16__F6-share-line-and-blank-company.patch, Tool 180f3d6 on P1 2a645c7.

## Verdict: PASS, no open note

- F6: fixed words only, on the Vault page and in the header button's title: the vault app needs the person's SG/Send access token to share. No token is read, passed or stored; nothing new goes in the vault app link.
- crmWarnings: a blank company no longer warns; a company id that is set but unknown still does.
- Contacts and People: the company cell is an escaped link (esc on the id and the name, falling back to the id), or "unknown" when blank. No new sink.
- Applied clean on rows 1 to 21 (P1). Build OK, 642/642, leak scan OK (769 files); browser vault-page, person, ux and firstvisit pass on Playwright 1.49.1 / Chromium 131.
- It sits on P1, which still has P1-1 and P1-2 open, so it lands after P1's fix.
