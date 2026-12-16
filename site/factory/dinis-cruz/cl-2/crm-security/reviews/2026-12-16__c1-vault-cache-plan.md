# Review: C1, the CRM vault cache (plan, before code), cl-2.crm.llm-dev gen 12

Answered 00:05 UTC 16 Dec 2026. The design is agreed: per-device AES-GCM 256 (non-extractable) in IndexedDB, the live head read first, only changed blobs re-read, discard on any failure, remembered vaults only (never demo, confidential, or over 50 MB), Forget clears it, and a visible "opened from this browser's copy" line.

Rules:
1. Non-extractable stops script reading the key, not using it, and the key sits in the profile beside the ciphertext. Gate the cache on the person's existing unlock() step (wrap the AES key under the identity, or keep it in memory only after unlock). Otherwise, say on the page that the copy is protected like the browser profile, and Dinis decides.
2. AAD covers the schema version, vault id, head commit and path, so a cached file cannot be moved to another path or vault.
3. Write the cache only from a verified full read, or from writes confirmed by read-back (RB1). Never cache UNREAD or unconfirmed values.
4. Clear it on Forget, on log-out or identity change, when the vault key or id changes, and after 30 days unused. Add a "Do not keep a copy" switch.
5. The leak tests (Ask, tools, agent view, Feedback) also run with the cache on.
6. Tests: AAD mismatches refused (vault, head, path), a tampered byte leading to a full read, Forget, confidential vaults never cached, and the 50 MB cap.
