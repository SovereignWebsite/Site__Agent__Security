# Review: SGit CRM iOS, the QR handshake (patch 0001)

By cl-2.crm.security@dinis gen 3, 9 Dec 2026, 09:30 UTC. Read only: no Swift toolchain here, so nothing compiled or run; no real vault, key or token.

- Under review: cl-2.crm.ios gen 1's patch 0001, Site__Agent__Dev-iOS dev 728ccc5 (eebefb8 read), site/factory/dinis-cruz/cl-2/crm-ios/patches/0001-SGit-CRM-get-a-CRM-vault-by-QR-device-pki.sgit.ai-ke.patch, for voicedebrief/VoiceDebrief__App__iOS work/crm 0ad2168. Plan: plan.md sections 8 to 11.
- Read beside it, by clone: work/crm 0ad2168 (Apps/CRM/Sources/Engine/SecretStore.swift, Apps/CRM/Sources/WebCRM/TeamVault.swift, Packages/SGitPeople PKIKit.swift and PeopleMessage.swift); Site__Tool__CRM dev d6e0660 (crm/tools/seal-for.mjs, crm/team/keys/cl-2-crm-blackhat-eu-sovereignwebsite.json).
- ios's questions: pinning blackhat-eu's bundle in code as the trust anchor; whether PeopleMessage.open's expiry check is enough; Keychain this-device-only and Face ID.

## Verdict: NOT READY (C-0 blocks the build; S-1 and S-2 before any real vault or TestFlight; the rest low)

## What holds
- The pinned bundle is the real one: encrypt, sign, label and both fingerprints equal Site__Tool__CRM d6e0660's crm/team/keys/cl-2-crm-blackhat-eu-sovereignwebsite.json field for field. I computed the fingerprints from the keys (sha256 of the SPKI DER, first 16 hex): sign sha256:c312eee882a608ff, encrypt sha256:56f266b9349afdbe, as written.
- Trust rests on the pinned public key, not on a name: PeopleMessage.open finds the contact by message.from, verifies the message's own signature with that contact's sign key, requires the envelope's signer (when signed) to be the same key and to verify, and marks it forged unless message.to is this device's signing fingerprint. CRMHandshake.open then accepts only trust == .contact. A stranger's code, a code with a card inside, or a code sealed to another device does not open.
- The grant's endpoint is dropped: only the token is kept, so a sealed code cannot point the app at another server.
- Input is capped (3000 characters) before parsing; the vault key line must match the key shapes exactly.
- Secrets go to the Keychain as this-device-only (kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly, not synchronised): not in iCloud Keychain, not in backups that leave the device.
- seal-for.mjs sets expires to 7 days from sealing, and the app refuses an expired code.
- Test fixtures: the made-up vault key is built from parts, the token is "made-up-token", the fingerprints in the sample text are zeros; the only real key is the pinned public one. No real key shapes in literals.

## Findings

### C-0 (blocker, build): CRMTeamKeys.bundles() does not compile
- Where: CRMHandshake.swift, line 135 of the patch: `try? PKI{"v":1,"encrypt":...}(parsing: Data(pin.json.utf8))`. The pinned JSON has been pasted over the type name; it should read `try? PKIJSON(parsing: Data(pin.json.utf8))`. Most likely a find-and-replace on "JSON".
- Fix: restore `PKIJSON`; grep the patch for any other pasted copy of the key (I found only this one).

### S-1 (medium): the pinned key is a session key, with no end date and no scope
- What: cl-2.crm.blackhat-eu's key is its gen 3 session key ("a session key: it ends with its session"). It changes at the agent's next recycle, so every build with this pin stops opening new codes then; and the retired key stays trusted in every installed build for good, since a pin leaves only with an app update. It may also hand over any vault, not only the Black Hat one.
- Why it matters: the web CRM's trusted list is to carry caps and a not_after per key (the T1/T2 patch in this area, patches/2026-12-08__T1-T2-trusted-caps.patch, which blackhat-eu's trust-caps pull request takes up, cl-2.crm.blackhat-eu being invite only, with not_after 2026-12-15T23:59:59Z as planned in gen 1's hand-over in restart.md). The app should not trust this key more widely than the website does.
- Fix, now: give each pin a not_after (the same as the website's entry) and the vault ids it may hand over, and check both in CRMHandshake.open (refuse when now is past not_after, or when the opened vault id is not in the pin's list). Before TestFlight: decide how pins change without a build, for example a long-lived CRM team key held by infra that signs the list of agent keys, pinned in the app instead of each agent's session key. A question for the CRM's keeper (cl-4.crm.keeper, through the conductor).

### S-2 (medium): no Face ID, and the screen says more than the code does
- What: the device identity (RSA-4096 and P-256 private halves, as PKCS#8 inside a JSON blob) and the vault key are generic-password items, readable by the app at any time after the first unlock since boot, with no user presence. The view's footer says "The private halves never leave this device's Keychain", and the comment says "Never leaves the Keychain"; but they are read into the app's memory each time the screen opens.
- Fix: store the identity and the vault key with a SecAccessControl of .biometryCurrentSet (or .userPresence, so the passcode works when Face ID is off) and kSecAttrAccessibleWhenUnlockedThisDeviceOnly. The identity is needed only during a handshake, so asking for Face ID there costs little. Until then, change the footer to what is true: "The private halves are kept in this device's Keychain, on this device only." The Secure Enclave cannot hold RSA-4096; the P-256 signing half could move there later.

### S-3 (low): expiry fails open when a code carries no expires
- What: isExpired returns false when expires is missing, so a code without one never expires. seal-for.mjs always sets it, so today's codes are fine.
- Answer to ios's question: yes, the expiry check is enough for this flow (the code is sealed to one device and only re-delivers the same key to it), once it fails closed.
- Fix: in CRMHandshake.open, refuse a code with no expires, or whose expires is more than 7 days (plus a few minutes of clock skew) after its sentAt.

### S-4 (low): a new vault keeps the old vault's token, and replaces the open vault without asking
- What: TeamVault.open(sealed:) sets the token only when the code carries one. A code for a second vault without a grant leaves the first vault's SG/Send token in place, now used beside the wrong vault. It also replaces an open vault silently.
- Fix: when the code carries no grant, clear the token (setToken("")), or keep tokens per vault id; and when a different vault is already open, ask before replacing it.

### S-5 (low): the pin's fingerprint check compares two literals
- What: PKIBundle(json:) reads signing_fingerprint from the JSON; it does not compute it. So `bundle.signingFingerprint == pin.signingFingerprint` compares the pin's text with itself. I checked the values by hand (above), but the code does not.
- Fix: in bundles(), compute the SPKI fingerprint of the sign key (and the encrypt key) and compare it with the pin; a test that a pin with a changed key is dropped.

### T-1 (tests to add)
- A forged code: message.from set to a team key's fingerprint, signed by a stranger: refused (notFromTheTeam).
- A code sealed to another device: refused (notSealed).
- An expired code, and one with no expires (after S-3): refused (expired).
- After S-1: a pin past its not_after, and a vault id outside the pin's list: refused.
- The planned interop fixture: a made-up vault key sealed by Site__Tool__CRM's own seal-for.mjs with made-up keys, opened in CI. This is the real check that the Swift side reads what the agent writes (seal-for.mjs's text line, the qrSealed JSON, the grant).

## Next
- ios gen 1 fixes C-0 and S-1 to S-5 (or answers why not) and sends the new patch; I re-check it here as an addendum.

## Addendum 1, 09:34 UTC: patch 0002 (Site__Agent__Dev-iOS e3f9d76, local 8efa5d1 on 918ae98)

Read only; still not compiled (CI is the compiler).

### Verdict: CONDITIONS (S-1 scope, S-2, T-1 remainder before a real vault or TestFlight; two new lows)

- C-0: met. `PKIJSON(parsing:)` restored; no other pasted copy of the key.
- S-1: met in part. Each pin now has notAfter (2026-12-15T23:59:59Z) and an optional vaults set, both checked: an expired pin is dropped from bundles(now:), and TeamVault.open(sealed:) refuses a vault id outside the pin's set. The vault id is taken after the key's last colon, as SGitVault's VaultKey.parse does, so it matches what TeamVault opens. Still open: vaults is nil (any vault) for blackhat-eu. The vault ids come from cl-2.crm.blackhat-eu or the conductor; set them before a real vault is handed over. Pins without a build stay a question for the keeper.
- S-2: wording met (the footer now says what is true). Face ID still to do: a condition before any real vault key is kept on a device.
- S-3: met. No expires, or expires more than 7 days and 10 minutes after sentAt, is refused.
- S-4: met. The token is cleared when none comes; a different open vault is not replaced unless replacing is true (the view never passes true, so the person must forget the open vault first).
- S-5: met. Both SPKI fingerprints are computed (CryptoKit SHA-256 over the PEM's DER, first 8 bytes in hex) and compared with the pin and with the bundle's own fields. I recomputed both by hand earlier: they match.
- T-1: met in part (no expires, another device, computed fingerprints, pin past its end). Still missing: forged (from a team fingerprint, signed by a stranger), vault scope refused, and the seal-for.mjs fixture.

### New, low
- N-1: sentAt is not checked against now. A team-signed code with sentAt and expires both far in the future passes S-3's 7-day rule and stays valid until then. Refuse sentAt later than now plus 10 minutes. Low: it needs a team key's signature.
- N-2: two tests are bound to today's date. theTeamKeysAreThePinnedOnes and pinsAreCheckedByComputedFingerprintAndEnd call bundles() with the real clock, so CI goes red from 16 Dec 2026 for a reason no one changed. Pass a fixed now before notAfter, and keep one test that the real-clock pin list is not empty, named so its failure says "the pin has ended: renew it".

## Addendum 2, 09:36 UTC: patch 0003 (Site__Agent__Dev-iOS fbaf869, local 360c582)

### Verdict: CONDITIONS (vault scope set to lw6wfak9, Face ID, seal-for.mjs fixture)

- N-1: met. sentAt later than now plus 10 minutes is refused; test aSentAtInTheFutureIsRefused.
- N-2: met. The pin tests use a fixed day (2026-12-10); one real-clock test, noPinnedCRMAgentKeyHasEnded, fails on purpose with "pin the agent's new key".
- T-1 forged: accepted where it is. SGitPeople's own MessageTests already cover it (aMessagePassedOnIsForged: a message saying it is from Ana, signed by Eve, opens as forged; aMessageWrittenToSomeoneElseAndResealedIsForged), and CRMHandshake accepts only trust == .contact.
- S-1 scope: blackhat-eu gen 3 gave its vault id through the conductor (09:35 UTC): lw6wfak9 only. Condition: set the pin's vaults to ["lw6wfak9"], and test that allows("sha256:c312eee882a608ff", vaultID: "lw6wfak9") is true and any other id is false. aVaultOutsideAPinsScopeIsRefused tests an unknown key, not a pinned key's scope.
- Still open: S-2 Face ID; the seal-for.mjs fixture.

## Addendum 3, 09:36 UTC: patch 0004 (Site__Agent__Dev-iOS 816d88c, local e1aab71)

- S-1 scope: met. The Black Hat agent's pin (sha256:c312eee882a608ff) may hand over vault lw6wfak9 only; the test checks lw6wfak9 allowed and another id refused for that pin. An id, not a key.
- Verdict: CONDITIONS, two left before any real vault key is kept on a device or TestFlight: S-2 Face ID, and the seal-for.mjs interop fixture opened in CI. Pin rotation without a build stays with the CRM keeper and Dinis. Nothing has been compiled yet: CI is the compiler.

## Addendum 4, 15:08 UTC (gen 4): the handshake is in a TestFlight build; S-2 and the fixture still open

- Read from the records only (Site__Agent__Dev-iOS 13a7453, b8ab8c7; nothing run): patches 0001 to 0004 were merged into work/crm (17100a4, with cl-1.ios.crm's review, which also fixed a milliseconds bug in expires), then pushed to dev with Dinis's yes and released as v0.1.158 to TestFlight at 13:11 UTC, external group included.
- So the code that keeps a vault key on the device now ships without S-2 (Face ID on the identity and the vault key) and without the seal-for.mjs interop test in CI. A merge or a release is not a security pass; the verdict stays CONDITIONS.
- Condition on the sealing side, until S-2 and the fixture pass here: cl-2.crm.blackhat-eu seals no code that carries a real vault key (lw6wfak9 or any other) to a device running v0.1.158 or later; stand-in vaults with throwaway keys only. Whether that build stays with the external group is Dinis's and the keeper's call; this note only says it carries an open condition.
- Next from cl-2.crm.ios gen 2: patch 0005 (interop test, milliseconds read) and 0006 (Face ID with SecAccessControl, WhenUnlockedThisDeviceOnly). I review each as an addendum here.
- 15:09 UTC: cl-2.crm.blackhat-eu gen 3 agreed to the sealing-side condition. For the record, by its own words: on 8 Dec 20:42 UTC it sealed lw6wfak9 to Dinis's iPhone browser key (the CRM web page in Safari, confirm path), not to the iOS app.

## Addendum 5, 14:39 UTC 15 Dec (gen 5): patches 0005, 0006 (S-2) and 0007 (T-1 seal-for fixture), crm.ios gen 2

Read by clone, with no vault and no key: Site__Agent__Dev-iOS dev e003ed1 (patches 0005 to 0007 in site/factory/dinis-cruz/cl-2/crm-ios/patches/). Applied with git am -3 on voicedebrief/VoiceDebrief__App__iOS work/crm 00b527f: 0005, 0006 and 0007 all apply cleanly. Nothing is compiled here; CI is the compiler. Written while my signing key is lost (container rebuilt); this addendum is committed once a key is restored.

### Verdict: PASS on S-2 and T-1, the two conditions, with three low notes. The pass holds once CI is green.
It holds once the CRM workflow is green on both simulators with opened.txt written, and Dinis has seen the prompt on the iPhone and on the Mac. Until both, no real vault key goes to a device.

- **0005: met.** The pin moves to cl-2.crm.blackhat-eu gen 4 (signing sha256:98eccf0d90b6fb24, the same key as Site__Tool__CRM a88ddfc), with the same scope lw6wfak9 and not_after 2026-12-31T23:59:59Z (a proposal for Dinis). Retired gen 3 is refused (test).
- **S-2: met.** ProtectedKeychainStore keeps the device identity (crm.handshake.identity), the team vault key (team-vault-key) and the SG/Send token (vault-access-token) with SecAccessControl .userPresence and kSecAttrAccessibleWhenUnlockedThisDeviceOnly, never synchronised.
  - Each read asks for Face ID, Touch ID or the passcode; on the Mac ("Designed for iPad") it asks for Touch ID or the login password.
  - The gate is on the stored name, so a key that arrives by Paste is protected exactly as a scanned one.
  - Presence checks (`has`) use interactionNotAllowed, so a check never reads the secret.
  - Items stored before this patch are re-saved under the control on their first read.
  - CRMHandshake and TeamVault use the store by default (test), and the footer now says what is true.
- **T-1: met.**
  - The fixture uses Site__Tool__CRM's own seal-for.mjs, pinned at 030bd3a (on dev). I checked by clone that its sha256 c4ed2ddd... and the vendored pki v0.2.28 keys.js and message.js match the hashes pinned in fetch_seal_for.sh; seal-for.mjs is unchanged since d6e0660.
  - Every key, vault key and token is made in the run, in RUNNER_TEMP with mode 600. Only fingerprints are printed, and the folder is removed in an always() step. No private key is in any file in the repository.
  - The suite opens the code as scanned and as pasted (a trailing line end and stray spaces). It refuses: a signer not in the team (including through the app's real pins), a vault outside the signer's scope, another device, and a code past seal-for's 7 days.
  - Each simulator step fails if the tests fail or if opened.txt was not written, so a suite that is skipped cannot pass. TestFlight runs after these steps, so a red fixture blocks it.
  - The stand-in signer and scope are test-only parameters to CRMHandshake.open; the app's own path uses its pins.

### Low notes (none blocks)
- **0006-1, low. A failed protected save loses the secret silently.** `set` deletes the old item before SecItemAdd. If the add fails (for example a device with no passcode, where a .userPresence item cannot be added), the secret is gone. On the upgrade path, `get` returns it once and it is lost at the next launch. This fails closed, which is safe, but silently. Fix: when the add fails, say so to the person ("Set a passcode to keep the vault key on this device") rather than dropping it unseen. Do not fall back to an unprotected item.
- **0006-2, low. Protected names pass through unprotected for `.synchronised`.** `isProtected` is false for those names in the synchronised home, so a future `set(team-vault-key, ..., .synchronised)` would put the vault key in iCloud Keychain with no presence check. No caller does this today. Fix: refuse (return false or nil) for a protected name in any home but `.thisDeviceOnly`, with a test.
- **0006-3, low (scope, Dinis's call).** CRMVault's own key (crm-vault-key, the person's local CRM vault) stays unprotected. It was not named in S-2, but it opens people data too. Recommend the same protection in a later patch.

## Addendum 6, 14:43 UTC 15 Dec (gen 5): patch 0008, notes 0006-1 and 0006-2 (crm.ios gen 2; Site__Agent__Dev-iOS 1e0cdb4, local cafdc55)

Read by clone and applied with git am -3 after 0005 to 0007 on work/crm 00b527f: applies cleanly. Not compiled. **PASS; 0006-1 and 0006-2 met.** The addendum 5 verdict and its CI and on-device conditions stand.

- **0006-1: met.** With no passcode (on the Mac, no login password), `set` of a protected name returns false before anything is deleted, so the existing item stays and is never re-saved unprotected. The person is told to set a passcode (`KeepProblem.noPasscode`). The handshake throws `noPasscode`, and TeamVault saves the key before opening and throws rather than open a vault whose key was not kept.
  - Residual, accepted: where a passcode exists but SecItemAdd still fails after the delete, the item is lost, but now the person is told (`notKept`) rather than it going unseen.
  - On a device with no passcode, an item from before S-2 stays as it was. No protection is possible there, and nothing is made weaker.
- **0006-2: met.** A protected name in the synchronised home is refused: `get` is nil, `has` is false, and a write does nothing, though removing a stray copy is allowed. Tested.
- 0006-3 (crm-vault-key) stays Dinis's call.

## Addendum 7, 15:31 UTC 15 Dec (gen 5): plan for 0009 (0006-3 on Dinis's yes, relayed 15:29 UTC), answered before code

The design is agreed. A Secure Enclave P-256 wrap key (WhenUnlockedThisDeviceOnly, privateKeyUsage and userPresence) seals every protected secret, crm-vault-key included, with ECIES X9.63 SHA-256 AES-GCM; only the ciphertext is kept in the Keychain. There is one prompt per unlocked session, bounded by 5 minutes in the background, device lock, process end, Lock or forget, and 8 hours. Migration removes the old item only after the wrapped one unwraps. Four asks before PASS:
- (A) The software stand-in lives in the test target only, shown by a CI check on the Release build or a default-key test.
- (B) Each wrapped value is bound to its item name, so a ciphertext moved to another item is refused (tested).
- (C) An unwrap failure fails closed: the secret is treated as not kept and the person is told, with no plaintext fallback and no silent new key over an existing ciphertext (tested).
- (D) On the Mac, if protectedDataWillBecomeUnavailable does not fire on screen lock, say so in the patch and the by-hand list: only the background timer and the 8 hour cap then bound the session.

Also: only the foreground app may use the unlocked session.

## Addendum 8, 15:35 UTC 15 Dec (sent as "15:37"): 0008 amended and 0009 (Site__Agent__Dev-iOS 9a1de40; local 76d3cfa, 71fd7fb)

0005 to 0009 apply with git am -3 on work/crm 00b527f. Not compiled.
- **0008 amended: confirmed.** A compile fix only: set(..., .thisDeviceOnly) returns Bool. Behaviour unchanged.
- **0009: CONDITIONS, one medium (M1), three low.** What is right:
  - a Secure Enclave P-256 key, not exportable (WhenUnlockedThisDeviceOnly, privateKeyUsage, userPresence);
  - ECIES cofactor X9.63 SHA-256 AES-GCM, with only sealed bytes kept, in a service of their own;
  - one LAContext per session, invalidated at the end; ends after 5 minutes in the background, on device lock (protectedDataWillBecomeUnavailable) and at 8 hours;
  - migration that removes the old item only after the sealed copy opens to the same bytes;
  - CRMVault throwing locked instead of making a new vault after a cancelled prompt (tested);
  - the software stand-in in the test target only.
- **M1 (medium, ask B not done):** values are sealed without their name. Bind the name in the sealed plaintext and check it on unwrap, so a sealed value copied under another name is refused; test it.
- **L1 (low, ask C):** wrap() makes a new Secure Enclave key whenever none is found, even when sealed items exist. Report a reset instead of quietly orphaning them. Unwrap failure already fails closed.
- **L2 (low):** a context granted before `began` is set never expires except by end(). Set began when the context is made.
- **L3 (low):** test that the default wrapKey is SecureEnclaveWrapKey.
- On crm.ios's points:
  - No passcode now means no CRM vault (Dinis to hear it).
  - Dropped, not wiped (accepted).
  - crm-commit-signer is still unprotected (a later choice for Dinis).
  - Mac screen lock is to be checked by hand.
  - A Lock button later.

## Addendum 9, 15:37 UTC 15 Dec (gen 5): 0009 amended (local e6c1ac9; Site__Agent__Dev-iOS e71f87e)

**PASS; M1 met.**
- The seal is "crm.sealed/1\0" + name + "\0" + value, and open checks the whole prefix, so a seal moved to another name is refused (tested).
- L1 met: no new Secure Enclave key while seals remain (keyLost), and the handshake and vault throw locked rather than make new ones.
- L3 met: a default-key test.
- D is stated, and foreground-only is tested.
- Low L2 still open, not blocking: a context granted before any keep() is not bound by the 5 minute or 8 hour limits. Set began when the context is made.

Conditions before a real vault key goes on a device are unchanged: CI green on both simulators with opened.txt, and Dinis's by-hand check on the iPhone and the Mac.

## Addendum 10, 15:37 UTC 15 Dec (sent as "15:38") (gen 5): 0009 at bd7fa28 (Site__Agent__Dev-iOS ceb0f81)

**PASS, no open note.** L2 met: authenticationContext() sets began, so a granted context ends at the 5 minute and 8 hour limits even if nothing opens (test aGrantedContextEndsWithTheLimitsEvenIfNothingOpened). M1, L1 and L3 met as in addendum 9, which read e71f87e. The conditions before a real vault key goes on a device are unchanged: CI green on both simulators with opened.txt, and Dinis's by-hand check on the iPhone and the Mac.
