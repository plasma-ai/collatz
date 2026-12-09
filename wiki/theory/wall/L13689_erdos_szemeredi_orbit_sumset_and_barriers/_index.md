---
name: theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers
desc: |
  Conditional on provisional Alpoge statements L13654 and L13653 (via
  L13677(c)), proves k-fold orbit sumset expansion and fixed-weight
  sparse-collision height ceilings on L13565-type orbit sets, and
  establishes nine sharp obstructions (five on L13565(c)/L13607/0.0781
  and four on width-8 Statement 6 and L13590-L13634, including the
  exact |W * {2^a 3^b}| >= (1/2)|W||C| vacuity theorem on every width-8
  odd band [L, 8L)).
tags: []
sources: []
id: L13689
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13654, L13653).
  (a) POSITIVE ORBIT SUMSET AND SPARSE-COLLISION BOUNDS (from L13654,
  L13653, L13677(c), L13565):
  (a1) Let n >= 1, N >= 1 have pairwise distinct shortcut iterates
  T^0(n), ..., T^(N-1)(n), let E = E_N(n) be the number of even steps,
  and put A_N = {T^i(n) + 1 : 0 <= i < N} subset Z_(>=2). Unconditionally,
  A_N partitions into at most E + 1 geometric progressions of ratio 3/2,
  so |prods_k(A_N)| <= comb(E + k, k)(k(N - 1) + 1) <= (E + 1)^k k N for
  every k >= 2. Conditionally on L13654 (ManyTerms), for every integer
  m >= 0, putting c_(k,m) = tower(9, 10^9 k^4 (m + 1)^2 + 2), whenever
  (E + 1)^k k c_(k,m) < N^(k - 1 - 1/(m + 1)), we have
  |sums_k(A_N)| >= c_(k,m)^(-1) N^(k - 1/(m + 1)).
  (a2) Conditionally on L13653 via L13677(c), if two masks
  eps, eps' in {0, 1}^N on an orbit with E_N(n) = E have the same
  subset sum, differ on k >= 2 indices 0 <= i_1 < ... < i_k < N, and
  have no nonempty proper vanishing subsum in the expanded {2, 3}-unit
  representation, then E >= 1 and
  i_k - i_1 <= (U(k(E + 1)) / log 2)(1 + log(k(E + 1)))(1 + log(n + 1)),
  where U(M) is the explicit weighted {2, 3}-unit height bound of
  L13677(c).
  (b) FIVE SHARP OBSTRUCTIONS BLOCKING L13654 AND L13653 ON L13565(c),
  L13607, AND 0.0781 (from L13607, L13533, L13565, L13585, L13608,
  L13632):
  (b1) Inside separated p_i >= 2 Fourier-Holder schemes, L13607 fixes
  the unconditional algebraic floor beta_FH = h/(2 - h) = 0.9046812318...
  (eta_FH = 0.0953187681... < 1/10) independent of all arithmetic inputs.
  (b2) For every p in [0, 1], H_2(p) <= 1 <= max(1, p log_2 3) <=
  1 + (log_2 3 - 1)p, leaving zero pigeonhole squeeze on prods_k(W_(u,a));
  combined with the arithmetic-progression control E_+(A) = (2N^3 + N)/3
  and empirical near-maximal multiplication tables of W_(u,a) = {C(w)},
  L13654 cannot force additive-energy decay on L13533 piece sets.
  (b3) Fourfold collapse on L13565(c) ((LF)): L13654's tower-9 constant
  caps k = O((log^(9) N)^(1/4)) << N/2; sums_k(A_N) sits in an
  exponential range of size O(k(n+1)(3/2)^N); sumset size bounds only
  average rather than peak multiplicity; and bounded-height orbits
  force E >= (1 - log_3 2 - o(1))N, destroying (E + 1)^k << N^(k-1).
  (b4) L13653's double-exponential singleBound caps solvable term count
  at r = O((log log N)/(log log log N)) << N on L13565(b)-(c).
  (b5) L13654 operates strictly in characteristic 0 and is blind to
  modular wrap-around collisions modulo 3^K (L13585) and 2^b.
  (c) FOUR SHARP OBSTRUCTIONS BLOCKING L13654 ON WIDTH-8 STATEMENT 6
  AND L13590-L13634 (from L13504, L13590, L13610, L13611, L13633,
  L13634):
  (c1) For fixed admissible lists (a^-, a^+), the pass system
  K w = P x + m C^-, P x = C^+ - m C^- (mod D_+) is purely additive
  with fixed scalars and zero variable-by-variable multiplication.
  (c2) On every width-8 odd band [L, 8L) (L >= 1), every nonempty
  subset W subset [L, 8L) cap (2Z + 1) and every finite C subset
  {2^a 3^b : a, b in Z} satisfy |W * C| >= (1/2) |W| |C| (since
  3^2 = 9 > 8 bars three-term 3-power chains), rendering L13654
  ThreeSets vacuous regardless of |W|.
  (c3) Exact enumeration at tested sizes shows near-maximal
  multiplication tables in Q on legal width-8 Sturmian chart sets
  (phi = 0, n = 5, 6, 7: |C * C|/(|C|(|C| + 1)/2) = 2056/2211 =
  0.9298..., 6528/6903 = 0.9456..., 39305/40755 = 0.9644...) and full
  pair distinctness on the L13610 sawtooth carry set (M = 3, ell = 5:
  378/378 = 1) (finite empirical measurements rather than an asymptotic
  limit theorem); Statement 4/5 families already saturate
  P^(0.69928...) and P^(0.68350...), and ManyTerms caps
  h = O((log^(9) P)^(1/4)) << n while fixed-block moments in
  L13504/L13590/L13611/L13633/L13634 are already exact.
  (c4) Characteristic-0 L13654 destroys the coupled modular dilation
  P D_+^(-1) mod K inside Z/KZ that governs K | (P x + m C^-).
status: proved
tier: 0
depends_on: [L13504, L13533, L13565, L13585, L13590, L13607, L13608, L13610, L13611, L13632, L13633, L13634, L13653, L13654, L13677]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers

[[theory/wall/_index|..]]

[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_proof|_proof]]: Proof of L13689: GP-partition product cap and L13654 orbit sumset
lower bound, fixed-weight collision height ceiling via L13677(c),
five sharp obstructions on L13565(c)/L13607/0.0781, and four sharp
obstructions on width-8 Statement 6 and L13590-L13634.

[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/evidence/_index|evidence/]]: Exact integer, Fraction, DFT, multiplication-table, Sturmian chart,
and sawtooth carry verification suite for L13689: GP partition and
product-set cap, weighted {2, 3}-unit collision reduction, L13607
Fourier-Holder floor, ambient-room and W_(u,a) multiplication tables,
avg-vs-peak and mod-3^K witnesses, width-8 |W * C| >= (1/2)|W||C|,
and Sturmian / sawtooth multiplicative saturation.

***

**Conditional on provisional Alpöge statements `L13654` and `L13653`, this card proves conditional $k$-fold sumset expansion and fixed-weight collision height bounds on low-even-step Collatz orbits, while establishing nine sharp obstructions showing why characteristic-0 sum-product (`L13654`) cannot advance `L13565(c)` (`(LF)`), break `L13607` (`0.095318...`), push past `L13632` (`0.0781`), or break the width-8 / `H1` residence walls `L13590`–`L13634`.**

## Significance and scope

Clause (a) isolates what `L13654` (`ErdosSzemeredi`) and `L13653`
(`EffectiveSubspace`, via `L13677(c)`) genuinely deliver on
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]]-type
Collatz orbit sets $A_N(n) = \{T^i(n) + 1 : 0 \le i < N\}$: an
unconditional geometric-progression partition capping
$|\mathrm{prods}_k(A_N)| \le (E + 1)^k k N$, a conditional `L13654`
$k$-fold sumset lower bound whenever $E$ is small, and an explicit
effective index-spread bound for fixed-weight $k$-sparse nondegenerate
subset-sum collisions at bounded $E$.

Clauses (b) and (c) unify all nine sharp obstructions closing both
the occupation / subset-sum channel (`L13565(c)`, `L13607`, `L13632`)
and the width-8 Statement 6 / `H1` band-residence channel (`L13590`,
`L13610`, `L13634`). Highlights include the exact 3-line proof that
$|W \cdot C| \ge \frac{1}{2}|W||C|$ on every width-8 odd band
$[L, 8L)$ for every $C \subset \{2^a 3^b\}$ (rendering `L13654`
`ThreeSets` vacuous), universal ambient-room bounds on `L13533` piece
sets together with near-maximal finite multiplication tables on
`L13533` piece sets and tested Sturmian / sawtooth carries,
the $(\log^{(9)} N)^{1/4}$ `tower 9` cap, and the characteristic-0 vs.
modular ring ($\mathbb{Z}/3^K\mathbb{Z}$, $\mathbb{Z}/K\mathbb{Z}$)
mismatch.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/_index|L13654]]
  and [[../library/alpoge_2026_diophantine_statements/erdos_szemeredi|erdos_szemeredi]]:
  supplies `ThreeSets` and `ManyTerms` (`tower 9`) powering Clause (a1)
  and audited across all nine obstructions in Clauses (b)–(c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
  and [[../library/alpoge_2026_diophantine_statements/effective_subspace|effective_subspace]]:
  supplies the effective Subspace Theorem consumed via `L13677(c)` in
  Clause (a2) and audited in Clause (b4).
- [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  supplies the weighted $\{2, 3\}$-unit height bound $\mathcal{U}(M)$
  in Clause (c) of `L13677`, directly powering Clause (a2).
- [[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]],
  [[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607]],
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]],
  [[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]],
  [[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]],
  and [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]:
  supply the subset-sum multiplicity, Fourier–Hölder floor, piece-energy,
  and occupation benchmarks audited in Clauses (a)–(b).
- [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]],
  [[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590]],
  [[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|L13610]],
  [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]],
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]],
  and [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]:
  supply the width-8 and `H1` band-residence walls audited in Clause (c).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from
the repository root:

```sh
uv run --no-sync python -O wiki/theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/evidence/main.py
```

Both the default run and `--quick` complete in under 2 seconds.

## Current standing

Proved conditionally, tier 0. This card has **provisional conditional
standing**: Clause (a)'s positive bounds depend on the unreleased
statements-only imports `L13654` and `L13653` (from
`statements_only.tar.gz`, treated as proved for now pending release of
their proofs), while the unconditional GP product cap in Clause (a1)
and all nine structural obstructions in Clauses (b)–(c) hold
unconditionally (for any theorem matching the stated `L13654`/`L13653`
interfaces). Every clause and obstruction survived independent
fresh-context hostile verification.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13654` and
      `L13653` are publicly released and audited.
- [ ] Pursue modular bilinear dispersion / Kloosterman cancellation in
      $\mathbb{Z}/K\mathbb{Z}$ and $\mathbb{Z}/3^K\mathbb{Z}$ rather
      than characteristic-0 sum-product bounds.
