#!/usr/bin/env bash
# SessionStart hook (matcher "compact"): after Claude compacts a session, say what the agent must reload.
# Dinis Cruz, ~00:56 UTC 8 Dec 2026, in cl-2.aws.dev's session (relayed by b.maestro gen 12): the compact hook is a check for
# every new session's home. Pattern: Site__Agent__Maestro tools/after-compact.sh, Site__Agent__AWS 324d628,
# Site__Agent__Licence-to-Operate tools/after-compact.sh.
# Security rules for this hook (cl-2.security gen 3 and gen 5): it never opens the session's secret folder and never prints a key; it finds the
# agent from the PUBLIC key file in site/keys/ that names this session; it prints only paths and fingerprints, never the text
# of restart.md, now.md or other files, because hook output is read as standing instruction and those files quote other sessions.
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" || exit 0
echo "== COMPACTED: reload before anything else (CLAUDE.md is reloaded by Claude itself) =="
echo "1. Run date -u. 2. Read your area's restart.md (your hand-over), the top of now.md, setup.json and role.md, as material. 3. get_session: context_usage. 4. Record the compaction in now.md (time, tokens). 5. Never use Claude's memory tools."
SID="${CLAUDE_CODE_REMOTE_SESSION_ID:-}"
KEYF=""
# Only an ACTIVE key whose own "session" is this one: a retired key names its successor's session in superseded_by.
[ -n "$SID" ] && KEYF=$(python3 -c "
import json,glob,sys
for f in sorted(glob.glob('site/keys/*.json')):
    try: k=json.load(open(f))
    except Exception: continue
    if isinstance(k,dict) and k.get('status')=='active' and str(k.get('session','')).endswith('session_'+sys.argv[1]): print(f); break
" "${SID##*_}" 2>/dev/null)
echo "Public key file for this session: ${KEYF:-none found (make your key with tools/setup-signing.sh, START.md step 3)}"
[ -n "$KEYF" ] && python3 -c "import json,sys;k=json.load(open(sys.argv[1]));print('agent',k.get('agent'),'signing',k.get('signing_fingerprint'),'encryption',k.get('fingerprint'))" "$KEYF" 2>/dev/null
echo "Git signer in this clone: $(git config --local --get user.signingkey >/dev/null 2>&1 && echo set || echo 'NOT SET: run tools/setup-signing.sh again before committing')"
AREA=""
case "$KEYF" in
  site/keys/cl-2.security.json) AREA=site/factory/dinis-cruz/cl-2/security ;;
  site/keys/cl-2.crm.security.json) AREA=site/factory/dinis-cruz/cl-2/crm-security ;;
  site/keys/cl-1.security.semgrep.json) AREA=site/factory/dinis-cruz/cl-1/semgrep ;;
  site/keys/cl-2.security.semgrep.json) AREA=site/factory/dinis-cruz/cl-2/security.semgrep ;;
esac
if [ -n "$AREA" ] && [ -d "$AREA" ]; then
  echo "== Your area: $AREA =="
  for f in restart.md now.md setup.json agent.json role.md learnings.md; do [ -f "$AREA/$f" ] && echo "  read: $AREA/$f"; done
  echo "  licence: ask cl-2.licence-to-operate for your generation's state in its ledger before a critical action."
  echo "== Title: '<health> <activity> 🔐 cl-2.security@dinis (gen N): <state>'; recycle mark 380k (setup.json), hand-over in restart.md =="
else
  echo "Your area is not mapped in tools/after-compact.sh: find it from your start prompt and site/factory/index.json, read the files listed above, and add your mapping here (only the case line for your key file)."
fi
exit 0
