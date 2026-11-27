---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape
title: Exact finite evidence for evaluation rank and paid factor removal
desc: Full rational dual identities, integral image lattices, dyadic grids, literal prefix replay and native countercontrols, without an asymptotic escape claim.
created: 2026-10-28T20:42:00Z
updated: 2026-10-28T20:51:41Z
---

# Exact finite evidence for evaluation rank and paid factor removal

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/main.py|main.py]]: Reconstruct all exact rank, factor and complete-prefix tests from explicit formulas and held polynomial inputs.

***

This is author evidence for
[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|cofinal evaluation rank]],
[[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_index|paid factor removal]],
and the finite results in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape|escape analysis]],
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/ordered_prefixes|ordered prefixes]],
and [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/equal_clock_kernels|equal-clock interface]].
The infinite claims rely on their written proofs; finite replay supplies
neither independent review nor a bound on cofinal escape cost.

Run the entry point from the repository root in the prepared environment:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/main.py
```

File inputs resolve relative to the evidence directory, never the process's
working directory. The same tests also run in the complete ancestry
`evidence/main.py`. There is no shortened default or quick mode. Dependencies
are the repository tools and installed `python-flint`. Expected runtime is
a few minutes on one core; the larger containing suite also includes the
previously retained ancestry and source tests.
All acceptance tests use exact integers or rationals and remain active under
`python -O`. Every failed obligation gives nonzero exit.

## Exact input domains

- Rational dual construction at $n=4,\ldots,30$ for five series:
  $1/(1-2z)$, $1/(1-2z^2)$, $1/(1-3z/2)$, the literal unit series
  $c_{S_i}=2^i$ with $d_i=4+i+t_i$, and its artificial ternary-weighted
  coefficients $3^kc_k$. Both degree caps $n$ and $n-1$ are checked,
  giving 270 order cases and 162 reconstructed annihilating dual identities,
  including the pole and missing-column cases. Image ranks
  are computed exactly, with no assertion that every order is full rank.
- Equal generalized clocks $K_i=i+2+\mathbf1_{i\text{ positive power of two}}$
  through degree 320 and a complete finite extension. At
  $n=24,48,64,96,128$, every dyadic denominator and whole row gcd is
  cleared, each retained vector is checked against every original row,
  and its evaluated pair and whole gcd are recomputed. One positive
  integer realizes the entire finite sequence of resets. Modular ranks
  and the complete infinite-tail lower bound are checked separately.
- Full integer kernels of the literal unit series at $n=32,48,64,96,128$.
  The deterministic input matrix is reconstructed from its coefficient
  formula. An exact LLL transformation is checked against the original
  matrix, its determinant is checked to be a unit, and the zero-tail
  vectors are checked to have the full rational nullity. This certifies
  integral completeness before the evaluated image's Hermite form is
  taken. Its full determinant, content and all odd factors are checked.
  LLL is only a construction procedure; no shortest-vector claim relies
  on its output. No stored success log is an input certificate.
- Exact Gauss reduction at unit support indices $4,8,12,16,24,32$,
  with full nested source residues, lattice membership and determinants.
  Native positive and negative cycle directions and actually iterated
  five-map source seven at precisions $32,64,128,256$ are controls.
  No sampled five trajectory is called divergent.
- All eleven unit support cuts between 32 and 200 for full row rank
  modulo three; the mixed-radix bounded polynomials at orders 1 through
  200; and the signed theta split at levels 1 through 8, with eight
  inner indices per residue. These test only the precise failed repairs
  stated in the research page.
- All binary words of lengths 1 through 10 at initial depths 1, 4 and 7:
  6,138 complete word/residue reconstructions. The actual source search
  through positive odd $M<2000$ stops at the first retained local-turn
  counterexample, $M=199,d_0=2$. Its complete prefix, positive quotients,
  depth-eight update and unchanged shortest direction are checked.
- 144 shifted-grid and multiplicity cases, for odd multipliers 3 and 5,
  weights $\beta=0,1/3,1/2,2/3,1,3/2$, initial zero runs 0, 3 and 11,
  and factor multiplicities 1, 2, 4 and 7. Exact division checks every
  coefficient, including the constant coefficient.
- Sixteen reconstructed unit and same-support rational kernels at
  $n=64,128$, with three injected factors; six nonunit vectors from
  `assets/weighted_even_half_3_128.json` and
  `assets/weighted_shallow_tm_3_128.json`, with four factors; and three
  critical-weight dense kernels with $n=64$ and four factors. The latter
  exponents use the bit length of $3^j$, not floating logarithms.
  Every cancellation window survives replay, the quotient denominator
  evaluation is nonzero, and the critical binomial norm bound is exact.
- The native cycle with seven injected factors returns primitive pair
  $(1,-1)$ at unchanged source one. The unpriced finite geometric
  example checks that denominator-only division can fail. Complete
  time-shear values are checked at binary precision 240 for the unit,
  even-half and shallow automatic families, and their leading-unit
  obstruction at $n=32,64,128$ retains the entire row gcd.
- All 214 ternary rank orders $n=16,\ldots,229$ in each of the three
  formal tending families and the native cycle; sixteen exact finite
  weighted-kernel samples at degrees $48,64,96,128$; and the actually
  iterated five-map sources 7 and 13 through 261 odd visits. At degrees
  $64,96,128$, all retained polynomial rows, actual source forms and
  finite transverse valuation-height comparisons are checked. These
  do not establish an infinite profile or divergence of source seven.

Helpers live in the containing `util/escape_rank.py` and
`util/escape_factors.py`, with arithmetic controls in `util/escape_controls.py`.
They use the same optimization-safe `Checker`
as the rest of the containing evidence. All source schedules, finite search
bounds and lattice embeddings are explicit in those files. Existing weighted
polynomials are read as inputs and checked, while all other vectors and
finite sources are reconstructed from the stated exact formulas. No
machine-local scratch data, external source or independent infinite realizer
is needed.
