#!/bin/bash
# Pre-launch preconditions (campaign/guides/captain.md "Each launch" item 1,
# repeating the identity and idle items of "Before the first launch"): the
# process classifier, the idle list from the clone, the host reading at the
# launch thresholds, the engine and wiki checkout identities, the Fractal
# interpreter's metadata and pricing entries, the tool versions, the launch
# shell's Malloc variables, and the clone's state. Appends one dated block to
# the log; the caller filters the log with filter_log.py before it is kept.
#
# The model names checked against the pricing cache are read from the
# stations: the `model` field of every campaign/stations/*/config.json and
# every `model:` frontmatter line of campaign/stations/*/steps/*.md.
#
# Every path is derived: the Fractal interpreter is the python beside the
# shim's resolved target (or FRACTAL_PY from the environment when the caller
# knows better), and the engine and wiki checkouts are the directories that
# interpreter imports the two packages from, so an installed release reports
# "not a git checkout" where an editable checkout reports its commit.
#
# Usage: preconditions.sh <label> <clone path> <log path>
LABEL=${1:?label}
CLONE=${2:?clone path}
LOG=${3:?log path}
OPS=$(cd "$(dirname "$0")" && pwd)
if [ -z "${FRACTAL_PY:-}" ]; then
    TARGET=$(pyenv which fractal 2>/dev/null || readlink -f "$(command -v fractal)")
    FRACTAL_PY="$(dirname "$TARGET")/python"
fi
# The checkout a package is imported from: the git top level above its
# __init__.py, or "not a git checkout" for an installed release.
checkout_identity() {
    local origin top
    origin=$("$FRACTAL_PY" -c 'import importlib.util, sys
spec = importlib.util.find_spec(sys.argv[1])
print(spec.origin if spec and spec.origin else "")' "$1" 2>/dev/null)
    if [ -z "$origin" ]; then
        echo "$1: package not importable from $FRACTAL_PY"
        return
    fi
    top=$(git -C "$(dirname "$origin")" rev-parse --show-toplevel 2>/dev/null)
    if [ -z "$top" ]; then
        echo "$1: imported from $origin (not a git checkout)"
        return
    fi
    echo "$1: checkout $top HEAD $(git -C "$top" rev-parse HEAD); porcelain lines $(git -C "$top" status --porcelain | wc -l | tr -d ' ')"
}
mkdir -p "$(dirname "$LOG")"
cd "$CLONE" || exit 2
{
    echo
    echo "== preconditions: $LABEL, $(date -u)"
    echo "== idle test (1): classifier"
    python3 "$OPS/classify_processes.py"
    echo "classifier exit $?"
    echo "== idle test (2): fractal node list --all --status active,paused --json (clone root)"
    fractal node list --all --status active,paused --json
    echo "exit $?"
    echo "== host reading (launch thresholds)"
    bash "$OPS/host_reading.sh" launch
    echo "host reading exit $?"
    echo "== engine and wiki identities $(date -u)"
    checkout_identity fractal
    checkout_identity wiki
    echo "fractal --version $(fractal --version 2>&1); which fractal $(command -v fractal)"
    echo "== interpreter metadata and pricing entries ($FRACTAL_PY)"
    "$FRACTAL_PY" -c 'import importlib.metadata as m; print(m.version("plasma-wiki"), m.version("plasma-fractal")); print([r for r in m.requires("plasma-fractal") if r.startswith("plasma-wiki")])'
    echo "== pricing entries for every model the stations name (config.json model fields and step model: lines)"
    "$FRACTAL_PY" - <<'PY'
import glob, json, re
from fractal.core.pricing import has_model
names = set()
for path in glob.glob('campaign/stations/*/config.json'):
    with open(path) as fh:
        names.add(json.load(fh)['model'])
for path in glob.glob('campaign/stations/*/steps/*.md'):
    with open(path) as fh:
        names.update(re.findall(r'^model:\s*(\S+)', fh.read(), re.MULTILINE))
for name in sorted(names):
    print(name, has_model(name))
PY
    # the engine's user-level pricing cache, under its own home directory
    PRICING_DIR=$HOME/.fractal
    ls -l "$PRICING_DIR/pricing.json"
    echo "wiki --version $(wiki --version 2>&1)"
    echo "claude --version $(claude --version 2>&1)"
    echo "codex --version $(codex --version 2>&1)"
    echo "uv --version $(uv --version 2>&1)"
    echo "git-lfs --version $(git-lfs --version 2>&1)"
    echo ".python-version: $(cat .python-version 2>/dev/null)"
    echo "== launch shell Malloc variables (expected none) $(date -u)"
    env | grep -i malloc
    echo "grep exit $? (1 = none found)"
    echo "== clone HEAD $(git rev-parse HEAD); branch $(git branch --show-current); porcelain:"
    git status --porcelain --untracked-files=all
    echo "== lean/.lake/validated.json:"
    cat lean/.lake/validated.json 2>/dev/null
    echo
    echo "== HEAD:lean $(git rev-parse HEAD:lean)"
    echo "== end $(date -u)"
} >>"$LOG" 2>&1
echo "appended to $LOG"
