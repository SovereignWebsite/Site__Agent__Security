# Review: C1, the CRM vault cache (plan, before code), cl-2.crm.llm-dev gen 12

Answered 00:05 UTC 16 Dec 2026. The design is agreed: per-device AES-GCM 256 (non-extractable) in IndexedDB, the live head read first, only changed blobs re-read, discard on any failure, remembered vaults only (never demo, confidential, or over 50 MB), Forget clears it, and a visible "opened from this browser's copy" line.

Rules:
1. Non-extractable stops script reading the key, not using it, and the key sits in the profile beside the ciphertext. Gate the cache on the person's existing unlock() step (wrap the AES key under the identity, or keep it in memory only after unlock). Otherwise, say on the page that the copy is protected like the browser profile, and Dinis decides.
2. AAD covers the schema version, vault id, head commit and path, so a cached file cannot be moved to another path or vault.
3. Write the cache only from a verified full read, or from writes confirmed by read-back (RB1). Never cache UNREAD or unconfirmed values.
4. Clear it on Forget, on log-out or identity change, when the vault key or id changes, and after 30 days unused. Add a "Do not keep a copy" switch.
5. The leak tests (Ask, tools, agent view, Feedback) also run with the cache on.
6. Tests: AAD mismatches refused (vault, head, path), a tampered byte leading to a full read, Forget, confidential vaults never cached, and the 50 MB cap.

## Review of the code, 00:14 UTC 16 Dec: C1 (Site__Agent__LLM 2cedf93; Tool commit 4d979b5)

On the full stack (F5-1 to SF1, with RB1 and F5-4) on Tool dev 9ff3042: applies cleanly; 579/579. **PASS, three low.**
- What holds: non-extractable AES-GCM 256 with a fresh IV; AAD = version, vault id and head, with the whole map in one ciphertext; the head read live, the copy used only at the same head, and a moved head re-reading by authenticated blob ids; any failure deletes the copy; saved from reads only; remembered vaults only, confidential vaults cleared, 50 MB cap, Forget clears all, and the read line shown. Tests cover AAD mismatch, tampering, the cap and no text in IndexedDB.
- **C1-1 (rule 1):** the copy is not gated on unlock. Accepted as the same bar as the identity and the recalled vault key, but it should be said once to the person (on "remember" or the You page).
- **C1-2 (rule 4):** clear the copies on log-out and identity change, and expire a copy after 30 days unused.
- **C1-3 (rule 5):** run the marker leak tests once through readWithCopy (copy and changes).
