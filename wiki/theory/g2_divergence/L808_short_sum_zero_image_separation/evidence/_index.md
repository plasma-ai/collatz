---
name: theory/g2_divergence/L808_short_sum_zero_image_separation/evidence
desc: |
  Exact reconstruction of a complete quotient-plane lattice, its
  two short escaping lifts, and the much larger sum-zero line.
  The modified literal window's actual jump and complete signed
  scan are checked, with small exhaustive and corruption controls.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T09:20:34Z
---

# theory/g2_divergence/L808_short_sum_zero_image_separation/evidence

[[theory/g2_divergence/L808_short_sum_zero_image_separation/_index|..]]

[[theory/g2_divergence/L808_short_sum_zero_image_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L808_short_sum_zero_image_separation/evidence/main.py
```

The program uses exact integers, rational polynomials and finite
fields in the pinned Python environment, with one FLINT thread.
It writes no files and needs no network or private input. Full
mode takes a few minutes below1GiB. The same checks remain active
under `python -O`.

The inputs are [assets/parameters.json](assets/parameters.json) and
the public literal word in
`wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/assets/window.json`.
The new asset contains two exact parameter pairs, the positive
sum-zero constant-image generator D, and the finite numerical
clauses to check. Large integers are decimal strings. They were
found by exact lattice reduction, but the checker neither repeats
nor trusts that discovery: it verifies full congruence membership,
the exact lattice index, and every coefficient of the resulting
kernel vectors. No reduced-basis or cached-success claim is an input.

The sole public mathematical helper is
`wiki/theory/g2_divergence/L799_minor_content_height_separation/evidence/util/arithmetic.py`.
Its polynomial rank certificates, complete signed scan and bounded
integer convolution are used unchanged. The new integral quotient
and height arguments are on the owning proof page. The small
controls compare the quotient description with4860 complete
integer-cube vectors, direct dense matrix multiplication, and
direct rational polynomial reduction. Separate congruence grids
include a primitive vector with no individual unit coordinate,
nonunit positive and negative scalar coefficients, and modulus1.

Full mode reconstructs the rational inverse of H modulo G, then
checks its whole congruence by bounded integer convolution and
sparse monic reduction. It computes the complete parameter lattice,
checks both retained pairs and their exact index, constructs both
polynomials and verifies every original kernel equation, degree,
height and sum modulo23. It separately computes the exact minimum
constant coefficient in the sum-zero lattice and an attaining
polynomial, checks every equation of that polynomial, and verifies
the squarefree and common-image hypotheses used for the all-family
argument. The actual jump and both ranks are checked on the
modified signs, with a complete scan over both signs and all lags.

Corruptions include a nonprimitive denominator, a changed constant
coefficient, a changed quotient parameter, and a proper sublattice
obtained by doubling one parameter row. Each fails the same
mathematical predicate used for the accepted object.

`--quick` retains the small controls, literal construction, exact
short recurrence interval, common image, actual jump, ranks and
complete signed scan. It omits the large inverse, the parameter
basis, both escaping vectors and the large sum-zero denominator;
it expressly certifies neither height conclusion. No mode proves
an unbounded source statement or an independent verification tier.
