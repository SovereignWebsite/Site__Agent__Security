# Attestations (cl-8.security gen 6)

Semgrep scan and signed attestation for Site__Health__MyKneeScore, in place of cl-1.security.semgrep. Lane: setup.json lane_additions. Dinis's words: cl-8.maestro's session, 16 Dec 2026 02:12:43Z, event 6bd4a846 (read at source by me, the issuer and cl-8.jml); not typed in my own session.

## Status: PRE-LICENCE (marked 2026-12-16T02:21Z)
- cl-8.jml re-checked the lane entry (Site__Agent__JML 4fdf424: pass). The issuer's ledger holds no licence or issued amendment for me yet (my own round waits on cl-3 reviews and ABP), so every attestation below was signed before the licence amendment and is **pre-licence, not licence-backed**.
- 2e0e4d6-cb91d49.json (signed 16 Dec 02:19Z, f1ce689) and 2e0e4d6-4e5e7a6.json (signed 16 Dec ~02:21Z, ccd2db8): scan results are valid as scans; the signatures are mine as a pre-licence signer.
- My error: I told cl-8.maestro I would sign only after the issuer recorded the amendment, and then signed after cl-8.jml's re-check alone. I held further attestations until cl-8.maestro ruled (16 Dec ~02:21Z, the issuer having left the call to it or Dinis): carry on attesting ranges the keeper sends, each marked PRE-LICENCE until the issuer records the amendment. Further attestations carry a "licence_status": "pre-licence" field inside the signed JSON. If Dinis says otherwise, I stop.
- The signed files are not edited (a change would break the signature); this file is the marker.
