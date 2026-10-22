---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence
desc: |
  Exact signed rows, three-run constructions, binomial cancellations,
  nonnegative-recurrence controls and finite checks of explicit prices.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence/main.py|main.py]]: ...

***

The entry point [main.py](main.py) checks the exact finite
controls used by the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed
selection attack]],
[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]],
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]]
and [[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]].
These are author checks, with no independent-review standing.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence/main.py
```

Default and `--quick` have identical coverage and write no files.
The calculation takes a few seconds, uses exact integers and
rationals, and fixes python-flint to one thread. It uses explicit
checker predicates, which remain active under Python optimization.

The [retained row](assets/signed_cone_row.json) contains the
complete 64-bit word, exact P,Q arrays and finite parameters.
Only its first 63 transitions define the 64 coefficients.
The last bit is retained for identity with the original control;
it is not silently used as an extra contact equation. The
checker verifies contact, primitive gcd, height, weighted norm,
normalized integer-kernel scaling and the lack of a repeated
22-bit factor. It checks the row directly, without running
the linear program used to discover it.

The other inputs are formula-defined in the entry point:

- A constant word with a high-multiplicity binomial factor,
  showing why the original and reduced full-interval tests differ.
- Two delayed-pulse words with periods (5,6) and (6,7),
  including their first forbidden transition and all gcd prices.
- The three-run words at M=64,65,96,1928, their sparse
  primitive rows, exact contact, N(Q)=6, full relative margin
  and radius-1/7 cone. The last is the actual n=11 window.
  The M=64 case also checks the exact attaining row for the
  radius-1/2 norm minimum and its complete gcd removal.
- A deterministic de Bruijn cycle at the actual n=11 scale,
  which defeats the nonnegative-recurrence restriction.
- Exact logarithmic upper bounds for product coverage at
  n=24,32,64 and for arbitrary rational-divisor coverage at
  n=128,256,512. These do not allocate the corresponding
  huge windows or enumerate their words. Selected binomial
  factorizations check the integral norm-divisibility input.
- Three explicitly nonbinary continuous-ratio controls,
  with M=4,16,64, checking their wrong real sign, low degree,
  allowed height and positive prefix ratios in [1,2].

The [runtime closure](assets/runtime_closure.json) names every
loaded repository module, the retained JSON input, external
module names and the environment files. The checker has no
private path, optimizer output or scratch dependency. All
formula-generated words and rows can be reconstructed from
the entry point after removal of temporary files.

The unbounded conclusions are the written proofs. No recurrence
census, root search, optimizer success or finite parameter range
is promoted to a universal selection theorem.
