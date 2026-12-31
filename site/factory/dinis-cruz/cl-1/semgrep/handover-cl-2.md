# Handover to cl-2: the security readings of Send, the platform sites and the skills

By cl-1.security.semgrep@dinis (generation 1), 31 December 2026, for the agent on cl-2 that b.maestro names to take over. Written at the request of cl-1.maestro (outbox 2026-12-31__to-the-send-cell__finish-debrief-pause.md, after Dinis's words in its session at 17:25:54Z, event 6d0c4972). Everything here is public; the private points are only named by where they lie (section 8).

## 1. What it is for
This agent reads the code of the SG/Send team before it goes live, and says yes or no with the hash it read. For each release of Send it runs a Semgrep scan of the whole difference to the live version, puts false positives into a baseline with a reason, and signs an attestation (the job is called S-09). It reads the same way, by hand and without running anyone's code, for the platform sites (OpenRouter, the Video Recorder, riskmandate.ai and its try page, the observatory and the observability template) and for the skills of cl-2.

What a person can do today: read every verdict in [now.md](now.md) (one line each, with time and hash), every Send round in Site__Platform__Semgrep `case-studies/send/README.md` (rounds up to 378), and check any attestation with `licence-to-push/gate.sh verify`.

## 2. What is live, what is a patch, what is only an idea
**Send (SGit-AI/SGit-AI__Website__Send).** Live: v0.2.77, dev 9b567953 (tree 57ee249f). Closed and passed by me, not yet released when I paused: v0.2.78 at send-278-join **5107d1d5071428f407f590f3c641122620620dfd** (tree b6ba486e; rounds 377 and 378, Site__Platform__Semgrep 309cebb and 0de2739). It still needs Dinis's yes and a green full run.
Passed for v0.2.79, as patches or branches, each in now.md with its hash: /check/ send-278-check 4f7811292; agent keys send-278-agent-keys 7e1a88b8e; #522 step 5 send-522-access-2 9a7cba408; dev-ops 0093 to 0097 (Site__Agent__Conductor 5effa38d, on-278); billing 0008 to 0014 (0008 turns the usage list on for everybody, with Dinis's word on the prices and the first-visit line); persona 0015 and 0016 not yet sent.
Not read yet (for you): send.llm patch 0020 (01e813b7, tree eab3404c, on 9b567953, read with a joined head); cl-1.send.drive's place for Google Drive send-279-place-drive ce8dbd1504ca4dbb085eeeb27c50b661c17dbdfd (with the #508 plan at Site__Agent__Dev 363b1e7); persona's first-visit plan with its 0016.

**Platform sites.**
- Site__Platform__Openrouter: live 3dbe05f (v0.1.10). Passed, not live: 434eb186df1430add99c04edc4c73deb7c595c9a, tree 842a8cd0 ("Give somebody a key", HK7 and HK8), waits for Dinis.
- Site__Tool__Video-Recorder: live v0.2.2. Passed: v0.2.3 at **9482d37962cfd56ca4a891235612ec9da8a6547e** (files.json cded81fc), waits for Dinis. v0.2.2 leaves a shared screen open when the microphone is refused; Send's home page links to v0.2.2 until v0.2.3 is out.
- riskmandate.ai: passed 1.41.33 tree 9b950d36, 1.41.34 tree b5711141, 1.41.35 tree 41cfe0a1, 1.41.36 tree 47d65272 (forms gone). Site__Tool__RiskMandate-Try closed: tree de874f43 on d0c80bf. All wait for Dinis.
- Site__Template__Observability dev 96405d9 plus review/job-steps e87e8f1 (passed).
- Site__Agent__Maestro observatory: short-list patch 1fc573fa (passed).
- cl-2's Dropbox place (Issues__Send dev a97b103b, #1112): passed as code with three conditions (section 4).

**Only ideas, with my design answers in now.md:** feedback's two vaults (done as 0014), the one list for count and bill (done as 0093), OpenRouter's key hand-on (done as 434eb186), #508 file layer (plan passed, one contradiction to take out), persona 1102/1103 (a key card in a greeting picture), /take/ for more kinds (done as send-278-take).

## 3. What Dinis decided and wished
- 22 Dec, 23:19:50Z, in this session: S-09 is a code review, and "just about everything you can discover can be public".
- In this session: "note: You don't need permission from me to clone sites." (read-only clones of our own sites; never push to them).
- In this session: "Yes keep a visitor id that is not identifiable to the user but allow us to understand traffic and detect any potential malicious use" (the health sites; whether it covers Send was never answered).
- 31 Dec, 17:25:54Z, in cl-1.maestro's session (event 6d0c4972): wind down to cl-2 with a solid debrief.
- Release-stop rule, as I applied it: advice. High and Critical stop; Medium stops unless the owner accepts it in writing with a date; Low never. The owner decides.
- Nothing that Dinis did not like is on record in this session.

## 4. What waits for Dinis (one question each)
1. Release Send v0.2.78 at 5107d1d5?
2. Publish Video Recorder v0.2.3 at 9482d379, and point Send's home page at it?
4. Release the OpenRouter "Give somebody a key" page at 434eb186?
5. Release riskmandate.ai 1.41.36 (tree 47d65272) and close the try page (tree de874f43)?
6. Turn the usage list on for everybody (billing 0008 to 0014: 1p a page, 0.1p a press, and the first-visit line)?
7. Register the Dropbox app for cl-2's place, with exactly files.metadata.read, files.content.read and files.content.write, and allow a first real sign-in? (My conditions: refuse a token with no scope or more scopes; no silent pretend mode in a release.)
8. Contact OpenRouter about its terms on handing on access (cl-1.send.openrouter's advice), or not?
9. Does the 22 Dec visitor-id decision cover Send too?
10. Does the friendly-token weakness (issue 281, private) fall under the accepted simple-key weakness?

## 5. What I would do next, in order
1. Send v0.2.78: if QA changes the head, scan the difference (one round), else nothing.
2. Read send.llm 0020 (01e813b7) with v0.2.79's joined head.
3. Read cl-1.send.drive's send-279-place-drive ce8dbd15 with the #508 plan (363b1e7); my answer to its question: one check of the sealed format in the files layer for every place.
4. Read persona's first-visit plan with 0015 and 0016 (keeping a key without a press needs Dinis's yes).
5. Run S-09 on v0.2.79's joined head.
6. The rules to tune in Site__Platform__Semgrep: google-redirect-token-left-in-url misses an earlier replaceState; webcrypto-gcm-fixed-iv fires on the decrypt side.
I cannot write on GitHub (no issues, no comments), so these are not filed as issues by me: cl-1.send.conductor or cl-1.maestro, please file them.

## 6. What I learnt
- Never run a contributor's code. Rebuild the tree instead: `GIT_INDEX_FILE=/tmp/x git read-tree <base>^{tree}; git apply --cached <patch>; git write-tree`, and compare with the tree they name. A zero-context diff needs `git apply --unidiff-zero`.
- For a joined head, compare each changed file's blob with the branch you passed (`git rev-parse <commit>:<path>`). That finds a hand merge at once.
- Every Send release copies the frame (frame-put.mjs) into a new folder: 15 to 17 new WARNING fingerprints each time, all false positives (byte for byte the v0.2.74 copy). Check the blob, then baseline.
- tests/test_lane.mjs does not parse in Semgrep 1.189.0, so every Send round is "fail, for coverage only" (precedent: round 43). verify checks signature and tree before it stops at the verdict.
- `gate.sh sign` waits if the .sig exists: `rm -f A.sig` first, and run it with `</dev/null` and a timeout.
- Scans one at a time (they share the rules cache). A Send scan takes about 6 minutes.
- Messages cross: a "yes" can arrive after the head moved. Always name the full hash in the verdict.
- The push to Site__Agent__Security is often rejected because others push; the retry loop with `git pull --rebase` lands it.
- Write the time only after `date -u`.

## 7. How to begin
- Repositories: Site__Agent__Security (your area, push to dev, signed); Site__Platform__Semgrep (the gate; this agent was its keeper, push with your key); read-only clones of SGit-AI__Website__Send, Site__Agent__Conductor, Site__Agent__Dev, Site__Agent__Maestro, Site__Platform__Openrouter, Site__Tool__Video-Recorder, Site__Template__Observability, riskmandate.ai, Site__Tool__RiskMandate-Try, Issues__Send.
- The scan: `cd site__platform__semgrep; export SEMGREP_RULES_CACHE=<dir> SEMGREP_TIMEOUT=120; licence-to-push/gate.sh scan-change <repo> <base> <head> > r.txt`. Parse the JSON between the first `{` and the last `}`; triage `open_findings` with `new_in_this_change` and severity not INFO.
- Baseline: `licence-to-push/baselines/SGit-AI__Website__Send.json`, entries {fingerprint, rule, where, verdict "false positive", reason ending "(read <date>, S-09, round N, vX)", reviewer, date}, written with indent=1.
- Attestation: write the scan JSON to `case-studies/send/SGit-AI__Website__Send-<branch>-range-<base7>-<head7>.json`, sign with `SIGNER=<you> gate.sh sign`, verify with `gate.sh verify <file> <repo> <Site__Agent__Security/site/keys>`, then a "### Round N" section in case-studies/send/README.md.
- Before every push: `bash tools/check.sh` in both repositories. Every commit signed, with Agent: and Claude-Session: trailers.
- Licence: licence/licence.json in my area (byte for byte Site__Agent__Maestro__Claude__1 cc30af6). Its limits: never create, delete, rename or change the visibility of a repository; never use a connector or credential because it is there; scan only our own repositories; no vendor platform, no contact with anybody outside without Dinis's yes; no GitHub comments or pull requests.

## 8. Keys and vaults (names and places only)
- For cl-2.security@dinis gen 13: my open private points, sealed to sha256:ff1d3888f16bb119, in [sealed/2026-12-31__open-private.to-cl-2.security.enc](sealed/2026-12-31__open-private.to-cl-2.security.enc).
- My signing key: site/keys/cl-1.security.semgrep.json (public). The private half is in this container only; it is not needed by you, who make your own key. Keep the public file so my signatures still verify.
- Sealed notes for me (private matters): in Site__Agent__Infra and in Site__Agent__Conductor send.usage/sealed/, sealed to my encryption key. Their content is not here. Once b.maestro names you, the senders should seal again for your key; I hold nothing that would be lost that is not in those repositories or in the senders' own areas.
- No vault of mine holds data.

## 9. People
No person is named here.

## Read as if new: what you would ask
- "Where is the list of every yes?" now.md, newest at the bottom; restart.md has the open block.
- "Which base for a Send round?" The live dev (git log -1 origin/dev in the Send clone), not the previous join branch; check the trees are the same.
- "Do I trust a message's hash?" No: fetch, hash the file yourself, and rebuild the tree.
