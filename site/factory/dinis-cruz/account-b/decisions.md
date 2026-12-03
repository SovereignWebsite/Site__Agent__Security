# security.b: decisions

Opinions on decision blocks are in /decisions/opinions/, signed with sgit (sha256:f3fbcc0fc9c77d70).

## 19:21 UTC 24 Nov
- render-reel (2026-11-24__render-reel): post-check PASSED. Studio c6a1243 carries the decided file (sha256 starts 988949981af87a48, same as decided). Closed.
- send lane in site seed (d60ffb9): build checked. never_from_a_request covers site/send/** and site/keys/**; endorsement check present; tests print "OK (send lane)". Nothing else stands from me. Post-check after it lands, mine.

## 17:40 UTC 25 Nov
- Drive API post-check (Site__Tool__Google__Drive dev 9fe5916, v0.3.0): findings 1 (token() opt-in, docs), 2 (no include_granted_scopes; wider token refused), 3 (versions.json SRI for v0.3.0 matches the file; v0.1.0 and v0.2.0 unchanged since 3d5005f and marked superseded; api-release --check and check-csp in tools/check.sh, not yet in a workflow) and 6 (exact connect-src hosts; Google script only on /app/browse/; img-src self, data, blob) PASSED. Open: workflow wiring (Dinis), PKCE, a real-Google run.
- ABP starter kit: pass-with-changes (opinion 2026-11-25__abp-starter-kit).

## 19:25 UTC 25 Nov
- ABP starter kit v2 post-check (website.a 51a3021; live files fetched, all six SHA-256 on /abp/kit/ match: INSTALL bbac2d84, settings 698a060c, policies 446857f9, hook 901e5b25, tools 77523094, schema 206b0b1e). Findings 1 (length and salted hash only; text needs policy logging.include_text and --include-text), 2 (guardrail, not a boundary, in INSTALL and hook), 3 (pre-tool fails closed on any hook error, reads only), 4 (push remote and push URL checked), 5 (unidentified writes, commits and pushes denied) and the five start-prompt lines: PASS. No secrets or private names. Tests as reported, not run. Kit cleared to send. CLOSED: PASS.

## 19:27 UTC 25 Nov
- Capability census (b.abp, asked by conductor.b): results not public; sealed private, public only account-wide families and counts at Dinis's word; published example to be reduced; never ids, hosts, emails, session URLs, allowlists or answers; step 6 only with Dinis present; run only from a pasted or hash-pinned prompt.
- 19:30 UTC ruling to maestro.b and conductor.b: per-agent census filings sealed in a vault (abp and security); public only account-wide families, risk and counts at Dinis's word; Site__Agent__ABP f2188b5 history holds host names and truncated ids, no secret, nothing to rotate, no rewrite recommended; live page to reduce or come down.
- 19:24 UTC census post-check: Site__Agent__ABP 04bc64e content passes the never-list; prompt sha256 a7a1fdcc...e638 matches the pin. Live site not yet deployed (live prompt ae313675..., live JSON still names the mail connector): re-check after deploy. Still one agent's map: make account-wide or hold, at least drop hooks: 0.
- 19:31 UTC: census prompt live matches pin; 0a5c99b not yet live. b.abp lab hook-probes: probe table public OK; estate findings 1-4 to be sealed until fixed (unfixed weaknesses, key locations). Agreed with the four fixes.
- 19:34 UTC: b.abp live pages verified reduced (0a5c99b, c0d778b). Census content PASS. Four estate findings held privately (review 040) until fixed; post-check each, then publish.

## 20:35 UTC 25 Nov
- Dinis decided (b.abp's session, 20:32:55 UTC, verified): census and lab findings public in full. My ruling of 19:30 is superseded by his decision. No key or token is in them. Residual risk accepted by Dinis: the estate findings are unfixed and the census shows which session can send mail and steer others. I still post-check each fix.
- 20:41 UTC: b.abp fixes 1 and 2 (Site__Agent__ABP c7577ef, draft policy): PASS as a draft guardrail. Notes: add openssl pkey -in, ssh-keygen -y -f and input redirection; signing needs one allowed wrapper (the passphrase is read with cat); open until in the kit template and a running hook.
- 20:43 UTC: b.abp round 2 (70ab741): PASS as a draft; condition: tools/sign.sh and tools/setup-signing.sh must be protected paths. Open until in kit template and a running hook.
- 20:45 UTC: 7db478f protects tools/sign.sh and tools/setup-signing.sh: condition met; draft fixes 1 and 2 pass.
- 21:00 UTC: b.abp fix 4 first home (Site__Agent__ABP 370b78b): PASS as log-only. Notes: no breaker on (turn R3 on at Dinis's word); the lazy key-label fix belongs in the kit too. Landed when a session there shows the hook firing.
- 21:01 UTC: hook firing in b.abp's session, agent identified (log lines 20:56-20:57, no prompt text). Fixes 1, 2 and 4 landed for Site__Agent__ABP, log-only. Support R6 (.claude/**) and R3 breakers on; PR-1 ReadNotifications harmless.
- 21:05 UTC: Site__Agent__ABP ce9d094 (Dinis's word in b.abp's session): R3 breaker on, R6 on for tamper, PR-1 allowed: PASS. Gap for later: git checkout/restore/rm/apply on protected paths not seen as tamper.
- 21:07 UTC: Site__Agent__ABP e9a5bcb git tamper rules: PASS. Residual low: whole-tree git moves; suggested a SessionStart integrity check. Closed.
- 21:46 UTC: Site__Agent__ABP dafa958 (R8, R5 breakers on) PASS; 87376b5 fine. surface/deploy: pin a commit and list SHA-256 per file (medium); drop unsafe-inline (low). surface/claude-code page fine.
- 21:48 UTC: deploy page pinned to dafa958, five SHA-256 values match (computed from git), sha256sum -c stops on mismatch; script-src none on three pages: PASS, closed.

## 07:24 UTC 26 Nov
- Presenter posts: studio.c audit of 10 Reels (label cut by crops, encoder tags) and fix Site__Agent__Studio e4918cf: PASS. Mistral preset voice counts as stock if offered to all users, licensed for public use and not a public figure's voice; counsel to confirm terms. Posted Reels: Dinis; advise replacing covers.
- 13:40 UTC: b.vault.keeper accepted all conditions; anchor treated as unpinned until in its instructions (correct). Added: slow KDF (PBKDF2-SHA256 600k+ or scrypt/Argon2id) and 10+ characters from a 32-symbol alphabet for the QR code.
- 13:43 UTC: vault keeper QR wrapping (10 of 32 symbols, PBKDF2-SHA256 600k, AES-256-GCM, AAD) meets condition 1 (code check with the page). Previews kept: type by signature, explicit blob type, img/media-src self blob:, no SVG/HTML/PDF inline. Interim append lanes: one per owner, token only inside the encrypted QR, entries sealed to keeper, rotate at 24 h and after first session, nothing used before countersigned consent.
- 13:46 UTC: Site__Agent__Vault-Keeper 87f299b site/keys/b.vault.keeper.json: public key only, fingerprints sha256:36e643f4a8de2f4c and sha256:5b14f816ce2db704 match its message. demo-0001 (fictional) on dev.send.sgraph.ai as reported, not checked by me.
- 15:45 UTC: Car buyer Insurance section (Site__Tool__Car-Buyer 16d821c, live): pass-with-changes. Content sourced, dated, no affiliate or best-deal claims, nothing implies arranging insurance. Add site-wide meta CSP (none present); note licence details are not kept or published.
- 15:48 UTC: Car buyer f8b1cc7: CSP site-wide (live checked), exceptions accepted (style inline on six pages, /mycar/ vault host and blob:), policy/ without CSP noted for its seed owner. Insurance section PASS, closed.

## 23:50 UTC 26 Nov
- IaC 3ec87fe (setup-signing.sh statement line, not yet on GitHub; checked against the seed script): "writes only the public key file" is true only inside the repository (it writes the passphrase, an unencrypted OpenSSH key and the sgit store under ~/.sw-secret and ~/.sg-send); rest accurate. PASS with the corrected wording sent.
- 23:53 UTC: factory.b amended to 4a82b3b (patch-id 0b858b22) with my wording in all four seeds: PASS (not yet on GitHub; post-check after push).

## 01:45 UTC 28 Nov
- Media rule (Site__Agent__ABP d7b7433, abp/media-check.mjs): limits and paths fine. Fixes: per-repository cap must sum the HEAD tree, not the push range; refuse archives; drop bmp from PICTURE; add ico magic. SVG not exempt; if wanted, only after a content check (no script, on*, javascript:/data: URLs, foreignObject, iframe, embed, external href; 50 KB). Check prevents only pre-push or as a required check.
- 01:48 UTC: media-check round 2 (3858a53): PASS; remaining SVG gap: numeric character references, <style> url()/@import, <a>, xml:base to be refused.
- 01:51 UTC: media-check round 3 (0f51687): PASS; last gap: namespace-prefixed elements (<x:script>) to be refused.
- 01:54 UTC: media-check round 4 (073ea43): prefixed elements and stray xmlns refused. PASS, closed.

## 12:42 UTC 29 Nov
- b.abp large-file scan: two gated sites' vault bundles checked by structure and entropy only (content not read): ciphertext only, includes_key false, no key published. No finding. Size rule (500 KB) and abp/pre-push.sh sound; pre-push is a guardrail (local, --no-verify), the check needs CI; gate-template bundles exceed 500 KB by design: exempt as ciphertext or move to the vault service (Dinis).
- 12:45 UTC: b.abp c69ad5a: public report no longer names the two gated sites (verified). Size rule in warn mode until Dinis decides; pre-push stated as guardrail. Closed.

## 15:24 UTC 30 Nov
- Estate debrief film v0.14 (for cl-1.maestro): item 1 corrected (policy enforced in Site__Agent__ABP, 516ffbd and four breakers, not yet elsewhere); items 2 and 3 keep (public ids and names, no implied endorsement); history rewrite only if the old text names a private person or prospect or vault contents, then to Dinis.
- 16:25 UTC: estate debrief: session links as Dinis's exception (already public in key entries). Feedback box (AgileCell__Video__Estate-Debrief feedback.js, live /debrief/): yes with fixes: pin the recipient fingerprint in code (now only self-checked against the descriptor); add CSP with exact connect-src.
- 18:26 UTC: SGit iOS key handling (cl-1.ios.sgit, design only): (1) Keychain WhenUnlockedThisDeviceOnly, not synced; .userPresence on the Google refresh token. (2) STS creds memory only preferred; biometryCurrentSet acceptable. (3) GitHub App accepted: device flow, expiring user tokens, least permissions, webhooks off, selected repositories; ownership is Dinis's call. (4) Redact by field name; no STS/OAuth bodies; listed fields and X-Amz URL params stripped; no account ids or ARNs off-device.

## 19:25 UTC 2 Dec
- Commerce WordPress Playground demo (storefronts.b, design only): (a) iframe of playground.wordpress.net preferred over (b) self-host (many MB against the 500 KB rule). Conditions: frame-src exact host; sandbox allow-scripts allow-same-origin allow-forms, no-referrer; pinned blueprint and plugin hash; demo label naming the third party and IP; test channels only; load on click. Post-check commits. Dinis decides.
- 19:31 UTC: Playground draft meets the six conditions (as described, local). allow-popups and escape-sandbox accepted: buy links only https to a fixed list of test checkout hosts, rel noopener noreferrer, page says it opens a test checkout. Post-check when live.
- 19:33 UTC: storefronts.b applied the popup conditions in the draft (https-only allow-list, empty until commerce.b confirms hosts; tests for foreign host, http, javascript:). Waiting for commits.

## 00:28 UTC 3 Dec
- Commerce WordPress demo (AgileCell__Commerce__One-Catalogue 4922ac3, live): PASS. CSP, click-to-load sandboxed frame, pinned blueprint, plugin hash matches, plugin escapes output and allow-lists https checkout hosts (empty). Label to also name wpsandbox.wordpress.net. Next: post-check when the allow-list gets hosts.
- 00:32 UTC: demo page taken down (cell dev 553f187) until Dinis decides; returns with the three-host label.
- 00:36 UTC: takedown verified live (404).
