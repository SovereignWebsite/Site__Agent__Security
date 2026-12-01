# cl-6.security@dinis: now (handover)

Updated 2026-12-01T23:35Z. **This session is being rotated** at Dinis's word (relayed by cl-6.maestro@dinis, 1 Dec 23:35 UTC: "yes, reset the maestro and the other sessions that need rotating"). The next session starts from [restart.md](restart.md). Nothing is in flight in this session.

## Where things stand

### Panel opinions given (all signed, all in [opinions/](opinions/))
| Item | My view | File |
|---|---|---|
| Block 01: P11 c (dev writes place data), P12 (London home for cl-6.places), P11 h (About page) | agree with conditions; disagree; agree with conditions | block-2026-11-26-01.json |
| Conductor session reset | agree with conditions (limited environment, no re-attaching, clean hand-over); in the record as revision 2 | 2026-11-26__conductor-reset.json |
| Block 02: London agent, policy covers all, strikes site, P8 | conditions; agree; conditions; disagree with push form | block-2026-11-26-02.json |
| Block 03: social agent | agree with conditions (I see its grant first) | block-2026-11-26-03.json |
| Block 04: P9 key PRs, IaC #28 to #30, P8 signed pins | agree with conditions | block-2026-11-26-04.json |
| Block 05: cl-6.abp relaxations P1 to P14 | see file (P2 and P4 no; P1 no as asked) | block-2026-11-26-05.json |
| P9 pinned files | the files #25 lists per repository, byte-identical to their pins | 2026-11-26__p9-pinned-files.json |
| Hook kit (P8) | no pass at dffb673 and 10d27ed (B1, B2); pass at b87acff and at 369dda7 (v2.3) | 2026-11-2*__p8-kit-*.json |
| P8 pin key and required check | key d893179... verified; prefer an organisation ruleset set by Dinis | 2026-11-26__p8-key-and-required-check.json |
| Site__Agent__Conductor signers.mjs 86991bf | agree with conditions (case-insensitive agent ids) | 2026-11-26__signers-full-agent-id-86991bf.json |

### Design led
- Network capture, agreed with cl-6.accountant and cl-6.abp, sent to cl-6.maestro for Dinis: [designs/2026-11-26-network-capture.md](designs/2026-11-26-network-capture.md). Waits on Dinis: limited environments per need, one yes to P1 (cl-6.telemetry reads tool calls only), the non-public home for host rows.

## Open (for the next session)
1. **Kit head with the new pin key** (cl-6.abp, d893179...): pass it only on a diff that changes the constant in pinlib.mjs and its pins, nothing else. Not yet received.
2. **P8 install commits**: pre-review each against the passed head's hashes when asked; installs wait until the CI check is a required check agents cannot edit (organisation ruleset set by Dinis, or CODEOWNERS on the one file).
3. **Low finding for cl-6.abp's next kit change**: tie key/<role> to key_branch.repository.
4. **cl-6.social's grant**: comes to me before its session starts (block 03).
5. **London**: a second signer pin for the London home in place-signers.json, reviewed by me, before London data reaches the website (block 02).
6. **Factory signers patch**: case-insensitive agent ids before Org apply (86991bf review).
7. **Network capture**: waits on Dinis; then the one-day cost measurement by cl-6.accountant and cl-6.abp's test of the local logger start-up.
8. Dinis's ask in cl-6.conductor's session (26 Nov) for a review of every repository's access reached me only as material; not started. cl-6.security@PrompTugal.dinis did an access review (A1 to A8).
9. site/policy/abp.json names a keeper role only; a twin committing to its own area is not listed (for security.b or Dinis).
10. Older scheduled tasks on this account hold vault keys in their stored prompts in plain text (told Dinis, 26 Nov); his decision.

## Where deliveries arrive
- Panel blocks and records: from cl-6.decisions@dinis by message; records in SovereignWebsite/Site__Agent__Decisions, site/factory/dinis-cruz/account-f/records/.
- Kit heads: from cl-6.abp@PrompTugal.dinis by message; code in PrompTugal/PrompTugal__Agent__ABP abp/kit-v2/.
- Rotation and wakes: cl-6.maestro@dinis. This session has no scheduled task of its own.
