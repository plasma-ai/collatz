#!/bin/bash
# End-of-run records of a node (campaign/guides/captain.md "Each launch" item
# 9; "Spend rules", where spend is read; "Records and closeout", the receipt
# contract): activity rows, node list in its three forms, cost spent for the
# named node's current run and for the tree-wide run id, the headless.log
# copy, the node branch's commits, the Codex config after the run, a Codex
# session summary with the preflight token count for the ledger's "unknown,
# not zero" cell, and the node's private products. Writes into the receipt
# folder; hand-captured logs are filtered.
#
# The campaign folder for the log filter is RUN_CAMPAIGN from the environment
# or, when the receipt dir sits under a `receipts/` folder, the folder above it.
#
# Usage: end_records.sh <node name> <clone path> <receipt dir> <tree-wide run id>
NODE=${1:?node name}
CLONE=${2:?clone path}
OUT=${3:?receipt dir}
RUN=${4:?tree-wide run id}
OPS=$(cd "$(dirname "$0")" && pwd)
CAMPAIGN=${RUN_CAMPAIGN:-}
case "$OUT" in */receipts/*) CAMPAIGN=${CAMPAIGN:-${OUT%%/receipts/*}} ;; esac
WT=$CLONE/.worktrees/$NODE
ND=$WT/.fractal/$NODE
mkdir -p "$OUT/products"
cd "$CLONE" || exit 2
fractal node activity "$NODE" --json >"$OUT/activity_end.json" 2>&1
fractal node list --all --json >"$OUT/node_list_end.json" 2>&1
fractal node list --all --live --json >"$OUT/node_list_live_end.json" 2>&1
cp "$ND/headless.log" "$OUT/headless.log"
cp "$ND/.codex/config.toml" "$OUT/codex_config_after.toml"
cp -R "$ND/tmp" "$OUT/products/tmp" 2>/dev/null
cp "$ND/memory/frontier.md" "$OUT/products/frontier.md" 2>/dev/null
{
    echo "== end records of $NODE, $(date -u)"
    echo "\$ fractal node status $NODE"
    fractal node status "$NODE"
    echo "exit $?"
    echo "\$ fractal node list --all --status active,paused --json"
    fractal node list --all --status active,paused --json
    echo "\$ cmp node_list_end.json node_list_live_end.json"
    cmp "$OUT/node_list_end.json" "$OUT/node_list_live_end.json" && echo "list against live: identical"
    echo "\$ fractal node cost spent $NODE --run $RUN (tree-wide run id; ignores the node named)"
    fractal node cost spent "$NODE" --run "$RUN"
    echo "\$ fractal node cost spent $NODE (the named node's current run)"
    fractal node cost spent "$NODE"
    echo "\$ fractal node cost remaining $NODE"
    fractal node cost remaining "$NODE"
    echo "\$ fractal node cost breakdown $NODE (recorded for a node with children)"
    fractal node cost breakdown "$NODE"
    echo "exit $?"
    echo "\$ git log --format='%H %ad %an <%ae>%n  %s%n  %b' --date=iso-strict $NODE ^main"
    git log --format='%H %ad %an <%ae>%n  %s%n  %b' --date=iso-strict "$NODE" ^main
    echo "\$ git show --stat --format= $NODE"
    git show --stat --format= "$NODE"
    echo "\$ git -C $WT status --porcelain --untracked-files=all"
    git -C "$WT" status --porcelain --untracked-files=all
    echo "\$ git diff --stat main $NODE -- . ':(exclude).fractal' (the tracked difference the node branch carries, its seed aside)"
    git diff --stat main "$NODE" -- . ':(exclude).fractal'
    echo "\$ diff codex_config_before.toml codex_config_after.toml (the one permitted difference: the project-trust append keyed to the clone root)"
    diff "$OUT/codex_config_before.toml" "$OUT/codex_config_after.toml"
    echo "diff exit $?"
    echo "\$ headless.log: preflight, probe, unpriced, warn, Reconnecting, Malloc, budget lines"
    grep -n -i -E 'preflight|probe|unpriced|warn|Reconnecting|Malloc|budget' "$OUT/headless.log" | cut -c1-200
    echo "grep exit $?"
    echo "\$ headless.log: step and loop banner lines"
    grep -n -E '^(=== |--- Step)' "$OUT/headless.log"
    echo "\$ headless.log: step cost lines"
    grep -n -E '— [0-9.]+s, \$' "$OUT/headless.log"
    echo "\$ ls -la $ND/tmp $ND/memory"
    ls -la "$ND/tmp" "$ND/memory"
    echo "\$ wc -l products"
    wc -l "$OUT"/products/tmp/* "$OUT/products/frontier.md" 2>/dev/null
    echo "\$ Codex sessions under the node dir (the smallest session with no task is the startup preflight; its token count goes in the ledger's preflight cell as 'unknown, not zero (<n> tokens)')"
    python3 - "$ND" <<'PY'
import json, sys, glob, os
nd = sys.argv[1]
files = sorted(glob.glob(os.path.join(nd, '.codex', 'sessions', '**', '*.jsonl'), recursive=True))
for f in files:
    rows = 0; errors = 0; tasks = 0; models = set(); efforts = set(); first = None; last = None
    tot_in = tot_out = tot_cached = 0
    with open(f, errors='replace') as fh:
        for line in fh:
            rows += 1
            try:
                obj = json.loads(line)
            except Exception:
                continue
            ts = obj.get('timestamp')
            if ts:
                first = first or ts; last = ts
            payload = obj.get('payload') or {}
            t = payload.get('type') or obj.get('type')
            if t and 'error' in str(t).lower():
                errors += 1
            if t == 'task_started':
                tasks += 1
            if t == 'turn_context':
                models.add(payload.get('model')); efforts.add(payload.get('effort'))
            if t == 'token_count':
                info = payload.get('info') or {}
                tu = info.get('total_token_usage') or {}
                tot_in = tu.get('input_tokens', tot_in); tot_out = tu.get('output_tokens', tot_out); tot_cached = tu.get('cached_input_tokens', tot_cached)
    kind = 'preflight candidate' if tasks == 0 else 'step session'
    print(f"{os.path.basename(f)} [{kind}]: rows {rows}, {first} to {last}, task_started {tasks}, error-like rows {errors}, models {sorted(m for m in models if m)}, efforts {sorted(e for e in efforts if e)}, total tokens in {tot_in} (cached {tot_cached}) out {tot_out}")
PY
    echo "\$ python3 $OPS/classify_processes.py"
    python3 "$OPS/classify_processes.py"
    echo "classifier exit $?"
    echo "\$ memory reading (available memory, swap in use, swap-outs; no threshold applied)"
    bash "$OPS/memory_reading.sh"
    echo "== end $(date -u)"
} >"$OUT/end_records.log" 2>&1
python3 "$OPS/filter_log.py" --clone "$CLONE" --campaign "$CAMPAIGN" "$OUT/end_records.log" "$OUT/headless.log" "$OUT/codex_config_after.toml" "$OUT/products/frontier.md" "$OUT"/products/tmp/*
cat "$OUT/end_records.log"
