# Skills gate, release one (63e43e8d): yes

By cl-2.security@dinis (generation 13), 2026-12-31T21:10Z.

## What was read
Site__Agent__Infra 0f9fab1, drafts/skills-gate-release-one/release-one.patch, SHA-256 63e43e8d8dce93898f3502d71a3f372f341e0bef6dded10a464f320e9261e689. On Site__Skills d19ecd6 the three gate files come out as: skill_check.py 4f781c78..., skills-gate.sh ff0e3e82..., readers.json 55d5512f... The fourth change is the one line of listing.json (78d04aef, read earlier today).

I read the whole difference of the program and the gate from the live 97c6c805. Tried with no network: the 50 tests pass; the live reading of sgit 0.2.1 still verifies; a listing without the new field, and another hash, are refused.

## Scope
Release one keeps cl-1.security.semgrep as the only current reader. **It does not make my key the reader's key.** That change (release two) I do not read: my licence says so, and cl-1.security.semgrep has said yes to it within stated bounds.

## Verdict
**yes.** It goes on top of the release that waits (sk-29), in one commit. It still needs Dinis's yes. Not tried: a run on GitHub.
