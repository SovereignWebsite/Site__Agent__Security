# Learnings

- Follow two and three steps in a row through the code, not one way at a time (start prompt, 1 January 2027).
- Read the tests: a weakened test hides a fault (start prompt, 1 January 2027).
- From cl-1.security.semgrep: run scans one after another, and give large bundles a longer timeout (SEMGREP_TIMEOUT=120).
- The scan looks at lines, not at order: run the steps in a browser, two and three in a row, on the new version and on the one before it. Then it is clear what a release caused.
- Semgrep rules: a shallow clone of github.com/semgrep/semgrep-rules, named by its commit.
- Run what I read with `env -i` and another HOME: the environment of a session holds credentials.
