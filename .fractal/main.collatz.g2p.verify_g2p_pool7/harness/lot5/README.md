# Lot 5 independent L582-record audit

This preserved leg audits the record at frozen commit `9b36b5b9` and
reproduces all four mathematical clauses by primitives disjoint from both
committed routes:

- author: Cartesian word enumeration, full-order brute-force logarithm,
  descent to 1;
- pooled verifier: residue-first cylinders, BSGS, closed-form tail maximum;
- this leg: ones-count compositions, ternary digit lifting in the
  (3)-power group, and direct tail iteration until an actual repeated state
  certifies the infinite remainder.

It also checks the record defect directly: the card admits that its grading
record is incomplete, `evidence/verify/` contains no adopted verdict-bearing
report, and no second grader is named. All decision arithmetic is exact Python
integer arithmetic; the script uses only the standard library.

From the worktree root:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool7
mkdir -p "$NODE/tmp/lot5_pin"
git archive 9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -xf - -C "$NODE/tmp/lot5_pin"
/usr/bin/python3 "$NODE/harness/lot5/independent_l582_record.py" \
  --root "$NODE/tmp/lot5_pin" --max-length 9 --sample-length 12 \
  > "$NODE/harness/lot5/independent_run.log"
cat "$NODE/harness/lot5/independent_run.log"
```

The exhaustive fence is 1,013 nonzero words through length 9; the universal
claim still rests on the re-derived algebra, not extrapolation. The direct
tail loop stops only after the deterministic terminal state repeats; thereafter
the valuation term repeats while the score loses (2p) per period (p).

Mutation tooth (must exit 1 at a true-orbit parity mismatch):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool7
/bin/sh -c '/usr/bin/python3 "$0/harness/lot5/independent_l582_record.py" --root "$0/tmp/lot5_pin" --max-length 2 --sample-length 3 --mutate-carry > "$0/harness/lot5/mutation_carry.log" 2>&1; test "$?" -eq 1' "$NODE"
cat "$NODE/harness/lot5/mutation_carry.log"
```

The preserved target-gate records are `author_gate.log`, `keeper_gate.log`,
`record_audit.log`, `table_compare.log`, and `keeper_negative.log`. Recreate
all target inputs from committed bytes (the directories printed by `mktemp`
are scratch only):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool7
RERUN=$(mktemp -d "$NODE/tmp/lot5_target.XXXXXX")
mkdir -p "$RERUN/current" "$RERUN/original" "$RERUN/record"
git archive 9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -xf - -C "$RERUN/current"
git archive dc7eab8c759a9aad567565a1301e03056373abae | tar -xf - -C "$RERUN/original"
git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 | tar -xf - -C "$RERUN/record"
BASE="$RERUN/current/math/g2_divergence/div/L582_finite_word_convergent_completion"
/usr/bin/python3 "$BASE/evidence/main.py" | tee "$NODE/harness/lot5/author_gate.log"
/usr/bin/python3 "$BASE/evidence/verify/verify_l582.py" --root "$RERUN/original" \
  --max-length 10 --jsonl "$RERUN/table.jsonl" | tee "$NODE/harness/lot5/keeper_gate.log"
cmp "$RERUN/table.jsonl" "$BASE/evidence/verify/completion_table.jsonl"
/usr/bin/python3 "$BASE/evidence/verify/audit_record.py" --repo-root . \
  --root "$RERUN/record" --commit 97dee8c3ceefca73a2079e4a4250a6d240d02449 \
  | tee "$NODE/harness/lot5/record_audit.log"
```
