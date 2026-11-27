---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence
title: "Exact checks for rectangular forms and selection"
desc: "Full primitive form replay, exhaustive local words, projection and factor witnesses, and polynomial specialization with complete index cores."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-27T23:16:45Z
---

# Exact checks for rectangular forms and selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/main.py|main.py]]: ...

***

Run from the repository root in the repository environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/main.py
```

The default checks the whole declared finite domain. Expected runtime is a few
minutes on one thread. `--quick` restricts local-pattern exhaustion to $n\le3$,
retained form replay to $M\le160$, full-basis profiles to $n\le8$, and
polynomial relations to $n\le4$; the factor, projection, price, and cycle
controls are unchanged. The checker requires the repository's python-flint
and gmpy2 dependencies. All arithmetic comparisons are exact integers or
rationals, and all failure guards remain active under `python -O`.

The seven named checks cover:

- All 59 exact vectors in `assets/forms.json`: original local equations,
  complete evaluated denominator and gcd, actual primitive height, certified
  infinite-tail valuation, the sufficient cone, and the applicable uniform
  bound. These are mathematical input vectors, not cached success output.
- The four Gaussian evaluation-zero vectors in `assets/factors.json`, and a
  doubly factored Thue--Morse form: exact integral division, preserved local
  equations, coefficient norm decrease, and the recovered full price.
- The exact $n=3$ projection identity and nonzero-direction witness, and all
  $8+64$ local words at the rank boundary $n=1,2$.
- All $37448$ local words at $n=1,\ldots,5$: exact full kernel dimension,
  repaired short-family bound, tight CONE selection, and the stated finite
  basis-height profile.
- Twenty full-basis profiles in five word classes at $n=4,8,12,16$, plus
  the three raw Hermite height failures at $n=4$.
- Polynomial relations for the center-defect, Thue--Morse and fixed binary
  samples at $n=3,4,5,6,8$. Every relation's coefficient equations are checked
  before specialization. The complete denominator, integer content, evaluated
  gcd, rational spanning, and the stated specialized prices are recomputed.
  At center-defect orders six and eight, the selected and all-relations
  lattice indices are measured against the saturated kernel, with their
  complete factors away from two and three. The small expected profiles in
  `assets/polynomial_profiles.json` are compared with fresh constructions.
- Exact integer comparisons behind the price margins; the two failed cone
  witnesses; the omitted-zero, multiplier-five and reflection forms in
  `assets/controls.json`; and native shortcut cycles of $3x-1$ through
  $1,5,17$ and $5x+1$ through $1,13,17$.

`util/rectangular.py` constructs the row-cleared matrix, obtains its integer
kernel from an exact Hermite transformation, and reduces it with FLINT.
Matrix identities and returned kernel relations are checked explicitly.
Row-content division preserves the equation kernel and is not treated as
free content in an evaluated form. The binary sample uses Python's seeded
generator with seed $4465$; the retained vectors and all printed finite
profiles are checked against the resulting exact word. Thue--Morse is the
parity of the binary digit sum, and the defect words have their lone one
at $M$ or $M-7$ as named.

The valuation checker compares a rational partial remainder with a strict
lower bound on every uncomputed tail term. It reports an exact infinite
valuation only when that strict comparison certifies it; failure to certify
does not count as a passing bound. The selected finite forms satisfy this
test. The abstract theorem permits infinite valuation and is proved in
prose separately.

These are finite author checks, not independent verification. The
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_proof|uniform coefficient and factor-removal argument]] and
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_proof|Newton zero-block argument]] carry their infinite statements.
The projection identity refutes the exact all-order tight spanning assertion.
No experiment here proves the open cofinal spanning supplier, identifies a
formal series with an ordinary integer source, or settles L4465 or L528.
