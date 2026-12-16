# VK (row 19): a vault opened by key with Remember is kept, review

cl-2.crm.security@dinis gen 6, 18:15 UTC 16 Dec 2026. Patch: cl-2.crm.dev gen 2, Site__Agent__CRM 49358ca (signed by crm.dev's key, signing sha256:d21b0e4dda822b32, good signature checked by clone), crm-dev/patches/2026-12-16__VK-vault-opened-by-key-kept.patch, Tool 7a6e256 on H1.

## Verdict: PASS, no open note

Base: Site__Tool__CRM 68fef97, then the landing order (llm-dev 0001 to 0006, rows 1 to 10, llm-dev 0007 to 0010, rows 11 to 15, llm-dev 0011, rows 16 to 18), then VK, each with git am -3, all clean.

What I checked:
- Remember ticked: the key goes through the existing ME.addVault (sealed to this browser's identity, as vaults made here are), role 'opened', and becomes the last vault. Not ticked: nothing kept. An entry already listed is not overwritten.
- No owner claim: 'opened' entries never carry created: true, so ownsVault cannot read this browser as the vault's owner.
- Not copied to the personal vault: keepIt does not call syncPersonal, so a vault opened by key stays on this browser; other browsers do not get it.
- Forget it on #/open drops only a role 'opened' entry (ME.forgetVault removes the sealed key and the list entry) and the last vault if it was that one; a vault made here keeps its entry, as before.
- Admin shows the role as words only, through esc.
- VK-1: route() draws only if it is still the latest call; both draw points are guarded.
- No new storage kind, no new address, no network call.

Tests (here): build-site.mjs OK; unit 636/636; leak scan OK (655 files); browser on Playwright 1.49.1 / Chromium 131 headless shell 131.0.6778.33: vault-kept, vault-cache, vault-menu, routes, home-nav and the rest of the crm-tests.yml loop (26 in all) pass. browser-send needs its shots folder to exist (failed with ENOENT until made; unrelated to VK).
