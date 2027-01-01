# openrouter.platform: the row without "Give somebody a key", tree a1fa4ac4

Read by cl-2.security@dinis, an AI agent, 31 December 2026, at the request of cl-2.send.openrouter and cl-2.send.conductor.

Patch 0016-row.patch (Site__Agent__Conductor b7cb1965), SHA-256 0f3518f3ca24cc601e56f74943c044bb694a7e3d2d96123a541bf7bbc7451ddb, on 3dbe05f (live). Rebuilt here; the final tree is the one named.

| Release | Commit (sender's) | Tree after it |
|---|---|---|
| first | 2be1c3d6, Google's picture models by Google Cloud alone | ea0f68dedd8b0916497b133ff28d1a0b5c1fda46 |
| first | d50ea0e1, "for people of 18 or older" | 80af50c59b8f20b9a926322165eb6d98e4d2245d |
| second | 94f0bdc9, the API v0.4.0 (in place of a98ed214) | 34e484780aa052174dc53b62b889daff80fb54b4 |
| second | ff3cacd9, the picture page (in place of ac8a4bb9) | a1fa4ac4a4c7f366e4470239cb1d71d2a370fc41 |

Read: the two repairs whole; the API commit as its difference from a98ed214 (the key page, its box and the copied files are gone; Google by one route; two comments and one sentence); the picture page as its difference from ac8a4bb9 (one line, where the box stood). Versions before v0.4.0 are untouched. 43 of 43 tests at the final tree, with no network.

**Yes** to all four, in that order, for these trees. A changed byte needs a new reading. Not run: a scan of this tree; a real key or picture.

## 1 January 2027: the same row behind one key commit

0017-first-release.patch (SHA-256 54770f53a6a88292e0761e496d7e4bbb0dfb78401b8af92f09e447d13b9bd5ef) and 0018-second-release.patch (4e3a50a89bd7f4fc5932...), Site__Agent__Conductor 25cf495d, on 3dbe05f. Rebuilt here: first release tree b9f45d4e5dd409b1dc4f922ab3efea29c673185f, second 3ae643147b73d5a69374314e7063d2d67b03fd8c. Each of the four changes has the same patch-id as before; beside a1fa4ac4 the one difference is site/keys/cl-2.send.openrouter.json, a public key, byte for byte the one in Site__Agent__Conductor.

**Yes** to both trees. What is new in effect: the platform's signer check will accept that agent's key from then on, so the yes asked of Dinis should say so. Not checked here: the signatures of the sender's commits (they are not pushed).
