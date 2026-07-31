---
name: breach_test_sh_forensics
desc: Exact forensic record and one-command recheck for the foreign test.sh residue.
tags: [independence]
sources: []
created: 2026-07-31T03:04:30Z
updated: 2026-07-31T03:18:53Z
---

# breach_test_sh_forensics

The worktree contained a commissioning-side edit to
`.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh` that is absent from
the node's init commit. The verifier did not alter, stage, restore, or commit
this file. See "Resolution" below for how the residue left the working tree.

## Exact diff

Command:

```sh
git diff -- .fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh
```

Output:

```diff
diff --git a/.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh b/.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh
index a74f91a3..9faa1797 100755
--- a/.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh
+++ b/.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh
@@ -1,7 +1,23 @@
 #!/usr/bin/env bash
 set -euo pipefail
 
-# Run the node's test suite; exit 0 on success, non-zero on failure
-# -----------------------------------------------------------------
+# The verify steward's gate battery -- read-only against math/ (the report
+# and harness are this node's only write surface; math/ is out of
+# jurisdiction, so nothing here regenerates or writes it).
+# Pinned absolute interpreters -- bare python3 is the 3.9-SyntaxError trap.
+# -----------------------------------------------------------------------------
+PY=/Users/aturner/.pyenv/versions/plasma/bin/python
+TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
+WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki
 
-# No-op by default; extend per node with the project's test command.
+cd "$(git rev-parse --show-toplevel)"
+
+# Read-only checks: pending changes these report are parked findings for the
+# outbox line, never writes.
+$WIKI update --path math --check || echo "PARKED FINDING: math wiki pending changes (read-only; not this node's write)"
+$WIKI lint --path math
+
+$TOOLS ledger --check
+$TOOLS reflint
+
+echo "gate battery: all green"
```

## Blob identities and sizes

For
`P=.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh`, the commands and
printed values are:

```text
$ git rev-parse "HEAD:$P"
a74f91a30c0960da4714ea2eab99e97d9a54079c
$ git hash-object "$P"
9faa1797a2ffc8150be9a474cee733ab63a288b6
$ git cat-file -s "HEAD:$P"
245
$ wc -c < "$P"
912
```

Thus the committed blob is
`a74f91a30c0960da4714ea2eab99e97d9a54079c` (245 bytes), while the
working-tree blob is `9faa1797a2ffc8150be9a474cee733ab63a288b6`
(912 bytes).

## Timeline

- `git show -s
  --format='commit=%H%ncommitted_at=%cI%nauthored_at=%aI' HEAD` printed init
  commit `249916117792064388265be0db3af92afaad29ca`, committed and authored at
  `2026-07-30T20:57:47-06:00` (`2026-07-31T02:57:47Z`).
- `stat -f 'mtime=%Sm' -t '%Y-%m-%dT%H:%M:%S%z' "$P"` printed
  `mtime=2026-07-30T20:58:14-0600` (`2026-07-31T02:58:14Z`), 27 seconds after
  the init commit and about three seconds after commissioning start.
- `fractal node activity --limit 20 --json` printed node initialization at
  `2026-07-31T02:56:01.910Z`, commissioning start at
  `2026-07-31T02:58:10.904Z`, run start at `2026-07-31T02:58:11.733Z`, and
  iteration start at `2026-07-31T02:58:11.897Z`.

The timestamps locate the modified bytes after the init commit and essentially
at commissioning start. They support the classification as uncommitted
commissioning-side seed residue; they do not identify a human or process that
wrote the file.

## Recheck

Run from the worktree root:

```sh
set -euo pipefail
P=.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh
COMMITTED_EXPECTED=a74f91a30c0960da4714ea2eab99e97d9a54079c
BREACH_EXPECTED=9faa1797a2ffc8150be9a474cee733ab63a288b6
committed_now="$(git rev-parse "HEAD:$P")"
working_now="$(git hash-object "$P")"
printf 'committed_now=%s\nworking_now=%s\n' "$committed_now" "$working_now"
if [[ "$committed_now" != "$COMMITTED_EXPECTED" ]]; then
  echo "REFERENCE MOVED"
  exit 2
elif [[ "$working_now" == "$BREACH_EXPECTED" &&
        "$working_now" != "$committed_now" ]]; then
  echo "BREACH PRESENT"
elif [[ "$working_now" == "$committed_now" ]]; then
  echo "BREACH CLEARED"
else
  echo "BREACH CHANGED"
  exit 3
fi
```

## Resolution (iteration 80.2)

The residue is no longer uncommitted. The fractal harness's end-of-iteration
auto-commit `cfd03d9c560ed0481882fc13284c3906ac9c95e6` ("iteration 80.1
(auto)", 2026-07-31T03:16:31Z) swept the working-tree `test.sh` bytes into the
node's branch — a mechanical harness sweep, not a keystroke of this node (the
node's own 80.1 commit `0a512cae` was seed pages only). The recheck above now
prints `committed_now=9faa1797a2ffc8150be9a474cee733ab63a288b6` =
`working_now` and exits at "REFERENCE MOVED": `HEAD:$P` is the former breach
blob, and the working tree matches HEAD.

Disposition at 80.2: every PREPARE blind check is green (committed-clean, no
merges, merge-base unmoved at the pin, pin resolves, archive extracts,
subscriptions empty, inbox 0 total), and cause probes show only the harness
sweep of commissioning-side seed bytes confined to this node's own scripts
dir. Recorded and proceeded through; informational update radioed to the
commissioning parent, which retains the KILL/STOP lever. The committed battery
itself is inert for the blind: read-only gate checks, no adjudication content,
and all lot reads go through the pin, never any working tree.
