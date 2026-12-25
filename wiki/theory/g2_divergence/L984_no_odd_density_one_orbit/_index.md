---
name: theory/g2_divergence/L984_no_odd_density_one_orbit
desc: |
  L984 (no odd-density-one orbit): every positive shortcut orbit has
  upper odd density below one; by L982 this is the growth ceiling
  limsup (log x_t)/t < log(3/2), the first improvement on the exponent
  of the trivial (3/2)^t ceiling. Its explicit form asks for one
  delta' > 0 for all orbits, and a uniform form asks for
  E_t(n) >= c t - C (1 + b(n)) at every time. Known: a floor of about
  (log2 t)^2/400 for the even steps, from L13534. Open; map: T.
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
updated: 2026-12-24T10:51:36Z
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

**The uniform form.** A stronger form holds at every time and is
uniform in the seed: there are `c > 0` and C with

    E_t(n) >= c t - C (1 + b(n))        for every n >= 1 and every t >= 0,

where `E_t(n)` is the number of even steps of n before time t and
`b(n)` is the bit length of n. It gives the explicit form with
`delta' = c`. The term in the seed is needed: `2^t - 1` makes t odd
steps before its first even one. It is open, and it is the conclusion
of several open hypotheses on file, among them these three.

- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (tier 0), clause (c)]]:
  if the largest state of its game satisfies `M_k <= A^(k+1)`, then
  `E_t(n) >= ((t - 2) ln(3/2) - (1 + ceil(log10(n + 1))) ln A) / (ln 3 + ln A)`.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0)]]
  calls a slope a admissible when
  `O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0` up to the first
  repeat of the orbit, with `N_t` the number of odd runs started before
  time t. The runs number at most one more than the even steps, so an
  admissible slope gives the uniform form up to the first repeat, with
  `c = 1/(a + 1)`. After a repeat the orbit is a cycle, on which more
  than `1 - log_3 2 = 0.369...` of the steps are even, because
  `3^K < 2^p` for a cycle of period p with K odd steps. No slope is
  known to be admissible, and a slope asks more than the uniform form:
  it counts runs, not even steps.
- [[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|L15003 (tier 0), clause (a)]]:
  if the linear-loss hypothesis of
  [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453, which derives L527 from it]],
  holds at one `eps < 1/alpha` with slope A, where `alpha = log_2 3`,
  then the uniform form holds with
  `c = (1 - eps alpha)/(max(A, alpha) - 2 (alpha - 1) eps)`.

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that the uniform form is equivalent to four other open statements]]:
a uniform saving in the height of a term, by a fixed factor in the
exponent; the staircase bound `v_2(3^(e_N) y + D_N) <= C (N + log2 y)`
of the research page, for every increasing list of positions; the
statement that, for some D and every large h, no
positive start below `2^h` has at most `h/100` even steps among its
first `D h`, which is also a signed sum over ternary digits; and, with
L13522 for one direction, a bound for the mixed moment over `[0, 2^h)`
at the horizon `6.528...` with a loss below the critical saving. No
implication from this claim to the uniform form is proved.

## Known partial results

- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]]
  gives the best floor proved for the even steps:
  `E_t(n) >= (max(log2 t - 2, 0)^2 - (log2 U)^2)/400` with
  `U = max(2^1000, 100 (2 + b(n)))`, for every start and every time.
  It comes from a local floor, more than `(log2 N)/100` even steps
  among `N >= 2^1000` steps from a start of at most `N/5` bits, added
  over the intervals `[s, 4s)` of the orbit. It is elementary and
  effective, and it uses positivity and integrality together. It says
  nothing below `2^1000` steps, and its method cannot give a power of
  t. The claim needs `E_t >= delta' t` along all large `t`.
- [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0), clause (i)]],
  gives the best floor proved for the number of runs. On every orbit
  the bit heights of the starts of `M + 1` consecutive odd runs grow by
  a factor at most `exp(530 M / ln(2 + M))`. So an orbit with at least
  half of its first t steps odd has at least about
  `(ln t)(ln ln t)/530` runs before time t, with explicit constants.
  That floor is asymptotic only: it passes the elementary
  `2.171... ln t` only when `ln ln t` is above about 1151.
- [[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]]:
  the even-step count of every positive orbit satisfies
  `E_t / log t -> infinity`, with no rate, and no fixed number of
  consecutive runs spans a late window of ratio above `log_2 3`.
  [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (tier 0) gives `E_t >= A ln t - C_A (1 + ln(n + 2))` for every A, with one constant for every seed and no effective value]].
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
- [x] Exclude a single explicit density-one word with superlogarithmically
      many runs.
      [[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964 (tier 0) excludes the word with odd runs of lengths 1, 2, 3, ... separated by single even steps]],
      and every word whose runs have lengths `d0 + h k` with a constant
      number of even steps between them; the research page lists the
      other claims on such words.
- [ ] Exclude the ramp perturbed by the Thue–Morse sequence, recorded
      on the research page, or another explicit density-one word with
      no periodic structure in its run lengths; no method on file
      reaches it.
- [ ] Any floor `E_t >= t^c` with `c > 0` on every positive orbit. The
      best floor proved is about `(log2 t)^2/400`, from L13534.
