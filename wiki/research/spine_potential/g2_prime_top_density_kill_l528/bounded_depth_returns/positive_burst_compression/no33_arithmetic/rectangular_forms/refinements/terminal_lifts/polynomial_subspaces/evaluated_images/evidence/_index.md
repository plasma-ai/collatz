---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence
title: "Exact evidence for the evaluated images"
desc: "Portable exact replays of native image certificates, selected parity, finite counterprofiles and the complete clearing costs."
tags: []
sources: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T08:00:11Z
---

# Exact evidence for the evaluated images

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/produce.py|produce.py]]: ...

***

Run the complete check from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/main.py
~~~

The full check uses Python integers, integer polynomials and matrices from
python-flint. It runs in under one minute on the recorded inputs with a
4 GiB ceiling; no parallel workers, external downloads or Lean are used.
The optional --quick flag has the same coverage. No input or output file
is written by the checker. Every obligation remains active under Python
optimization. Decimal logarithms are printed for description; exact integer
inequalities decide every bound.

## Exact inputs and provenance

The assets/unit_*_witness.json files contain original integral polynomial
coefficients and their evaluated integer images, for the fixed Thue–Morse
and period-ten words and the exact $n,M,c,L$ of
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|the finite table]].
They were obtained by the optional unit-elimination producer described
below. Discovery timings and success labels are absent from the retained
inputs. No accepted conclusion relies on a reduced-basis heuristic.

Each image preimage is checked in every original polynomial row,
evaluated with all of $9^L$, and tested against the specified odd character
and $R_n$. The gcd of all maximal image minors gives its index in the
primitive saturation. Index one proves that the contained sublattice is
the full image and the full specialized kernel.

At Thue–Morse degree 45, an extra check fixes the complete coefficient
kernel: the original coefficient matrix has rank at least its width
minus two modulo the prime 1000003, and the two exact null vectors have
maximal-minor gcd one. They therefore form the full integral polynomial
kernel. Its evaluated image index is consequently exact even though it
is larger than one. The residual_tm_6_169_witness.json file contains
three exact degree-169 relations, including the odd vector with free
constants $(1,0)$; it certifies nonmembership in the shifts of the
degree-45 kernel, not a complete degree-169 coefficient basis.

At period ten, the rank-four integer kernel, modulo-eleven derivative
restriction and degree-120 preimages determine the image exactly by
L11431. The small period10_index11_witness.json also retains the explicit
kernel basis and derivative data; the checker reconstructs and verifies
the mathematics. A proper odd index is not silently saturated away.

Two inputs remain with their existing owners rather than being copied:
the parent polynomial-subspace evidence asset
filtered/derivative_0011010011010.json supplies the permanent index-seven
control; the sibling integral_graphs/degree_and_folding evidence asset
input_tm_12_170.json.gz supplies the fixed Thue–Morse order-12 odd vector.
The checker resolves these paths relative to its own owner and verifies
their original equations and complete integer evaluations.

## Recomputed finite obligations

The other tests reconstruct their inputs from the explicit formulas:

- The actual order-24 tropical counterprofile, all row ties, the odd
  tropical target and the strict integer covolume inequality.
- The primitive consecutive order-24 vector, its complete prime cores,
  and the separate local-vector rescaling. Order 36 checks only the
  finite failure of its primitive consecutive vector to be paid.
- The zero/one Gaussian identities and their complete specializations
  at denominators 9 and 25; the one-bit rank-24 pivot update; the fixed
  packet's eventual zero window at the original anchor $M=18n$.
- The declared graph multiplier degrees 72, 474, 3083 and 9574 at
  Thue–Morse orders 6, 12, 24 and 36, with exact scalar payment verdicts.
  These are declared assignment-degree bounds, not optimal degrees.
- Division by the common evaluation factor, its height contraction,
  and the counterexample to obtaining a prescribed odd coordinate
  merely from nonzero evaluation.
- The reflected and multiplier-five cycles and exact inequalities
  underlying the original-source margin comparison.

These tests certify the stated finite inputs. They give no uniform
odd-class bound, no cofinal acquisition theorem and no solution of L528.
The general odd-index and paid-window arguments are exposed in their
proof pages; finite checks do not substitute for those proofs.
All checking here is by the author and confers no independent tier.

## Optional discovery

The retained produce.py builds the complete coefficient equations,
eliminates unit pivots integrally, saturates the residual kernel,
reconstructs every polynomial coefficient and reduces its actual image.
Unimodular transformations and original equations are checked. For example:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/produce.py tm 6 46 --output wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/output
~~~

The required --output names disposable working storage; use the ignored
evidence/output directory or another scratch directory. An optional
--anchor changes $M$ on the same fixed word and --wide chooses $c=2$
or 3. The order-6 examples take seconds; no runtime or completion promise
is made for larger residual saturation. The checker is the evidence
entry point. Newly produced files are proposals until their exact inputs
are retained and replayed.
