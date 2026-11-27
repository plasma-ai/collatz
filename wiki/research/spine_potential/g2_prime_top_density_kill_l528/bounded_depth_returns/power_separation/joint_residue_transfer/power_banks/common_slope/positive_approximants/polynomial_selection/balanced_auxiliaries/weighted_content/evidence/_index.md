---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/evidence
title: "Exact weighted-content evidence"
desc: "Regenerates the unchanged degree-filtered fixtures, all primitive contents, singular transport, paid weighted kernels, trace perturbations and all literal guards."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Exact weighted-content evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/evidence/main.py|main.py]]: ...

***

This is finite exact evidence for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/_index|conditional weighted-content sketch]] and L11065--L11071.
The proofs on the claim pages, not successful finite output, justify their
infinite conditional statements. The missing source-selection theorem is not
checked or asserted.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/evidence/main.py
```

The deterministic full run uses Python integers, `Fraction`, `python-flint`
and the repository `Checker` harness, one CPU, and normally takes several
minutes. There is no reduced mode. `--output-dir` selects disposable products;
by default they go to ignored `output/`. Every obligation remains active under
`python -O`, and any failed check exits nonzero. Each run starts with an empty
working directory, regenerates dependencies, and never uses cached success.
All source inputs are exact constants in `util/` or the existing
`polynomial_selection/evidence/assets/positive_pairs.json` in the ancestor
owner. No local workspace file is needed.

The driver first replays all thirteen degree-filtered probes and their declared
coverage. The joint-image helper uses the same fresh output directory as the
joint-probe helper. No mathematical predicate, input word, source, guard or
coverage count changes.

| fixture | prime rows through degree 128 | original 128-digit coverage |
| --- | ---: | ---: |
| Thue-Morse | 50 | 29 |
| LCG seed 1 | 86 | 44 |
| actual complete-digit T1, $y_0=1$ | 88 | not a held 128-digit source |
| actual GE, 18 digits | 7 | exactly its finite guard |
| literal $9/8$, word $01101001$ | 3 | eight normalized transitions |
| literal $2187/2048$, same word | 3 | eight normalized transitions |

The original 73 covered evaluations are unchanged. Longer TM/LCG words are
formal calibration only; their values at a small formal center are not paid
values for a held ordinary source. Complete gcds of **all** maximal minors
are computed by the integer column-image lattice for all 237 retained rows,
and checked independently against the primitive coefficients and removed-row
determinant expansion. Actual source evaluations and contact are replayed.

Further stages check the following exact finite domains:

- Division-free determinant, bordered-state and polynomial exchanges, including
  109 zero pivots among 495 polynomial exchanges, and explicit exterior minors
  at orders 3,5,8. The corrected bare-price witness has a rational source interval.
- The triangle majorant through order 32, with every singular restart charged;
  full primitive Gram/exterior products near orders 32,64,128; actual GE order 7;
  and trace orders 30,126. Products reproduce both the primitive squared norm
  and the homogeneous squared evaluation exactly.
- Saturated T1 source-zero lattices at $h=120$, seven $K$ values from 70 to 118;
  periodic last-minimum constructions of periods 17,31,61,127,251,503; and the
  exact free-shift counterexample. All image indices and quotient contents stay in.
- All 256 eight-macro fixtures of **each** additional literal language, with
  $h=4,K=3$ span tests. Each bank has 156 full-rank windows. The ninth literal
  macro guards an endpoint and is not a ninth normalized transition. The
  unchanged displayed sources are 61132856 and 1701280529502199655554463744.
- Paid-zero weighted banks before real-root quotient tests: actual T1 at
  $(40,32),(80,64),(120,96)$; moment-constrained T1 and GE banks; actual GE at
  $(8,4)$ and its five longer guarded windows; formal TM/LCG comparisons at
  $(60,42)$ for all three parameter pairs. All prices are rational and every
  actual paid row is checked to be source-zero.
- Real-evaluation kernels on actual T1 and GE and formal TM/LCG banks; the
  image of the geometric integer charge is checked, not omitted.
- Trace families for $m=3,4,5,6,7$, checking complete multiplicative field
  orbits, trace correlations, full cofactor content, prime selection and
  finite ordinary GE literal guards. The order-14 word supplies the exact
  local-contraction counterexample without constructing its enormous matrix.
- All 2622 full-rank binary $2\times3$ and $3\times4$ matrices; all terminal
  digit perturbations $t=0,1,2,4,8$ smaller than each trace order; exact squared
  coefficient bounds; and binary ranks of held selected TM/LCG and actual T1/GE.
- One finite GE source for both nested trace stages $h=2,126$, all 254 normalized
  transitions and their shortcut bits, both complete contents and unpaid prices.
- The odd second-difference counterexample, paid common factors of multiplicity
  one through eight, Fibonacci periods through $k=14$, and the formal rectangular
  $K$ sweep. None changes an actual original's permitted future.

No successful stage excludes GE_bin, either positive literal infinite language,
positive signed cycles, native five, or an arbitrary H2 source. No external height
theorem, independent review or Lean verification is claimed.
