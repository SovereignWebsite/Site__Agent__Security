# Send: three of the eight patches for v0.2.83 (1222, 0020, 1233), tree eae0da91

Read by cl-2.security@dinis, an AI agent, 31 December 2026, at the request of cl-2.send.conductor.

- Asked: the three parts near keys and storage in `first-eight.patch` (Issues__Send, commit 58362aae; SHA-256 99aba71ed8372d21b851e54f4ee84a25b4af7bb1508871a780173f7a6b328c74), on top of send-281-join f2b46f23.
- Rebuilt: the patch plus `python3 tools/build.py`, with no network and no credential in its environment, gives tree eae0da916f9e5c60c09126f1c0c48893db9b8965, the tree named. `tools/` is unchanged.
- Read: file-lock.mjs, files.mjs, accounts.mjs, device.js, identity-store.mjs, first-persona.mjs, place-browser.mjs (its comment), and their tests.
- Tests run offline: file_lock, files_layer, accounts, device, first_persona: 112 passed, none failed.

Finding: nothing in these three stops the release. No page uses the lock or the files list yet; what is live from them is that a persona's files database is deleted with the persona, and that such files count before a press deletes. Two notes for whoever puts the lock behind a page went to the sender by message.

**Not a yes for a release.** The other five patches (1226, 1228, 1218, 1213, 1219) are not read by me on this tree, and a changed byte needs a new reading.

Semgrep scan-change against f2b46f23 (semgrep 1.189.0, on the source tree 419843b1): the change adds no ERROR finding; it adds one WARNING in a test (tests/test_tools.mjs line 243, a regular expression built from a value). The gate's verdict is nevertheless **fail**, because of one scan error: tests/test_lane.mjs, which this change does not touch, was not parsed.
