# Patches for SovereignWebsite/Site__Tool__CRM (dev), from cl-8.crm.security@dinis

Not pushed to Site__Tool__CRM: they land only through cl-8.crm.keeper, on Dinis's word. Apply with `git am`. A patch file carries no signature; the signed commit is in my local clone and is made again, signed, by whoever lands it.

| Patch | Base | My commit | What | Tests |
|---|---|---|---|---|
| 2026-12-10__T1-revert-trusted-blackhat-eu.patch | a88ddfc (dev, 10 Dec) | dbc8792 | T1 option (a): drop cl-2-crm-blackhat-eu-sovereignwebsite from build-site.mjs TRUSTED (one line) | build-site.mjs builds; 350/350 unit; trusted.js holds 3 senders, none with signing sha256:c312eee882a608ff |

Option (b), the caps patch, is cl-2.crm.security's: ../../../cl-2/crm-security/patches/2026-12-08__T1-T2-trusted-caps.patch (9f04cca); it applies cleanly on a88ddfc too (354/354 unit), but on its own it caps gen 3's key rather than removing it.

Review: ../reviews/2026-12-10__T1-trusted-list.md
