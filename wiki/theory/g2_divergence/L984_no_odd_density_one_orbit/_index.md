---
name: theory/g2_divergence/L984_no_odd_density_one_orbit
desc: |
  L984 (no odd-density-one orbit): every positive shortcut orbit has
  upper odd density below one; by L982 this is the growth ceiling
  limsup (log x_t)/t < log(3/2), the first improvement on the exponent
  of the trivial (3/2)^t ceiling. Its explicit form asks for one
  delta' > 0 for all orbits. Known: L983's superlogarithmic even-step
  floor. Open; map: T.
tags: []
sources: []
id: L984
statement: |
  Map convention T(n) = n/2 for even n and T(n) = (3n+1)/2 for odd n,
  on the positive integers. For every positive integer x_0,
  limsup_(t->infinity) O_t/t < 1, where
  O_t = #{s < t : T^s(x_0) is odd} is the number of odd steps before
  time t. [map: T]
status: open
depends_on: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-30T17:00:43Z
---

# theory/g2_divergence/L984_no_odd_density_one_orbit

[[theory/g2_divergence/_index|..]]

***

## Significance

Every positive orbit satisfies the trivial ceiling
`x_t + 1 <= (3/2)^t (x_0 + 1)`, so its growth exponent
`gamma = limsup (log x_t)/t` lies in `[0, log(3/2)]`. By
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982]],
`gamma = log(3/2)` exactly when the upper odd density is one, so this
claim says that no positive orbit grows at the trivial ceiling's rate; it
would be the first unconditional improvement on that ceiling's exponent. Its
**explicit form** asks for an absolute `delta' > 0` with
`limsup O_t/t <= 1 - delta'` for every positive `x_0`. By L982(iii) it
is the same as an absolute growth ceiling: the density ceiling
`1 - delta'` gives `limsup (log x_t)/t <= log(3/2) - delta' log(3/2)`,
and a growth ceiling `log(3/2) - delta` gives the density ceiling
`1 - delta/log 3`. No published bound beyond the trivial ceiling was
found in a literature search on 2026-11-03.

An orbit of upper odd density one is divergent (L982(iv)), so the claim
removes the fast end of the divergence problem
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]; it does
not by itself exclude divergent orbits of smaller growth. The negative
integer `-1` is fixed by `T` with every step odd, and the 2-adic integer
with any prescribed parity word exists, so a proof has to use positivity
and integrality together.

## Known partial results

- [[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]]:
  the even-step count of every positive orbit satisfies
  `E_t / log t -> infinity`, with no rate; the claim needs `E_t >= delta' t`
  along all large `t`.
- [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]] and
  [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]]
  exclude every parity word in which, for some fixed number of consecutive
  odd runs, such clusters infinitely often span a window of end-to-start
  ratio above `log_2 3 + eta`, or, on a divergent orbit, longer than `1 + eta`
  times the bit length of the orbit value at their start, for some `eta > 0`; on
  a density-one orbit every window starting at a late run start and longer
  than a fixed multiple above one of the bit length therefore holds
  unboundedly many runs.
- [[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]'s supercritical
  floors bound how long a positive orbit can repeat a pattern of odd density
  above `log_3 2`, and
  [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]] makes
  the odd mantissas at the run starts of a divergent orbit unbounded.

The surviving parity words, the methods tried on them and the obstruction
each meets are on
[[research/g2_divergence/growth_ceiling_l984/_index|the growth-ceiling
research page]]. Two reformulations there are worth stating here. The
explicit form follows from any weak form of
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Rozier's
Lower Bound Hypothesis]] at ones-ratios near one: if there are `theta < 1`,
`c > 0` and `C` with `n >= 2^(c j - C)` whenever the first `j` steps of
`n` have at least `theta j` odd ones, then every orbit has upper odd
density at most `theta`. And, conditionally on
[[../library/mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]] (claims checked, unrefereed), the set of
starts whose orbit has upper odd density one is either empty or of positive
lower natural density, so the claim is equivalent to that set having lower
natural density zero.

A third reformulation is proved in the corpus.
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (tier 0) reaches the shifted endpoint of every orbit in a finite game, with at most as many paid moves as the orbit has even steps plus the number of decimal digits of the seed]].
If the largest state `M_k` reachable with k paid moves satisfies
`M_k <= A^(k+1)`, the explicit form holds with
`delta' = ln(3/2) / (ln 3 + ln A)`. That bound on `M_k` is equivalent to
power decay, at the integers, of one explicit Fourier transform. Neither
is proved, and the implication is not known to reverse.

## Current standing

Open. No proof or refutation is recorded. The claim is not consumed by any
other card.

## Roadmap

- [ ] Prove the claim, or its explicit form with an absolute `delta'`.
- [ ] Exclude a single explicit density-one word with superlogarithmically
      many runs, such as the word with odd runs of lengths 1, 2, 3, ...
      separated by single even steps, whose seed is the theta-type series
      recorded on the research page; no corpus method reaches it.
- [ ] An effective form of L983, or any floor `E_t >= t^c` with `c > 0` on
      every positive orbit.
