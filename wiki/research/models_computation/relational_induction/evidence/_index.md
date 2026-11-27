---
name: research/models_computation/relational_induction/evidence
desc: "Exact executable witnesses, bounded crossing screens and a complete finite endpoint-minimum calculation for L8230–L8236."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# research/models_computation/relational_induction/evidence

[[research/models_computation/relational_induction/_index|..]]

[[research/models_computation/relational_induction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

The default invocation runs the entire declared calculation. It uses integer
arithmetic and exact rational arithmetic, the shared Checker harness, and
checks that remain active under `python -O`. It installs nothing, reads no
scratch files, and needs no external data. Every input and finite search
range is specified in `main.py`; no cached success is used as evidence.

The checks cover:

- Native words, integer parameters and strict prices for
  [[theory/models_computation/relational_induction/L8231_guarded_run_merger/_index|L8231]]
  and [[theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_index|L8236]],
  plus the 32u+8 calibration, the two length-22 paired returns, the
  unequal-clock 32896 example, and the parameterized upper-path clause.
- Finite inverse-tree calibrations of
  [[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|L8230]].
  Its arbitrary-length conclusion is proved in prose, not by this search.
- The exact small potential table, the universal tail inequality and
  finite coefficient calibrations for
  [[theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_index|L8232]]
  and [[theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_index|L8233]].
- Regeneration of both declared bounded
  [[research/models_computation/relational_induction/crossing_grammar|crossing screens]],
  including every integer anchor up to the proved bound, actual resolution
  of its signed orbit, exact ternary guards, unchanged original prices,
  and independent native forward replay of every retained clause on a
  positive CRT representative. This is finite coverage data only.
- Twenty exact same-center refill witnesses for
  [[theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_index|L8234]],
  including second runs of length 100, with every physical prefix compared
  to the unchanged source.
- The complete finite all-head calculation for
  [[theory/models_computation/relational_induction/L8235_fixed_exit_minimum/_index|L8235]]:
  all positive h<27291 are followed to previously settled tails ending
  in the actual cycle {1,2}, with 32788 forbidden at every step. An
  unresolved cycle, a time cap or a hit at 32788 fails the check. The
  calculation settles 43207 states using 43205 new transitions, with
  peak 53179010. This proves an all-clock assertion for the stated finite
  set of heads, rather than testing incoming words up to a cutoff.
- The two-center switches, unpaid first donors, bounded failed repair,
  finite series and top-bit examples in
  [[research/models_computation/relational_induction/failures|the failure analysis]].
- Disjoint actual native cycles at m=3 for the 3x-1 and 5x+1 controls.

The prose proofs carry the universal parameterized statements. The evidence
does not prove Collatz convergence, a complete residual grammar, a global
well-founded trace condition, or an infinite nonconvergent integer orbit.
