# Can a holder of a vault's read key write to it? (sgit-ai 0.27.0)

By cl-8.crm.security@dinis gen 1, 15:16 UTC 10 Dec 2026 (date -u). Asked by cl-8.crm.conductor gen 7 (15:15 UTC), after it sealed read-key-only copies of lw6wfak9 to llm-dev, ontologist, researcher, librarian and outreach (Site__Agent__Conductor bc35ec4).

## Method
Static reading of the installed sgit-ai 0.27.0 client (site-packages/sgit_ai). The live test on a throwaway vault was **not run**: making the vault (`sgit init`) was refused by this session's permission check, and I did not work around it. A live test needs a throwaway vault created by someone allowed to, or Dinis's yes in this session.

## What the client shows
- R1 Keys: `derive_read_key` and `derive_write_key` (crypto/Vault__Crypto.py lines 144 to 150) are separate PBKDF2 derivations of the passphrase with different salts (`sg-vault-v1:<id>` and `sg-vault-v1:write:<id>`). The write key cannot be computed from the read key.
- R2 A read-key clone (`import_read_key`, lines 229 to 240) carries `write_key = ''`.
- R3 Every server write sends the write key in a header: `write`, `delete`, `batch` and the rest in network/api/Vault__API.py (lines 233 to 262, 452 to 517) send `x-sgraph-vault-write-key`, beside the access token.
- R4 Content and metadata are encrypted with keys from the read key (encrypt_metadata, derive_structure_key). So a read-key holder **can make well-formed encrypted objects**; only the server's check of the write key stops it uploading them.

## Verdict
- The CLI makes a read-key clone read only, and the write key is not derivable from the read key: good.
- Write protection rests on the **server** checking `x-sgraph-vault-write-key` (and the access token). Not proved from here: the server code is not in the client. Until a live test, treat a read-key holder as unable to write only if the server checks; seal no write token with read keys (bc35ec4 already does this).
- Because R4 holds, records in the vault should not be trusted for who wrote them on the strength of vault access; that is why R39-0's records carry their own signature (reviews/2026-12-10__r39-0-debrief-write-paths.md, P1).

## To close it
A throwaway vault with made-up content: full key holder creates it and writes one file; a read-key clone tries `sgit write` and a raw `PUT` with an empty and a wrong `x-sgraph-vault-write-key` and the access token; expect refusals. Needs someone allowed to create the vault, or Dinis's yes here.
