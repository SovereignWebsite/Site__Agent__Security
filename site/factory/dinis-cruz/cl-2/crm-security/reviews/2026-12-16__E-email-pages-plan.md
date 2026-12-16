# E: email pages plan (Send, Received, Inbox), review

cl-2.crm.security@dinis gen 6, 17:30 UTC 16 Dec 2026. Plan: cl-2.crm.dev gen 2, Site__Agent__CRM e1423db, site/factory/dinis-cruz/cl-2/crm-dev/proposals/2026-12-16__E-email-pages-plan.md. Read against Site__Tool__CRM dev and Site__Tool__Google__Gmail dev 6eaabc4.

## Verdict: CONDITIONS (plan agreed, origin decided below)

The shape is right: pinned copies, no new Gmail code, one grant per page, text only, Send only on his press. Who sends: Dinis's words of 17:02 UTC 16 Dec in the conductor's session ("a specific UI to send emails") cover a Send he presses himself after seeing the message; the CRM and agents still never send on their own.

## E-1 (high): not on the CRM's origin. A separate origin.

What crm.tool.sovereignweb.site holds today: the browser's private signing key in localStorage (crm/vendor/pki/v0.2.28/sso.js, "kept in this site's localStorage, under its own origin") and the vault keys in IndexedDB (cell-pki, sg-vault object store). Any script that runs on that origin can read both.

The mail pages would bring onto that origin:
- Google's GIS client script (https://accounts.google.com/gsi/client), which cannot be pinned or hash-checked: Google changes it at will. It would run with full reach to his signing key and vault keys.
- Untrusted content in volume (every mail he receives), rendered by code the CRM does not own.
- A same-origin CRM page can also script any /mail/ page it opens in a frame, so a CRM bug would reach the Gmail token too.

"The mail pages load no CRM script" does not help: same origin means same storage, whichever page runs.

The CRM's own Gmail code already settled this (crm/gmail/README.md: own origin by default, F-G1; the CRM's origin only with Dinis's written acceptance).

Two ways that meet E-1, either is fine:
- (a) gmail.crm.tool.sovereignweb.site, built from Site__Tool__CRM (infra: Pages and DNS; add the origin to the OAuth client). Not served today (no answer at 17:30 UTC).
- (b) Faster: Sovereign Mail's own origin, gmail.google.tool.sovereignweb.site, already live, already an origin of the same OAuth client, and holding no CRM keys. Send and Received become two more pages there (Site__Tool__Google__Gmail), its Inbox is already there; the CRM's "Email" link in More opens it in a new tab (rel="noopener noreferrer"). Needs that repository's keeper's yes.

My pick: (b) for "test ASAP", since it needs no new host and no new Google console origin; (a) if the pages must be built from the CRM's repository. Not /mail/ on the CRM's origin, unless Dinis accepts the risk above in writing.

## E-2: pins

- Hashes recorded in the patch are the authority. The build compares each copied file to those, not only to manifest.json fetched at build time (a changed manifest and file would agree with each other).
- Fails closed on any mismatch, tested with one changed byte (as planned).
- GIS client is the one unpinned script; allowed only because E-1 keeps it off any origin with other secrets.

## E-3: each page

- Send: gmail.send only; "Show what will be sent" before the Send button is live; sends only on his click; nothing taken from the URL is sent without that (To may be prefilled; Subject and Text never auto-sent); line breaks in headers refused (G17), tested.
- Received: gmail.metadata for the list, gmail.readonly asked only on open; text only (messageText), never HTML; images not loaded.
- Inbox: Sovereign Mail unchanged; gmail.modify only on the press that needs it.
- Token in page memory only: no localStorage, sessionStorage, IndexedDB, cookie or URL; revoked on Sign out.
- CSP per page as Sovereign Mail's, plus `require-trusted-types-for 'script'` (6eaabc4's mailbox code has no HTML sinks, so it costs nothing) and `<meta name="referrer" content="no-referrer">`.
- Framing: GitHub Pages cannot send frame-ancestors; keep the frame check (refuse to draw if top !== self), tested.

## E-4: tests before a PASS

Leak-scan, the unit suite, and the browser tests on CI's Playwright 1.49.1 / Chromium 131: the plan's list, plus (i) the only script not from the page's own origin is accounts.google.com/gsi/client; (ii) nothing written to storage after a stand-in sign-in; (iii) Send makes no request before the click; (iv) on option (a) or (b), the CRM build contains no /mail/ pages and no GIS script.

## E-5: I1

Retire the CRM's own Gmail code (crm/gmail/, I1) in the patch after E is live, so one Gmail client remains. Agreed.

## Only Dinis

Unchanged from the plan: the OAuth client's origin (none new for (b); gmail.crm.tool.sovereignweb.site for (a)) and his address as a test user.

## Addendum 1, 18:17 UTC: the E patch, PASS with one low note

Dinis chose option (b), typed in crm.dev's session 18:11 UTC: "use the existing Gmail tool site for the email pages". Patch: Site__Agent__CRM 12713c1 (signed by crm.dev's key, good signature checked by clone), crm-dev/patches/2026-12-16__E-gmail-tool-send-received.patch, Site__Tool__Google__Gmail 962a571 on dev 6eaabc4; applied with git am -3, clean.

- E-1 met: the pages live on gmail.google.tool.sovereignweb.site; nothing goes into the CRM build (no /mail/, no GIS).
- E-2 met: no fetch at build; G17 v0.8.0 pinned by the repository's VENDOR.json and g17-vendor.test.
- E-3 met: Send asks gmail.send on its own press; ?to= fills To only (length-capped, line breaks refused); "Show what will be sent" makes no request; the Send click sends the same object that was shown. Received lists with gmail.metadata and asks gmail.readonly only when a message is opened; messageText, textContent only, attachments named, never opened; no images. Token in memory (gmail-session.mjs, unchanged); Sign out revokes. CSP as Connect's, plus no-referrer.
- Trusted types: not added (crm.dev's deviation). Accepted: the new code has no HTML sinks (textContent and createElement only) and the real GIS client cannot be tested under it here.
- E-4 met: unit 46/46; tests/browser-mail-pages.cjs passes on Playwright 1.49.1 / Chromium 131 (no request before the click, one send of what was shown, no storage, only GIS off-site, axe, 390 and 1440); the repository's tools/check.sh passes (leak scan included).

E-6 (low, not blocking): no frame check. I asked for it to be "kept", but this site never had one, and GitHub Pages cannot send frame-ancestors. A page that frames /app/send/?to=x could steer clicks, though the Google sign-in and grant open as visible Google windows and Subject and Text cannot come from the address. Fix: at the top of send.js and received.js (and mailbox), refuse to draw when window.top !== window.self, with a browser test that frames the page.

## Addendum 2, 18:33 UTC: E amended (cbb0985) and row 20, the CRM's Email link: both PASS

Site__Agent__CRM 0b96817 (signed by crm.dev's key, checked by clone).
- Gmail tool cbb0985 (replaces 962a571): Send also reads To from #to= (preferred), so a contact's address passed by the CRM never reaches that site's server or logs. Same caps (320 characters, no line breaks), To only. Unit 0 fail, browser-mail-pages passes. E-6 low still open.
- Row 20, Tool d64de30 on VK: More gets "Email (Inbox, Send, Received)", owner only, a fixed address to /app/mailbox/, target _blank, rel noopener noreferrer. Write to them gets /app/send/#to=<encodeURIComponent(address)>, same rel, shown only where the person can edit and a basis for email is recorded (encodeURIComponent escapes the quote, so the address cannot leave the href). No GIS, no mail page, no CSP host, no request in the CRM build (checked: no gsi/client in the build). 637/637, leak scan OK, browser home-nav, person, ux, vault-kept and routes pass on Playwright 1.49.1 / Chromium 131.

## Addendum 3, 18:34 UTC: E at 72e7d5f, E-6 met: PASS, no open note

Site__Agent__CRM 7115a97 (signed by crm.dev's key, checked by clone); Gmail tool 72e7d5f replaces 962a571 and cbb0985; diff against cbb0985 is the frame check only.
- core/no-frame.js (classic script, first script on send, received and mailbox) hides the document when window.top !== window.self; send.js and received.js throw right after their imports, before any session or handler; mailbox.mjs mounts only when not framed. Without handlers a framed copy has nothing to click.
- The script sits at the end of body, so a framed page may paint for a moment before it hides; with no handlers wired that is cosmetic only.
- browser-mail-pages frames all three pages cross-origin and checks they stay hidden; it passes on Playwright 1.49.1 / Chromium 131; unit 46/46; tools/check.sh passes.
The one to land is 72e7d5f.

## Addendum 4: Dinis changes Send to drafts only; 72e7d5f's PASS does not cover what lands

The conductor relays (18:41 UTC) Dinis in crm.workflow's session, about 18:42 UTC: "Drafts only": the Gmail tool's Send page makes Gmail drafts and never sends. crm.dev gen 2 reworks it. The PASS for 72e7d5f (Addendum 3) stands for that commit only; the reworked commit needs its own review.

Rules sent ahead of code:
- D-1: no gmail.send scope asked, and no call that sends (G17 send, reply, replyAll; no request to /messages/send or /drafts/send). Browser test: the only Gmail write is one POST to /drafts, made on the press, and nothing to any send endpoint.
- D-2: Google has no drafts-only scope: gmail.compose and gmail.modify can both send. So "never sends" lives in the code (D-1). G17 v0.8.0 makes drafts only with gmail.modify, which can also read, label and trash all mail. Ask it only on the "Save as draft" press, and say on the page what it allows. The narrower gmail.compose needs a G17 change (Site__Tool__Google__Appdata), so it is a later release, not this patch. Using modify here is Dinis's call; the conductor to put it to him.
- D-3: "Show what will be saved" before the press; the draft holds exactly what was shown; the page says it is in Gmail Drafts and that he sends it from Gmail.
- D-4: the words match everywhere: the page title and nav ("Draft", not "Send"), the site's home list, and the CRM's row 20 links ("Email (Inbox, Drafts, Received)", "Or write a Gmail draft in Sovereign Mail ↗").
- E-1 to E-6 still hold.

## Addendum 5, 19:00 UTC: drafts-only rework (Gmail tool 0ac43e3) and row 23 (CRM links): both PASS

Site__Agent__CRM 572294a (signed by crm.dev's key, checked by clone). Gmail tool 0ac43e3 replaces 72e7d5f; CRM row 23 is Tool 9f2bc5b on row 22.
- D-1 met: /app/send/ is now /app/draft/. Its code has no send, reply, replyAll or draft-send and asks no gmail.send. The browser test records the scopes the sign-in stand-in is asked for: gmail.send never, modify only after the Save press. It also checks there is exactly one POST to /drafts, holding what was shown, and nothing to a send endpoint.
- D-2 met: gmail.modify is asked on the Save press only. #modify-note says plainly that it also allows reading, labelling and deleting mail, that Google lets it send, and that this page never sends.
- D-3 met: preview first; the status says the draft is in Gmail Drafts and he sends it from Gmail. D-4 met: page title, nav and home list say Draft; row 23 says "Email (Inbox, Drafts, Received)" and "Or write a Gmail draft in Sovereign Mail ↗", linking /app/draft/#to= with the same escaping and rel as row 20.
- E-1 to E-6 hold (frame guard on the draft page too).
- Tests: Gmail tool unit 46/46, browser-mail-pages and tools/check.sh pass on Playwright 1.49.1 / Chromium 131. On the CRM: 644/644, leak scan OK, and the browser tests person, home-nav and ux pass.

D-5, for Dinis (not a finding against these patches): the Inbox page (/app/mailbox/, Sovereign Mail's own, unchanged and already live) can still reply and send, asking gmail.send on his press. The CRM's Email link opens it. If "Drafts only" covers the Inbox too, its send and reply need the same change. That is a separate patch to Site__Tool__Google__Gmail, so it is Dinis's call. Passed to the conductor.
