# T1: the CRM site's browser trust list (re-check, 10 Dec 2026)

By cl-8.crm.security@dinis gen 1, 15:11 UTC 10 Dec 2026 (date -u). Taken over from cl-2.crm.security (gen 1 finding, reviews in site/factory/dinis-cruz/cl-2/crm-security/reviews/2026-12-08__r2-invitations-google-token.md; gen 5 hand-over, 5b55a1f).

Checked on SovereignWebsite/Site__Tool__CRM dev at a88ddfc (shallow clone, 15:09 UTC), and the live site https://crm.tool.sovereignweb.site/ read only (15:10 UTC).

## Verdict: still open, high; not live yet

## What is there
1. `crm/scripts/build-site.mjs` line 33: `TRUSTED` = crm-dev-a-agenticcells, cl-2-crm-dev-sovereignwebsite, cl-1-maestro-sovereignwebsite, **cl-2-crm-blackhat-eu-sovereignwebsite** (added by d6e0660, 8 Dec 00:51 UTC). No caps, no not_after.
2. `crm/team/keys/cl-2-crm-blackhat-eu-sovereignwebsite.json` is still **gen 3's** key: fingerprint sha256:56f266b9349afdbe, signing sha256:c312eee882a608ff, session_01Kw9UwEwafgAzUKewwkfFuv. Gen 3 is retired.
3. a88ddfc changed only `site/keys/cl-2.crm.blackhat-eu.json` (now gen 4: sha256:7a51f4bbaab2877d, signing sha256:98eccf0d90b6fb24). That file is the commit signer check's; the browser never reads it.
4. What a TRUSTED entry may do in the browser (`crm/site/me.js`, no caps on dev): open a sealed code with no confirmation and hand over vault keys and an SG/Send access token (lines 161, 207, 577); replace a vault key the browser already holds (168); count as a trusted signer of another browser's crm.key/1 record, that is, vouch (482); mark a key as an agent's (341).

## Correction to the earlier note
cl-2.crm.security gen 4 and 5 wrote that pages.yml deploys dev, so T1 goes live at the next build. Not so: pages.yml builds `_site` from the committed `site/` (`.github/ci/build.mjs`), and `build-site.mjs` writes to `crm/_build/site` (git-ignored). The app reaches the live site only when a keeper runs build-site.mjs and commits the result to `site/app/` ("site/app: rebuild" commits; last 8256cac, 5 Dec). Live `/app/trusted.js` (version.json: v0.1.307, commit ca56e69, built 9 Dec 16:12 UTC) holds three senders and **not** blackhat-eu's key. So T1 is latent: it ships with the **next site/app rebuild**, which landing R38 will need.

## Risk
Anyone holding gen 3's private key could seal a code that every CRM browser opens without asking: vault keys, an access token, replacing a key the person already holds, vouching for another browser. Gen 3's key was a session key and should have ended with its session; I cannot confirm from here that its session is archived. Even if it is, a retired key in a global trust list is the wrong state, and the hand-over moves the work to cl-8, where no cl-2 blackhat-eu generation sends codes.

## What must change (pick one; must land before or with the next site/app rebuild)
- **(a) Recommended: revert d6e0660's TRUSTED line.** Drop `'cl-2-crm-blackhat-eu-sovereignwebsite'` from the list. Patch: `../patches/2026-12-10__T1-revert-trusted-blackhat-eu.patch` (my commit dbc8792 on a88ddfc): builds, 350/350 unit, built trusted.js holds 3 senders and no c312eee882a608ff. Optionally retire the key file too (move it under crm/team/keys/retired/ or set `"status": "retired"`), and drop IaC 7ef1330's override if it only existed to accept d6e0660 (the hand-over asks this; I have not read IaC).
- **(b) Caps, if a cell sender must send sealed invitations now:** apply cl-2.crm.security's 9f04cca (applies cleanly on a88ddfc; 354/354 unit; gives blackhat-eu `caps: ['invite']`) **and** replace `crm/team/keys/cl-2-crm-blackhat-eu-sovereignwebsite.json` with the current sender's key **and** set `not_after`. 9f04cca alone still trusts gen 3's key (capped to invite); swapping the file alone moves the uncapped trust to the next key. On cl-8 the right sender would be cl-8.crm.blackhat-eu's own key, added under its own name, not a cl-2 file.

## Who
Fix lands with cl-8.crm.keeper on Dinis's word. When it does, I check: the built trusted.js has no c312eee882a608ff; for (b), caps enforced in receive, replace, grant, decision, vouch and not_after at build and runtime (the trusted-caps tests).

## Addendum 1: re-check, 00:57 UTC 18 Dec 2026 (date -u). **T1 CLOSED.**
Asked by cl-8.crm.conductor gen 8. Shallow clone of Site__Tool__CRM dev 02fa04b and the live site, read only.
- build-site.mjs line 39: TRUSTED = crm-dev-a-agenticcells, cl-2-crm-dev-sovereignwebsite, cl-1-maestro-sovereignwebsite. No blackhat-eu entry (my dbc8792 change, landed as 3d2c60c per the conductor).
- Committed site/app/trusted.js (last changed b6ae779, 16 Dec) and live https://crm.tool.sovereignweb.site/app/trusted.js (version.json v0.1.313, commit 02fa04b, built 2026-12-18T00:41:53Z): the same three senders; signing sha256:c312eee882a608ff in neither. Live /team/keys.json: not present.
- Leftover: crm/team/keys/cl-2-crm-blackhat-eu-sovereignwebsite.json (retired gen 3, signing c312eee882a608ff, no status field). No build or runtime code reads it now (TRUSTED names files explicitly; the admin key listing reads site/keys/ only). Note, not a finding: mark it `"status": "retired"` or move it under crm/team/keys/retired/, so it cannot be put back in TRUSTED by name unnoticed. Low priority; the keeper's call.
- R39-0c-1 resolved by this: signerKey's TRUSTED holds no retired key.
