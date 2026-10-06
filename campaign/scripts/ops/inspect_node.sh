#!/bin/bash
# Pre-start inspection of a freshly initialized node (campaign/guides/
# captain.md "Each launch" item 4): the deployed steps and their frontmatter,
# config.json, NODE.md against the commission file, _template.toml, the
# template drift check, the node worktree's HEAD, Lean receipt, Mathlib.olean,
# LFS pointer count and status, the Codex config copy and the process
# classifier. With --blind it adds the blind sealed surveyor's checks: the
# column-zero pin line, the subscriptions table and the pinned folder
# (campaign/guides/verification.md "Maintain isolation"). Writes the log and
# the copies into the receipt folder and filters the log. After the
# `_template.toml` dump it runs `chain_check.py` on the node dir, and a refused
# chain exits 7 once the log is written. A `-` for the commission file skips
# the NODE.md comparison and the log records the skip.
#
# The receipt assertion (captain.md "Lean and memory", the stale-receipt
# fork): the node worktree's inherited `lean/.lake/validated.json` must be a
# version-2 receipt naming the tree `git -C <worktree> rev-parse HEAD:lean`;
# otherwise the node's first hooked `fractal commit` runs the full Lean leg it
# was never commissioned to run, outside the one-compile-at-a-time rule. The
# script exits 6 on a mismatch and the launch is refused until the clone's
# receipt has been re-minted by validate.sh.
#
# The captain's folder for the log filter is RUN_CAPTAIN from the environment
# or, when the receipt dir sits under a `receipts/` folder, the folder above it.
#
# Usage: inspect_node.sh <node name> <clone path> <receipt dir> <commission toml | -> [--blind]
NODE=${1:?node name}
CLONE=${2:?clone path}
OUT=${3:?receipt dir}
COMMISSION=${4:?commission toml, or - to skip the comparison}
BLIND=${5:-}
OPS=$(cd "$(dirname "$0")" && pwd)
CAPTAIN=${RUN_CAPTAIN:-}
case "$OUT" in */receipts/*) CAPTAIN=${CAPTAIN:-${OUT%%/receipts/*}} ;; esac
WT=$CLONE/.worktrees/$NODE
ND=$WT/.fractal/$NODE
mkdir -p "$OUT"
cd "$CLONE" || exit 2
{
    echo "== pre-start inspection of $NODE, $(date -u)"
    echo "\$ ls $ND/steps"
    ls "$ND/steps"
    for f in "$ND"/steps/*.md; do
        echo "-- frontmatter of $(basename "$f")"
        sed -n '1,/^---$/{/^---$/!p;}' "$f" | sed -n '2,20p'
    done
    echo "\$ cat $ND/config.json"
    cat "$ND/config.json"
    echo
    echo "\$ NODE.md line count: $(wc -l <"$ND/NODE.md" | tr -d ' ')"
    if [ "$COMMISSION" = "-" ]; then
        echo "commission comparison skipped: no commission file given (-)"
    else
        echo "\$ commission file line count: $(wc -l <"$COMMISSION" | tr -d ' ') lines ($COMMISSION)"
        echo "\$ commission first body line present in NODE.md:"
        FIRST=$(sed -n '2p' "$COMMISSION")
        grep -c -F -- "$FIRST" "$ND/NODE.md"
        echo "\$ commission last body line present in NODE.md:"
        LAST=$(grep -v "^'''" "$COMMISSION" | grep -v '^\[values\]' | grep -v '^work_timeout' | grep -v '^$' | tail -n 1)
        grep -c -F -- "$LAST" "$ND/NODE.md"
    fi
    echo "\$ Clarification bullet in NODE.md (grep -n -- '--subject' and '--priority'):"
    grep -n -e '--subject' -e '--priority' "$ND/NODE.md"
    echo "\$ cat $ND/_template.toml"
    cat "$ND/_template.toml"
    echo
    echo "\$ python3 $OPS/chain_check.py $ND"
    python3 "$OPS/chain_check.py" "$ND"
    CHAIN_OK=$?
    echo "chain check exit $CHAIN_OK"
    echo "\$ fractal node diff $NODE"
    fractal node diff "$NODE"
    echo "exit $?"
    echo "\$ git -C $WT rev-parse HEAD (the fork commit)"
    git -C "$WT" rev-parse HEAD
    echo "\$ cat $WT/lean/.lake/validated.json"
    cat "$WT/lean/.lake/validated.json"
    echo
    echo "\$ git -C $WT rev-parse HEAD:lean"
    git -C "$WT" rev-parse HEAD:lean
    RECEIPT_TREE=$(python3 -c 'import json, sys; d = json.load(open(sys.argv[1])); print(d.get("tree", "") if d.get("version") == 2 else "")' "$WT/lean/.lake/validated.json" 2>/dev/null)
    HEAD_LEAN=$(git -C "$WT" rev-parse HEAD:lean)
    if [ -n "$RECEIPT_TREE" ] && [ "$RECEIPT_TREE" = "$HEAD_LEAN" ]; then
        RECEIPT_OK=0
        echo "receipt check: the version-2 receipt names HEAD:lean ($HEAD_LEAN); the hook skips the Lean leg for an unchanged lean/"
    else
        RECEIPT_OK=6
        echo "receipt check: MISMATCH (receipt tree '$RECEIPT_TREE', HEAD:lean $HEAD_LEAN); the first hooked commit would build Lean it was never commissioned to build; LAUNCH REFUSED"
    fi
    echo "\$ Mathlib.olean in the node worktree:"
    ls -l "$WT/lean/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
    echo "\$ LFS pointers in the node worktree (0 under full hydration):"
    git -C "$WT" lfs ls-files | grep -c -- ' - '
    echo "\$ git -C $WT status --short --untracked-files=all | sed -n '1,12p' (and the count)"
    git -C "$WT" status --short --untracked-files=all | sed -n '1,12p'
    echo "untracked count: $(git -C "$WT" status --short --untracked-files=all | wc -l | tr -d ' ')"
    echo "\$ memory/.wiki present:"
    ls -A "$ND/memory/.wiki"
    echo "\$ cp $ND/.codex/config.toml $OUT/codex_config_before.toml"
    cp "$ND/.codex/config.toml" "$OUT/codex_config_before.toml"
    cat "$OUT/codex_config_before.toml"
    echo
    cp "$ND/config.json" "$OUT/config.json"
    cp "$ND/NODE.md" "$OUT/NODE.md"
    cp "$ND/_template.toml" "$OUT/_template.toml"
    if [ "$BLIND" = "--blind" ]; then
        echo "== blind sealed checks (campaign/guides/verification.md, Maintain isolation)"
        echo "\$ column-zero pin line in NODE.md:"
        grep -n '^pin:' "$ND/NODE.md"
        PIN=$(grep '^pin:' "$ND/NODE.md" | head -n 1 | awk '{print $2}')
        echo "\$ fractal radio subs --json --path=$WT (expected [])"
        fractal radio subs --json --path="$WT"
        echo "exit $?"
        echo "\$ git -C $WT cat-file -t $PIN (the pin resolves)"
        git -C "$WT" cat-file -t "$PIN"
        echo "exit $?"
    fi
    echo "\$ fractal node list --all --json"
    fractal node list --all --json
    echo "\$ fractal node list --all --status active,paused --json"
    fractal node list --all --status active,paused --json
    echo "\$ python3 $OPS/classify_processes.py"
    python3 "$OPS/classify_processes.py"
    echo "classifier exit $?"
    echo "== end $(date -u)"
} >"$OUT/inspection.log" 2>&1
python3 "$OPS/filter_log.py" --clone "$CLONE" --captain "$CAPTAIN" "$OUT/inspection.log" "$OUT/codex_config_before.toml" "$OUT/NODE.md" "$OUT/_template.toml"
cat "$OUT/inspection.log"
if [ "$RECEIPT_OK" != "0" ]; then
    echo "inspect_node: Lean receipt mismatch in the node worktree; launch refused (exit 6)"
    exit 6
fi
if [ "$CHAIN_OK" != "0" ]; then
    echo "inspect_node: the chain check refused the composition; launch refused (exit 7)"
    exit 7
fi
