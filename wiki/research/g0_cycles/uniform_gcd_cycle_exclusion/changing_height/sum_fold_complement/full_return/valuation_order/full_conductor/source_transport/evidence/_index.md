---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence
desc: "Exact reset duals, analytic-tail bases, full-source reconstruction and cyclic correction controls."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:24:36Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py
```

Default and `--quick` have the same full coverage. The run normally takes minutes, uses only exact integers and `Fraction`, needs no optimizer or network, and reports failure with a nonzero exit including under `python -O`. It uses the shared `tools.Checker`; the utility checks raise on any failed obligation. No cached output is a premise.

## Proof certificates

`assets/transport_duals.json` contains 245 rational dual vectors for all cyclic rotation representatives of the 2,025 nonempty reset masks at $h=4,\ldots,10$. These vectors are proposed certificate inputs, not optimizer verdicts. `util/dual.py` regenerates each inequality system, checks complete mask coverage, signs, every coefficient inequality and the claimed lower bounds with exact fractions. It separately checks all 26,285 admissible finite fringe pairs through $n=4000$ and all seven exact tail bases. L2347 gives the source-to-system reduction, monotonicity in the exponent total and the analytic tail deduction.

`util/outgoing.py` checks 20,119 same-source unit and integral-J identities after exact W clearing, 5,471 eligible long-gap comparisons, and 1,455 h-at-most-two rational subcases with the actual forcing retained. It also checks all 98 least-power comparisons for $2\le n<100$ and the exact base at $n=100$, then tests prefix residues and source reconstruction on a deterministic sample of rational returns with explicit denominator clearing. L2346 proves the geometric estimate, monotone all-period tail and primitive-rank injectivity. The evidence does not independently verify L328 or Rhin's published Proposition.

## Exact source diagnostics and failures

`assets/forcing_controls.json` retains 118 literal positive $3x+f$ cycles, including twenty repeated sums. The input is the exact cycle and word, with $f,H,\gamma,k$ checked on replay; no discovery-search log is needed. `util/joint.py` verifies their literal closure, height, inverse grid, joint conductor, unit lattice, recurrence, block floors and applicable prefix bounds. `util/transport.py` checks all 123 high cuts and five applicable two-flag comparisons, plus 300 deterministic rational words. `util/flag_valuations.py` checks 19,969 copy pairs from deterministic saturated returns. These finite checks test the formulas; they do not extend their prose statements or sample unbounded forcing-one ordinary cycles.

`util/cyclic.py` reconstructs the H5 unequal-block examples, two orders of a five-block multiset, the H37/41-block family, and the actual d5 and d31 mixed walks. It uses the held public helper `wiki/research/g0_cycles/global_large_reversal_returns/evidence/util/terminal.py` only to construct the H37 block family, then checks the complete planes, quotients, signed corrections, denominators and every inverse phase. The H37 source is a rational fixture with nonintegral planes; it is distinct from the guarded H37 eligible-output denominator 616318177.

The H31 test consumes the complete return identity held with L1083: it checks its modular consequence $e_S=51896089837569,e_W=1$ and the strict interval $1<S<2$, but does not replay its 11,545,611 edges or supply independent standing. The H42 tests consume L2340's balanced source and verify the additional short exact comparisons showing failure of the new sign and primitive-sum transport relaxations. They do not regenerate that enormous source or change its actual-denominator qualifications.

All 118 literal controls also pass cyclic quotient reconstruction. Seven signed/multiplier controls are checked directly: positive $3x-1$ cycles through 5 and 17, positive $5x+1$ cycles through 13 and 17, and the negative $3x+1$ cycles through -1, -5 and -17. The local transition $(213,35)\mapsto(5,53)$ retains its literal valuations. The utilities do not write success assets or change source files.

These are author checks, with no independent verification tier. The uniform repeated-sum deduction is limited to the stated range $h\le10$ and retains the L328 and L2004 source qualifications; SC, SH, all-$h$ row-map exclusion and $E_{\min}$ remain open.

The fixed-sum residue implementation `util/prefix_graph.py` retains every candidate in the actual radius and transports its entire inverse grid. It replays the forcing-11 and forcing-137 small-radius controls, the forcing-25 two-copy and forcing-91 three-copy cycles, and the three specified forcing-five sum loops with least integral values 19, 187 and 347. Its rational-sum mode preserves the forcing-67 control with integral W=7 and nonintegral S=603/61; the ordinary mode rejects exactly that sum. These are complete graphs for the specified words only. They do not supply a uniform row-map theorem.
