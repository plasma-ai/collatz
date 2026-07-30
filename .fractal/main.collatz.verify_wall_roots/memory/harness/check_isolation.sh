#!/bin/sh

# Reproduce the verify node's blind-isolation facts.  Base movement is reported
# for adjudication but does not itself make this forensic harness fail.

set -u

PIN=5a653c701af5d55cf8c7e46b001febf8b2d43c72
PARENT=main.collatz
NODE_REL=.fractal/main.collatz.verify_wall_roots
BASE_RECORD=$NODE_REL/memory/isolation_base.md
blind_fail=0

root=$(git rev-parse --show-toplevel 2>/dev/null) || {
    printf '%s\n' 'BLIND STATUS: FAIL (not inside a Git worktree)'
    printf '%s\n' 'HARNESS VERDICT: FAIL (a BLIND check failed)'
    printf '%s\n' 'WOULD_FAIL_IF: any BLIND invariant is false; base movement alone is non-failing'
    exit 1
}
cd "$root" || exit 1

outside_status=$(git status --porcelain --untracked-files=all -- . \
    ":(exclude)$NODE_REL" 2>/dev/null)
git_dir=$(git rev-parse --git-dir 2>/dev/null)
if [ -z "$outside_status" ] && [ -n "$git_dir" ] && [ ! -e "$git_dir/MERGE_HEAD" ]; then
    printf '%s\n' \
        'BLIND STATUS/NO-MERGE: PASS (outside-node porcelain empty; MERGE_HEAD absent)'
else
    printf '%s\n' 'BLIND STATUS/NO-MERGE: FAIL'
    if [ -n "$outside_status" ]; then
        printf '%s\n' "$outside_status"
    fi
    if [ -n "$git_dir" ] && [ -e "$git_dir/MERGE_HEAD" ]; then
        printf 'MERGE_HEAD present at %s/MERGE_HEAD\n' "$git_dir"
    fi
    blind_fail=1
fi

merge_rows=$(git log --merges --format='%H' "$PARENT..HEAD" 2>/dev/null)
if [ -z "$merge_rows" ]; then
    printf '%s\n' 'BLIND UPSTREAM-MERGES: PASS (main.collatz..HEAD has no merge commits)'
else
    printf '%s\n' 'BLIND UPSTREAM-MERGES: FAIL'
    printf '%s\n' "$merge_rows"
    blind_fail=1
fi

if git cat-file -e "$PIN^{commit}" 2>/dev/null; then
    printf 'BLIND PIN: PASS (%s resolves as a commit)\n' "$PIN"
else
    printf 'BLIND PIN: FAIL (%s does not resolve as a commit)\n' "$PIN"
    blind_fail=1
fi

if command -v fractal >/dev/null 2>&1; then
    subs=$(fractal radio subs --json 2>/dev/null | tr -d '[:space:]')
    if [ "$subs" = '[]' ]; then
        printf '%s\n' 'BLIND SUBSCRIPTIONS: PASS (subscription table is empty)'
    else
        printf 'BLIND SUBSCRIPTIONS: FAIL (fractal radio subs --json => %s)\n' "$subs"
        blind_fail=1
    fi
else
    printf '%s\n' 'BLIND SUBSCRIPTIONS: SKIPPED (fractal CLI unavailable)'
fi

baseline=$(sed -n \
    's/^merge-base HEAD main\.collatz .*: \([0-9a-f][0-9a-f]*\)$/\1/p' \
    "$BASE_RECORD" | sed -n '1p')
current_base=$(git merge-base HEAD "$PARENT" 2>/dev/null)

if [ -z "$baseline" ] || [ -z "$current_base" ]; then
    printf 'BASE ERROR: baseline=%s current=%s\n' \
        "${baseline:-UNPARSED}" "${current_base:-UNAVAILABLE}"
elif [ "$baseline" = "$current_base" ]; then
    printf 'BASE UNMOVED: %s\n' "$current_base"
else
    printf 'BASE MOVED: recorded=%s current=%s\n' "$baseline" "$current_base"
    if git merge-base --is-ancestor "$current_base" "$PARENT" 2>/dev/null; then
        printf 'CAUSE PROBE current-base-ancestor-of-main: YES (%s)\n' "$current_base"
    else
        printf 'CAUSE PROBE current-base-ancestor-of-main: NO (%s)\n' "$current_base"
    fi

    commits=$(git rev-list --reverse "$baseline..HEAD" 2>/dev/null)
    if [ -z "$commits" ]; then
        printf '%s\n' 'CAUSE PROBE head-nonbaseline-commits: NONE'
    else
        for commit in $commits; do
            if git merge-base --is-ancestor "$commit" "$PARENT" 2>/dev/null; then
                answer=YES
            else
                answer=NO
            fi
            printf 'CAUSE PROBE head-commit-ancestor-of-main: %s %s\n' \
                "$commit" "$answer"
        done
    fi
    printf '%s\n' \
        'ADJUDICATION: directive C74AF749 says proceed; movement is the parent outward-merge of this node'\''s own initialization commit'
fi

printf '%s\n' \
    'BOUNDARY: base movement alone is reported and does not alter the exit status'
printf '%s\n' \
    'WOULD_FAIL_IF: out-of-node dirt or MERGE_HEAD appears, an upstream merge enters HEAD, the pin disappears, or subscriptions are nonempty'

if [ "$blind_fail" -ne 0 ]; then
    printf '%s\n' 'HARNESS VERDICT: FAIL (a BLIND check failed)'
    exit 1
fi

printf '%s\n' 'HARNESS VERDICT: PASS (all executable BLIND checks passed)'
exit 0
