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
  math/spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary \
  math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence \
  math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure \
  math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary \
  math/g1_tower/L614_supply_side_positional_saturation \
  math/spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem \
  math/spine_potential/L527_g1_tower_kill/leads/clearance_conditioned_wall \
  math/spine_potential/L527_g1_tower_kill/leads/whole_history_weld_escape \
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

## FIDELITY

Each command was bounded by `timeout 600` and its complete stdout is stored
under the matching stem:

```sh
for f in main family_kill entropy_wall n_tail carrier_weld_check; do
  timeout 600 python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/$f.py" \
    2>&1 | tee "$OUT/collision_firing_boundary_$f.out"
done
for f in main vacuity_probe slope_floor_probe; do
  timeout 600 python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/$f.py" \
    2>&1 | tee "$OUT/positional_height_complexity_fence_$f.out"
done
```

The five target drivers printed `52/0`, `118/0`, `15/0`, `25/0`, and
`26/0` checks/failures. The three source drivers printed
`76/6/0`, `25/2/0`, and `22/5/0` checks/mutations/failures.

## THMACD

All Python commands below were separately bounded; `mersenne_k2_construct`
and `atom_correlation` used `timeout 1200`, and the rest used `timeout 900`.

```sh
E="$PINROOT/math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/evidence"
for f in thmA_exact staircase_law deepening_reverse_tree hunt \
         one_bit_past_horizon witness_accounting; do
  timeout 900 python3 "$E/$f.py" \
    2>&1 | tee "$OUT/deficit_correlation_closure_$f.out"
done
for f in atom_correlation mersenne_k2_construct; do
  timeout 1200 python3 "$E/$f.py" \
    2>&1 | tee "$OUT/deficit_correlation_closure_$f.out"
done
timeout 120 clang++ -std=c++20 -O2 "$E/probe.cpp" -o "$SEED/tmp/deficit_probe" \
  2>&1 | tee "$OUT/deficit_correlation_closure_probe_compile.out"
timeout 900 "$SEED/tmp/deficit_probe" \
  2>&1 | tee "$OUT/deficit_correlation_closure_probe.out"
```

`orbitlib.py` is a library, not a standalone driver; the fresh scripts that
import it exercised it. The full outputs reproduce the N=16 conditional
checks, staircase tables, 238,074 reverse candidates, 65,536 steering cases,
1,341,398 pd anchors, 2,097,152 C++ seeds, and the two Mersenne constructions.
The atom output is also the source of a finding: several printed rows exceed
the page's unqualified five-percent summary.

## Spares

```sh
E="$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence"
timeout 900 python3 "$E/main.py" 2>&1 |
  tee "$OUT/undercut_clearance_dictionary_main.out"
timeout 900 python3 "$E/independent_converge_check.py" 2>&1 |
  tee "$OUT/undercut_clearance_dictionary_independent_converge_check.out"
timeout 900 python3 "$E/pd_block_chain.py" 2>&1 |
  tee "$OUT/undercut_clearance_dictionary_pd_block_chain.out"

timeout 900 python3 "$PINROOT/math/g1_tower/L614_supply_side_positional_saturation/evidence/main.py" \
  2>&1 | tee "$OUT/L614_main.out"

timeout 900 python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/evidence/main.py" \
  2>&1 | tee "$OUT/post_tape_entry_theorem_main.out"

E="$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/clearance_conditioned_wall/evidence"
timeout 900 python3 "$E/main.py" 2>&1 |
  tee "$OUT/clearance_conditioned_wall_main.out"
timeout 900 python3 "$E/bank_clause.py" 2>&1 |
  tee "$OUT/clearance_conditioned_wall_bank_clause.out"

timeout 900 python3 "$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/whole_history_weld_escape/evidence/main.py" \
  2>&1 | tee "$OUT/whole_history_weld_escape_main.out"
```

The preserved outputs end, respectively, with both undercut PASS lines,
`RESULT PASS`, `THEOREM W DRIVER PASS`, the wall PASS line,
`CHECKS=13 FAILURES=0`, and the whole-history PASS line.
