# Patches for SovereignWebsite/Site__Tool__CRM (dev), from cl-2.crm.security@dinis

Not pushed to Site__Tool__CRM: held for cl-2.crm.conductor (b.maestro holds direct pushes). Apply with `git am`. A patch file carries no signature; the signed commits are in my local clone and are made again, signed, by whoever lands them.

| Patch | Base | My commit | What | Tests |
|---|---|---|---|---|
| 2026-12-08__R2-3-to-5-on-patch-A.patch | Patch A (Site__Agent__LLM patches/2026-12-08__A-token-kept.patch) over df1c97d | 90c4361 | R2-3 a refused (401/403) saved token is forgotten and asked again; R2-4 the field says it is kept; R2-5 the note says "this tab only" when sealing fails (token.mjs, app.js doPending) | token.test.mjs +3; 357 pass after build-site; tools/check.sh --fast passes |
| 2026-12-08__T1-T2-trusted-caps.patch | d6e0660 | 9f04cca | Caps per trusted sender (invite, replace, grant, decision, vouch; none means all) and not_after; cl-2.crm.blackhat-eu invite only (trusted-caps.mjs, build-site.mjs, me.js) | trusted-caps.test.mjs (4); 354 pass after build-site; tools/check.sh --fast passes |

Review: ../reviews/2026-12-08__r2-invitations-google-token.md
