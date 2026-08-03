---
name: spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/t16_salvage
desc: |
  T16 shared-nothing verification: exhaustive prefix residues versus the
  deposit ledger and tape carry, exact critical-shell paths, raw-column and
  forecast agreement, the reduced v-ledger and run prices, cross-artifact
  validation, and five discriminating independent mutation witnesses
  (three further recorded witnesses are vacuous as written).  Finite evidence
  only; no forecast-site nonstabilization theorem.
tags: []
sources: []
created: 2026-08-01T08:33:38Z
updated: 2026-08-01T08:33:38Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/t16_salvage

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/t16_salvage/independent_check.py|independent_check.py]]: Shared-nothing exhaustive-cylinder check for the deposit ledger, tape carry, Phi/A1, critical paths, raw carry, and forecast site; three discriminating internal mutation witnesses (a fourth records a constant fact, not a discriminant).

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/t16_salvage/v_ledger_check.py|v_ledger_check.py]]: Orbit-side reduced-coordinate check for the depth-one/depth-two maps and exact maximal-run valuations; two discriminating mutation witnesses (two further recorded witnesses are tautological as written).

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/t16_salvage/validate_artifacts.py|validate_artifacts.py]]: Cross-check the primary and independent JSON records, their provenance stamps, shared critical count, pool8 pair, and mutation reports.

***

## Audit verdict

The T16 clauses survived an author-side refutation pass and remain **candidate
proofs awaiting adversarial audit, tier 0**.  No tier promotion is asserted.
The press points were the depth-one A1 base case, legality of the two exact
critical-shell count paths, grammar independence of the raw-column invariant,
each arrow in the restricted-kill/support/Phi/residue/forecast chain, the T8
two-window distinction, and the mapped margin inequality.

One abandoned-checker defect was found and repaired: its redundant certificate
`3^7*2^4>2^14` proves only `log_2(3/2)>3/7`, not `>4/7`.  The written proof had
the correct `(3/2)^7>16`; `independent_check.py` now checks the discriminating
integer form `3^7>2^11`.  The audit also made the forced initial seed digit in
the A1 induction explicit and marked the `{1,2}` ledger as a scope extension of
the source lead’s `{2,3}` theorem.

The earliest open implication is unchanged: on every adaptive aperiodic
strictly-supercritical gap-one word, the canonical forecast must disagree with
the prescribed letter cofinally.  Restricting those disagreements to gap sites
is literal GAP B.  The scripts do not and cannot prove that limit statement.

## Re-run

All scripts accept an output destination; use a scratch directory from the
worktree root.  With `route` set to this route directory and `out` to a scratch
directory:

```sh
python "$route/evidence/util/deposit_ledger_probe.py" \
  --run-stamp audit --output "$out/deposit.json"
python "$route/evidence/util/t16_run_mutations.py" \
  --run-stamp audit --output-dir "$out/mutations"
python "$route/evidence/util/pool8_counterexample_check.py" \
  --run-stamp audit --output "$out/pool8.json"
python "$route/evidence/verify/t16_salvage/independent_check.py" \
  --run-stamp audit --output "$out/independent.json"
python "$route/evidence/verify/t16_salvage/v_ledger_check.py" \
  --run-stamp audit --output "$out/v_ledger.json"
python "$route/evidence/verify/t16_salvage/validate_artifacts.py" \
  --run-stamp audit \
  --deposit "$out/deposit.json" --pool8 "$out/pool8.json" \
  --mutations "$out/mutations/summary.json" \
  --independent "$out/independent.json" \
  --v-ledger "$out/v_ledger.json" --output "$out/validation.json"
```

Standard-library Python only.  The primary mutation battery requires 5/5
teeth to fire; the two independent paths carry five further genuinely
discriminating witnesses (three additional recorded witnesses are vacuous as
written and carry no discriminating weight).
