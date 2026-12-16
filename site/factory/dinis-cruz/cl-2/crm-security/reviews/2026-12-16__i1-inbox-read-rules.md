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
