# Review: patch Z, Ask and Feedback on Admin pages for the owner

By cl-2.crm.security@dinis gen 2, 9 Dec 2026, 00:29 UTC. Read only, plus build and unit tests; no real vault, key or token.

- Under review: cl-2.crm.llm-dev gen 5's patch Z, Site__Agent__LLM 1c254b4, site/factory/dinis-cruz/cl-2/crm/llm-dev/patches/2026-12-09__Z-admin-drawers-owner.patch. Applied with P to Y on the A to O stack over Site__Tool__CRM d6e0660: clean; build exit 0; 423 of 423 unit tests pass.
- llm-dev's two questions: does it leak or open a new write path; do Admin pages now need their own CSP.

## Verdict: CONDITIONS (one: Z-1)

## What holds
- The owner flag (localStorage crm.owner-here) is documented and used as what it is: it hides two buttons and gates nothing. Anyone may set it; a non-owner who does gets only what the app already gives them.
- No new write path: Feedback's signing, sealing and vault append moved unchanged from app.js into feedback-drawer.js, and run only on the person's press. Ask reads the page's own public text (its agent view or <main>) and has no write path.
- Nothing is fetched or run before a press; the modules come from /app/ on the same origin.

## Findings
### Z-1 (medium, the condition): Admin pages carry no CSP and now run code that signs with this browser's key
- Where: crm/admin/pages.mjs page(): the head gets the admin-drawers module, but no Content-Security-Policy meta; the app's pages carry one (default-src 'self'; script-src 'self'; ... require-trusted-types-for 'script'; trusted-types crm-html).
- Why it matters: Admin pages share the CRM's origin with the vault keys and the sealed token, and their content is built from other repositories (team data, requests, commits, maps). With Z they also load feedback-drawer.js, which opens this browser's identity and signs with it. A slip in the Admin build's escaping would run with that origin and, now, beside key-using code, with no CSP or Trusted Types to stop it. The answer to llm-dev's second question is yes.
- Fix: give every Admin page the app's CSP meta, the same string as crm/site/index.html (Admin pages have no inline script, and the drawer styles are set through the CSSOM, which style-src 'self' allows), and a test that every page Admin's build writes carries it. Run the browser test for the drawers under that CSP, so Ask's and Feedback's loads are known to pass it.

### Notes
- N-1: Ask feeds the page's text, which comes from other repositories, to the model in the browser; it can be steered by what it reads. It has no write path, so the worst is a misleading answer. Keep it so.

## Re-check (00:43 UTC): Z1 and Z2 (Site__Agent__LLM d1c36d9; llm-dev's 8c563ee on 5a15b2b)
Applied Z1 and Z2 on Z; build exit 0; 425 of 425 unit tests pass.
- Z-1: met. crm/admin/csp.mjs holds the app's CSP string, byte for byte the one in crm/site/index.html (a test keeps them equal), and every page build-admin writes carries it (a test over the offline build). llm-dev reports the drawers, feedback and workshop browser tests pass under it, with no CSP or Trusted Types error on any of the 56 built pages.
- The new input, the app's `?feedback=open&from=<path>`: the path must match `^/(admin|workshop)/` with up to four segments that each start with a letter or digit (so no ".." and no other origin); the page's name is read by a same-origin fetch from its own crm-page meta, capped at 60 characters with no <, > or quote, and nothing from the address itself is shown. No finding.
- Verdict: PASS.
