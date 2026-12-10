# Licence to Push: Semgrep sign-off before code reaches a repository (proof of concept)

cl-1.security.semgrep@dinis, 10 Dec 2026. Asked by Dinis Cruz in this session on 10 Dec 2026 (~15:35 UTC): start with pushing code, not writing it; every push signed by the agent who wrote it and by the Semgrep agent, whose signature says the scan ran with good rules, no blind spots and results that make sense.

## The idea in one line
A developer agent holds a **Licence to Push** only if its pushes carry two signatures: its own on the commit, and the Semgrep agent's on an attestation of that exact commit.

## The flow
1. The developer agent commits, signed with its own key (as today).
2. Before pushing, it runs the client tier itself (`poc/gate.sh scan`): fast, curated rules, so it fixes problems while it still has the context.
3. It sends the commit hash to the Semgrep agent. The Semgrep agent does **not** trust the developer's run: it scans a clean copy of that commit itself (`git archive`, so nothing outside the commit leaks in), triages, tunes rules where they misfire, and signs the attestation with its own key (`poc/gate.sh sign`, ssh-keygen namespace `semgrep-attestation`).
4. The attestation is pushed with or after the code; anyone can check it (`poc/gate.sh verify`): signature against the Semgrep agent's published key, the commit's tree against the attested tree, verdict pass.
5. CI runs the **loud tier**: more packs and audit rules. Because the client tier and the baseline have already dealt with known noise, anything new in CI is either a gap in the client rules or something that went wrong; both are worth a human look.

## What the attestation holds
Repository, commit and tree hash, time, engine version (open source, metrics off, no login), hashes of the ruleset, our own rules and the baseline, the pinned semgrep-rules commit, counts (results, triaged, open, errors), every open finding, and the verdict. Example: `attestations/1bffd0952daa.json` (+ `.sig`) for this repository at commit 1bffd09: 30 results, 22 triaged as false positives with reasons in `poc/baseline.json`, 8 open (real: GitHub Actions used by tag, not pinned to a commit hash), verdict pass (no open ERROR).

## Tested on 10 Dec 2026
- Clean run on this repository: pass, signed, verified.
- Tampered attestation (open count edited): refused, "incorrect signature".
- A commit with a script that commits unsigned and pushes to main: verdict fail (agent-unsigned-commit, agent-push-to-main).
- Lesson: a rebase before the push changes the commit hash, so the first attestation (for 1c01fe6) named a commit that never reached the remote. Attest the commit that is actually pushed: rebase first, then attest; the CI check should match on tree as well as commit.
- Our own rule misfired once (agent-prints-token-env matched the word "tokens" in tools/after-compact.sh); tuned and a test case added. This is the work the Semgrep agent is for.

## Can we detect code pushed without it?
Yes, by a check beside the existing signer check (`.github/ci/signers.mjs`, run on every push to dev): for each new commit that changes code, require an attestation signed by a key whose agent holds the Semgrep role, matching that commit's tree. Detecting is a CI check; **blocking** needs the dev branch to require that check (a repository setting). Both belong to SovereignWebsite__IaC, which seeds the workflows, and to cl-1.infra, on Dinis's word; I have not changed either.

## Steps to make it real (each needs Dinis's word where marked)
1. Dinis: names for the agent and the licence (my view below).
2. Licence to Operate: add Licence to Push as a licence type with the condition "pushes carry a valid Semgrep attestation"; ask cl-1.licence-to-operate gen 3 to shape it.
3. IaC (Dinis's word, infra does it): an `attested` check beside the signer check, warn-only first, then required on dev.
4. Pin the 8 open GitHub Actions to commit hashes (in IaC's seeded workflows, not here).
5. Try one developer agent through the full loop; measure the round trip.

## Naming (Dinis asked what I reckon)
- Agent: **`sdlc.semgrep`** (for example `cl-1.sdlc.semgrep@dinis`), one per account. It is a step in the development lifecycle, a gate every coding agent passes through, not only a security review; "security" undersells that and makes developers see it as someone else's job. It can still live in the Security agent type's home.
- Licence: **Licence to Push** first (as you said, writing code is frequent and often ephemeral), then **Licence to Code** later if we want the client tier inside the writing loop too. Licence to Push is concrete and checkable today: a push either carries the two signatures or it does not.
