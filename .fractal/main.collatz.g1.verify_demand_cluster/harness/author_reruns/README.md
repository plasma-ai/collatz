# Frozen author-evidence reruns

All sources were extracted from commit
`879fe71bb18eb0f708ab72ddedf2da16f55613b9` under
`<seed>/tmp/pin`. The commands below were run from the repository root with
`ROOT="$PWD"`, `SEED="$ROOT/.fractal/main.collatz.g1.verify_demand_cluster"`,
`PINROOT="$SEED/tmp/pin"`, and `OUT="$SEED/harness/author_reruns"`.
Each stdout file beside this README is the printed result read during the run;
the JSON under `generated/` is convenience output and carries no independent
weight.

Recreate the frozen source tree, path-scoped, before rerunning:

```sh
rm -rf "$PINROOT"
mkdir -p "$PINROOT"
git archive 879fe71bb18eb0f708ab72ddedf2da16f55613b9 \
  math/spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall \
  math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate \
  math/spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure \
  math/lemmas.md | tar -x -C "$PINROOT"
```

- Descriptive wall:
  `python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/evidence/main.py" "$OUT/generated/descriptive_axis_wall_results.json" 2>&1 | tee "$OUT/descriptive_axis_wall_main.out"`
- Psi lock:
  `python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/psi_lock_on_real_orbits.py" "$OUT/generated/psi_lock_on_real_orbits.json" 2>&1 | tee "$OUT/psi_lock_on_real_orbits.out"`
- Cell-word lift digits:
  `python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/seed_digits_of_cell_words.py" "$OUT/generated/seed_digits_of_cell_words.json" 2>&1 | tee "$OUT/seed_digits_of_cell_words.out"`
- Strip membership/defect:
  `python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/strip_gap_probe.py" "$OUT/generated/strip_gap_probe.json" 2>&1 | tee "$OUT/strip_gap_probe.out"`
- Strip complexity:
  `python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/strip_complexity_quadratic.py" "$OUT/generated/strip_complexity_quadratic.json" 2>&1 | tee "$OUT/strip_complexity_quadratic.out"`

The preserved tails read respectively `CHECKS=33 FAILURES=0`,
`CHECKS=5 FAILURES=0`, `CHECKS=7 FAILURES=0`,
`CHECKS=13 FAILURES=0`, and `CHECKS=8 FAILURES=0`.
