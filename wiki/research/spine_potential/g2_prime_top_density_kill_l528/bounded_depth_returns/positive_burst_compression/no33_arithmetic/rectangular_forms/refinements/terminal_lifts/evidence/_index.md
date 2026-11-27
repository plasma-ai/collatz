---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence
title: "Exact evidence for terminal lifts"
desc: "Reconstructs integral tag images, finite paid repairs, characteristic-two and dominance counterexamples, and complete canonical and adjugate prices."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# Exact evidence for terminal lifts

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/main.py|main.py]]: ...

***

Run the following from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/main.py
```

The entry point uses Python exact integers and fractions and single-threaded
python-flint. Default coverage is all 4672 local words at $n=2,3,4$;
forward recurrences through $n=32$; complete polynomial relations for
the retained Thue-Morse and period-ten tests through $n=12$; the exact
degree-four obstruction and degree-five repair; the actual canonical
order-32 pair; Gaussian examples at $n=25,32,40$; and both order-24
adjugate degree failures with their actual evaluated heights; and the
order-four nonsmooth quotient and shifted-generator entry examples.
Expected runtime is below five minutes and memory below 4 GiB.
`--quick` reports reduced coverage as its module docstring specifies.

`assets/mod2_lift.json` holds the exact nine-bit word, the characteristic-two
polynomials and an integral degree-five repairing vector. The checker
reconstructs both coefficient matrices and independently multiplies both
vectors. Other inputs are the explicit deterministic words and orders in
the entry point; required objects are recomputed, not read from success logs.
The binary words are local diagnostics, never ordinary-orbit witnesses.

`util/forward.py` implements integral formal recursion;
`util/tagged.py` carries the tag through unit substitutions and computes
its exact residual image ideal. `util/tagged_rref.py` constructs integral
odd seeds, preserving rational-elimination denominators before primitive
normalization; its seeds are not asserted to span the saturated kernel.
`util/mod2.py` performs exact weak-Popov reduction, whose lower degree
information is used only to suggest a lift. `util/adjugate.py` retains
the full determinant and common polynomial divisor. `util/canonical.py`
reconstructs the original pair and proves the infinite-tail valuation
by an exact finite domination check. `util/gaussian.py` verifies the
specified members of the analytic counterfamily.

Every failed obligation exits nonzero, including with `python -O`.
The full author replay, including the optimized-Python run, reports
`ALL CHECKS PASS (9 checks)`; the optimized run took 216 seconds.
This is not an independent mathematical review.
Finite checks supplement the proofs and refutations linked from the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/_index|mathematical account]]. They do not supply the missing cofinal terminal height.
