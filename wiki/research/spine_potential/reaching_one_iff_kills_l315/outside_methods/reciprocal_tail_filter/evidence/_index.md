---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/evidence
desc: |
  Exact finite convolution, bridge-visibility and geometric-factor checks,
  with six actual natural completions and original matrix determinants.
  All future-pd certificates, filter contents and transported residues
  are recomputed; no infinite natural H1 realization is claimed.
tags: []
sources: []
created: 2026-10-21T14:43:17Z
updated: 2026-10-21T14:43:17Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/_index|reciprocal-tail and geometric-filter attempt]].
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/evidence/main.py
~~~

The standard library and the repository `tools` package are the only
dependencies. Runs write no files, normally take under ten seconds,
and use well below 1 GiB. Quick and default modes have identical
coverage. Every failed obligation raises or returns nonzero, including
under optimization. No cached success is used.

The exact inputs are in `assets/controls.json`. The driver checks:

- 3840 finite polynomial identities. The later zero polynomial is
  formed from `0`, five freely varying bits, and `0`; the bridge is
  `0`, three freely varying bits, and `0`. It tests ranks one through
  five and horizons `q,q+2,q+5`. Exactly 2080 products have nonzero
  high-degree boundaries. These are polynomial tests, not asserted
  natural orbit segments. The retained witness has `F=1+3X`,
  `G=3X+9X^2`, `q=R=2`, boundary `-8`, and numerator `-449` for
  `C=37,B=243`. Dropping the boundary makes the numerator positive.
- All 438900 bridge parameter tuples with `1<=A<=60`, `2<=L<=120`,
  score drop zero through four, integral `E>A` satisfying the
  consecutive-pd equation, and second-zero position obeying the two
  displayed constraints. This checks the algebraic visibility
  consequence, not realization of those tuples.
- Geometric inverse phases for gaps two through eight and ranks
  one through five times the gap, against three nonnegative real
  remainder values: 525 checks of the error lower bound. Five zero
  blocks at each gap check the literal factorization and geometric
  majorant parameters. The infinite analytic and H1 assertions are
  justified by the written proofs, not by these finite truncations.
- Six natural completions `(g,D,b)` equal to `(2,50,3)`, `(2,100,4)`,
  `(2,200,5)`, `(3,75,3)`, `(4,100,4)`, and `(6,150,3)`. Their seeds
  are reconstructed from the literal carry congruence, not supplied
  as success summaries. Every prescribed branch and the entire
  padding are checked. The endpoint inequality certifies all later
  scores; finite reverse maxima then decide the selected pd points.
- Ten consecutive-pd pairs, 61 original ranks and 42 adjacent-rank
  filters on those six actual orbits. Original matrix entries come
  from literal trajectories and are compared with separate finite
  convolutions. Every filter retains its exact binary and ternary
  content, changed modulus and residue, and its large normalized
  value. The gaps include `v_3(2^g-1)=0,1,2`. For gap two, all row
  and column gcds and the original odd, ternary-unit determinants
  are checked as well.

The natural family counts are determined by the retained parameters:
each `b`-run word contributes `b-2` pairs; pair `i` has
`q0=ceil((D+i+1)/25)` original ranks and `q0-g+1` filters.
They catch omitted or duplicated work, not mathematical strength.

The infinite-future pd certificate is L829's positive natural bound,
at author tier 0. No terminating orbit is assumed and no full H1
property is inferred from its certified finite prefix. The six
finite seeds vary; they do not give an infinite realization of the
positional H1 word. Repository checks and these author calculations
confer no independent tier.
