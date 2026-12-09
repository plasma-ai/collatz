---
name: theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover
desc: |
  100% effective L13499(i)-(ii) few-circuit cycle bounds from L13653 via
  L13677(b) and L328, >10^114 r = 2 constant dominance of L13637 over
  L13653 (log_10 log_2 C = 48.766... vs 163.378...), and exact optimal
  growing-m crossover (6 ln Q + o(1)) m ln ln m / ln m losing by
  Theta(ln ln m) to unconditional L13627, with comparisons against L13674,
  L13647, L13638, and L13649.
tags: []
sources: []
id: L13680
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13637, L13638, L13647, L13649, L13674).
  Let T be the shortcut Collatz map, b = log_2(3/2), Q = 1 + 2*b = 2*log_2 3 - 1,
  h(x) = log_2(x + 1), D_r(z) the total odd count in the first r maximal odd
  runs starting at odd z >= 1, and B_0(r, n) = (1 + ln 6)*B(r, r + 1, 1, n)
  from L13653.
  (a) EFFECTIVE L13499(i)-(ii) (from L13653 via L13677(b) and L328):
  (a1) For every integer r >= 2, real lam > 1, and odd integer z >= 1,
  D_r(z) < lam*h(z) + C(r, lam) with explicit constant
  C(r, lam) = (6*(r - 1)*(2 + (2 + b)*lam)/((4 + b)*ln 2)) * B_0(r, ceil((2 + (2 + b)*lam)/(lam - 1))).
  (a2) Every positive T-cycle with K >= 2 odd elements and m circuits obeys,
  for every r >= 2, ln K < 2*ln m + (2*m/r)*ln Q + 2*g_r where
  g_r = 7/2 + ln Q + ln(1 + C*(r, 2)/2) (with C*(2, 2) = C_abc(2, 2) under
  L13637, else C(2, 2), and C*(r, 2) = C(r, 2) for r >= 3). In particular,
  for every fixed m >= 1, K < m^2 * Q^m * exp(2*g_2) (and min_{r >= 2}
  m^2 * Q^(2*m/r) * exp(2*g_r)); and for every c > 0, setting
  r_c = max(2, ceil(4*c*ln Q)) and M_c = floor(8*c*ln(8*c) + 8*c*g_{r_c}),
  every positive T-cycle with m < c*ln K satisfies m <= M_c (in particular,
  when M_c <= 0 no such cycle exists, and when M_c >= 1,
  ln K < 2*ln M_c + M_c/(2*c) + 2*g_{r_c} and x_min < (120/ln 2)*K^(143/10)).
  (b) SHARP r = 2 CONSTANT SURPRISE (L13637 BEATS L13653 BY >10^114 IN log_2 C):
  From L13637, for every lam > 1 and n = ceil((3 + (1 + b)*lam)/(lam - 1)) - 1 >= 1
  (eps = 1/(n + 1)), D_2(z) <= lam*h(z) + C_abc(2, lam) with
  C_abc(2, lam) = (2^(2^(12*n + 90)) + (1 + eps)*log_2 6)/(1 - (1 + b)*eps).
  At lam = 2, n = 6 (eps = 1/7) gives C_abc(2, 2) < (7/5)*2^(2^162) + 5
  (log_10 log_2 C_abc(2, 2) = 48.766..., and tightening without relaxing
  (1 + eps)*d_0 + d_1 reaches n = 4, tower(3, 138)), strictly beating
  L13653's C(2, 2) at n = ceil(6 + 2*b) = 8 (log_10 log_2 C(2, 2) = 163.378...)
  by more than 114 orders of magnitude in log_2 C(2, 2).
  (c) EXACT OPTIMAL GROWING-m CROSSOVER VS UNCONDITIONAL L13627:
  (c1) Optimizing r = r(m) in (a2) under L13653 gives
  r_opt(m) = (1 + o(1))*(ln m)/(3*ln ln m) and exact sharp optimum
  ln K <= (6*ln Q + o(1))*(m*ln ln m / ln m) with 6*ln Q = 4.648155...,
  losing by an exact factor Theta(ln ln m) to unconditional L13627
  (ln K < 5.4033*m/ln m).
  (c2) RATE-ONLY / OBSTRUCTION COMPARISONS (L13674, L13647, L13638, L13649):
  Neither L13674 (VojtaConjecture) nor L13647 (EffectiveFaltingsCosets.CosetsUniform)
  is instantiated to an r-run bound D_r(z) here (both are unverified as Collatz
  applications): for L13674, converting Vojta's inequality on P^(r-1)_Q into a
  run bound leaves nonlinear exceptional hypersurfaces Delta.exceptional untreated;
  for L13647, CosetsUniform requires a group law, closed spanning logarithmic
  forms, and bounds on the defining data, and its conclusion allows an infinite
  subgroup translate (P + H) subset sigma — neither excluding that branch nor
  deriving an r-run bound from the height branch is proved here. Conditionally
  on supplying those missing r-run derivations at the stated lower constant
  scales (ln C_Voj(r) >= tower(4, c r^5) for L13674's fiveExponentials and
  ln C_Cos(r) >= ack(16, c r) for L13647), optimizing r = r(m) in L13499
  display (R) yields an optimized right-hand side bounded below by
  Omega(m / (log^(4) m)^(1/5)) for L13674 and Omega(m / alpha_16(m)) for
  L13647, so this optimization cannot improve the upper bound on ln K past
  those rates (attaining matching upper rates would additionally require
  matching upper growth bounds on ln C_Voj(r) and ln C_Cos(r)); both lower
  limits are strictly weaker than L13653 and unconditional L13627. Independently, both L13638 (SlopeTwoExplicit, slope 2 + eps) and
  L13649 (AllDegrees.Siegel, 1D curves only, slope 3^(2^420)) provably fail
  to cancel G_0 even at r = 2. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13637, L13638, L13647, L13649, L13674, L13677, L328, L13499, L13627]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_proof|_proof]]: Complete proof of L13680: effective L13499(i)-(ii) via L13677(b) and L328,
sharp r = 2 L13637 bound beating L13653 by >10^114 in log_2 C, exact
growing-m crossover 6 ln Q = 4.648155... vs unconditional L13627, and
obstructions for L13674, L13647, L13638, and L13649.

[[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/evidence/_index|evidence/]]: Exact int/Fraction and 256-bit flint.arb verification suite for L13680:
r = 2 constant comparison (L13637 vs L13653, >10^114 gap), explicit M_c
bound, optimal growing-m leading constant 6 ln Q in (4.6481, 4.6482),
L13638 G_0 non-cancellation witness, and rational m = 2 negative control.

***

## Significance and scope

Unconditionally, `L13499` (tier 1) proves finiteness of positive Collatz cycles with `m < c ln K` circuits using an ineffective Evertse (1984) Theorem 2 call. Substituting `L13677(b)` (from provisional `L13653`) renders `L13499(i)-(ii)` completely effective for every fixed `m >= 1` and every `c > 0`. Two sharp quantitative findings emerge:

- **`r = 2` constant surprise:** Because `L13637`'s `tower(3, 12n + 90)` is multiplicative (so its logarithm is `tower(2, 12n + 90)`) whereas `L13653`'s `singleBound` acts directly on the logarithmic height, `L13637` (`n = 6`, `log_10 log_2 C = 48.766...`) beats `L13653` (`n = 8`, `log_10 log_2 C = 163.378...`) by over `114` orders of magnitude in `log_2 C(2, 2)`.
- **Growing-`m` crossover ceiling:** Optimizing block size `r(m)` in `L13499` under `L13653` yields `(6 ln Q + o(1)) m ln ln m / ln m`, losing by an exact factor `Theta(ln ln m)` to unconditional `L13627` (`< 5.4033 m / ln m`). Meanwhile `L13638` and `L13649` are provably blocked at `r = 2`, while `L13674` and `L13647` are unverified as Collatz applications here (rate-only comparisons: even conditionally on supplying their missing `r`-run derivations — handling exceptional hypersurfaces for `L13674`, and supplying group-law / logarithmic-forms data, excluding the infinite-subgroup-translate branch, and deriving a run bound from the height branch for `L13647` — lower bounds at their `tower-5` and `ack(16, O(r))` constant scales prevent optimizing `(R)` past `Omega(m / (log^(4) m)^(1/5))` and `Omega(m / alpha_16(m))`, without implying those upper rates are attained absent matching upper constant bounds).

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] (Clause (b)) supply the effective Evertse Theorem 2 bound for `S_0 = {2, 3}`, `T = {2}` used in Clauses (a) and (c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]] ([[../library/alpoge_2026_diophantine_statements/abc_inequality_rationals|library result page]]) supplies the sharper `r = 2` constant `C_abc(2, lam)` in Clause (b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/_index|L13638]] ([[../library/alpoge_2026_diophantine_statements/abc_inequality_relative|library result page]]) and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]] ([[../library/alpoge_2026_diophantine_statements/effective_mordell_sharp|library result page]]) are checked for `G_0` non-cancellation at `r = 2` in Clause (c2); [[theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/_index|L13647]] ([[../library/alpoge_2026_diophantine_statements/effective_faltings_cosets|library result page]]) and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]] ([[../library/alpoge_2026_diophantine_statements/vojta_conjecture|library result page]]) enter Clause (c2) solely as rate/hypothesis comparisons (not verified Collatz applications).
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]], and [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627]] supply the effective Rhin lower bound, the few-circuit cycle architecture, and the unconditional growing-`m` benchmark.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports `L13653`, `L13637`, `L13638`, `L13647`, `L13649`, and `L13674` from `statements_only.tar.gz`, treated as proved for conditional research while their proofs remain unreleased. The deductions in this card survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for the consumed Alpöge statements are released and independently verified.
- [ ] Compare effective `L13499` against any future single-exponential subspace or conservation-crossing refinements.
