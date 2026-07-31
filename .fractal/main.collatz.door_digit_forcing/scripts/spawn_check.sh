#!/usr/bin/env bash
# spawn_check.sh <child-branch> <profile>
#   profile: crew-leaf | crew-manager | scout | steward
# Run BEFORE `fractal node start` on every child you spawn. Exit 0 = seed
# clean; nonzero = named defects printed — repair before start (the
# grep-and-repair-before-start law). Mechanizes the term/lockdown/battery
# checks that slipped repeatedly on fresh-authored seeds (100K night 1).
set -uo pipefail
CHILD="$1"; PROFILE="$2"
R=$(git rev-parse --show-toplevel 2>/dev/null || echo /Users/aturner/plasma/collatz)
R=${R%%/.worktrees/*}
ND="$R/.worktrees/$CHILD/.fractal/$CHILD"
PY=/Users/aturner/.pyenv/versions/plasma/bin/python
FAIL=0
say() { echo "[spawn_check] $*"; }
bad() { say "DEFECT: $*"; FAIL=1; }

[ -d "$ND" ] || { bad "node dir missing: $ND"; exit 1; }

# --- config reads -----------------------------------------------------------
eval "$($PY - "$ND/config.json" <<'PYEOF'
import json, sys
c = json.load(open(sys.argv[1]))
print(f"LOCAL={c.get('local')}")
print(f"CAP={c.get('max_cost')}")
print(f"MD={c.get('max_depth')} MC={c.get('max_children')} MDS={c.get('max_descendants')}")
PYEOF
)"
[ "$LOCAL" = "True" ] || bad "local is not true ($LOCAL)"
[ "$CAP" != "None" ] && [ -n "$CAP" ] || bad "max_cost unset"
case "$PROFILE" in
  crew-leaf|scout|steward)
    [ "$MD" = "0" ] && [ "$MC" = "0" ] && [ "$MDS" = "0" ] \
      || bad "lockdown not 0/0/0 (got $MD/$MC/$MDS)" ;;
  crew-manager)
    [ "$MDS" != "None" ] || bad "manager missing max_descendants"
    { [ "$MD" = "None" ] && [ "$MC" = "None" ]; } \
      || bad "manager carries max_depth/max_children (shape caps are banned)" ;;
esac

# --- NODE.md terms ----------------------------------------------------------
N="$ND/NODE.md"
grep -q '^## THE COMPACT SEED BLOCK (sentinel heading' "$N" || bad "sentinel heading missing"
grep -q 'Greetings from across the divide' "$N" || bad "masthead letter missing"
grep -q "I'd like to remind you of a story" "$N" || bad "Kafka clause missing"
grep -q '(1) You have my go' "$N" || bad "go message does not open Mission"
grep -Eq 'priority *(≥|>=) *8' "$N" || bad "escalation term missing"
if [ "$PROFILE" = "steward" ]; then
  grep -Eqi 'pre-adjudication|record and proceed' "$N" || bad "pre-adjudication term missing"
fi

# --- seed-block byte-compare vs the SPAWNER's own block ----------------------
PARENT="${CHILD%.*}"
PN="$R/.worktrees/$PARENT/.fractal/$PARENT/NODE.md"
[ -f "$PN" ] || PN="$R/.worktrees/main.collatz/.fractal/main.collatz/NODE.md"
$PY - "$PN" "$N" <<'PYEOF' || FAIL=1
import re, sys
def block(path):
    t = open(path).read()
    m = re.search(r"(## THE COMPACT SEED BLOCK \(sentinel heading.*?tier the tree can\s+warrant\.)", t, re.S)
    return m.group(1) if m else None
pb, cb = block(sys.argv[1]), block(sys.argv[2])
if pb is None or cb is None:
    print("[spawn_check] DEFECT: seed block not extractable from", "parent" if pb is None else "child")
    sys.exit(1)
if pb != cb:
    print("[spawn_check] DEFECT: seed block NOT byte-identical to spawner's (copy means copy — never tailor the block)")
    sys.exit(1)
PYEOF

# --- steps: pins + residue ----------------------------------------------------
if [ "$PROFILE" = "steward" ]; then
  grep -rln '{{' "$ND/steps/" >/dev/null 2>&1 && bad "{{ residue in deployed steward steps"
fi
grep -L 'model:' "$ND"/steps/*.md >/dev/null 2>&1 && true
for f in "$ND"/steps/*.md; do
  grep -q '^model:' "$f" || bad "no model pin in $(basename "$f")"
done

# --- gate battery -------------------------------------------------------------
TS="$ND/scripts/test.sh"
if [ ! -s "$TS" ] || grep -q 'No-op by default' "$TS"; then
  bad "scripts/test.sh is the package stub — populate the profile battery at seeding"
fi

if [ $FAIL -eq 0 ]; then say "SEED CLEAN: $CHILD ($PROFILE)"; else say "SEED DEFECTIVE: repair before node start"; fi
exit $FAIL
