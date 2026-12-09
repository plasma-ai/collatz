---
name: theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup
desc: |
  Conditional on provisional Alpoge statements L13653 and L13674 (via
  L13677 and L328), proves an effective Bugeaud-Corvaja-Zannier
  moving-GCD bound at exponent -1/3, effective conductor order growth
  at exponent 1 - o(1) for M | (3^Delta - 2^S), and an effective
  Silverman blowup moving-GCD via L13674 showing L13653 beats L13674 by
  one full exponential tower level while the GF(2)[t] Frobenius fence
  and unbounded-rank wall remain unbroken.
tags: []
sources: []
id: L13686
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13674).
  (a) EFFECTIVE BCZ MOVING-GCD AT EXPONENT -1/3 (from L13653, L328):
  (a1) For every eps in (0, 1), put k = ceil((4 log 3)/eps),
  h = ceil(((k + 3) log 2)/eps), and r = (k + 1)(h + 1) - 1. For every
  integer m > M_0(eps) := ((1 + log 6) / (h log 3)) B(r, r + k, 1, 0)
  (using L13653 at fixed precision index n = 0),
  log gcd(2^m - 1, 3^m - 1) < eps m.
  (a2) Uniformly on eps in (0, 1/2], r < 27 / eps^3; consequently there
  exists an explicit absolute threshold m_0 (with log_2 log_2 m_0 <= 10^5)
  such that for every integer m >= m_0,
  log gcd(2^m - 1, 3^m - 1) <= 5 m ((log_2 log_2 log_2 m) / (log_2 log_2 m))^(1/3).
  (b) EFFECTIVE CONDUCTOR ORDER GROWTH AT EXPONENT 1 - o(1) (from
  L13653, L13677(b)): Fix c in (0, 1] and k = ceil((6 log 3)/c). There
  exists an explicit effective threshold L_0(c) such that for every
  L >= L_0(c), every pair of positive integers (Delta, S) with
  3^Delta > 2^S, Delta <= L, S <= 3 L, and every integer M | (3^Delta - 2^S)
  with gcd(M, 6) = 1 and log M >= c L,
  ord_M(2) >= (c / (4 (k + 3)(k + 1) log 2)) L (log_2 log_2 L) / (log_2 log_2 log_2 L)
  and
  ord_M(2^S) >= (c / (12 (k + 3)(k + 1) log 2)) (log_2 log_2 L) / (log_2 log_2 log_2 L),
  remaining far below exponential-order demands ord_M(2^S) > 2^Delta ceil(M/B).
  (c) EFFECTIVE SILVERMAN BLOWUP VIA L13674, TOWER COMPARISON, AND
  UNBROKEN WALLS (from L13674, L13653, L328):
  (c1) On the blowup V_tilde = Bl_((1,1))(P^1_Q x P^1_Q) with
  exceptional divisor E, toric boundary pullback D = pi*({u in {0, inf}}
  cup {v in {0, inf}}), canonical divisor
  K_(V_tilde) = div(pi*((du/u) /\ (dv/v))) = -D + E
  (so K_(V_tilde) + D = E identically as divisors), big divisor
  A = pi*({u=inf} + {v=inf}) with sections (sigma_0, sigma_1, sigma_2) = (1, u, v),
  transcendence basis tau = (u, v), and explicit 5-chart affine blowup atlas
  U_1..U_5 (fixed atlas complexity g_0, cap_{i=1}^5 U_i = {u, v not in {1, inf}}):
  for every real eps > 0, admissible Weil functions (l_K, l_D, l_A), and finite
  place set S = {inf, 2, 3} of Q, L13674 (VojtaExplicitWith fiveExponentials
  threeFold) asserts the existence of a positive integer modulus N in N^+
  with Delta.IsModulus(G(g_0), eps, l_K, l_D, l_A, N) (supplying an explicit
  N controls the O(1) Weil normalization errors as O(log N)). For every number
  field F/Q and every S-unit point P = (u, v) in (O_(F,S)^x)^2 \ {(1, 1)}
  outside Delta.exceptional(max(G(g_0), B)), the standard integral-model
  normalization l_D^std(F, P, w) = |log |u|_w| + |log |v|_w| (at finite w)
  gives the exact zero count N_S^(1)(D, P) = 0, while any admissible l_D of
  modulus N obeys the uniform bounded normalization error
  N_S^(1)(D, P) <= sum_(p | N, p not in S) log p <= log N (absorbed into the
  O_N(1) normalization error below). The normalized S-free intersection sum
  h_E^(fin, not in S)(P) obeys the one-sided bound
  h_E^(fin, not in S)(P) <= h_E(P) + O_N(1) (for F = Q,
  log gcd_({2,3}-free)(u - 1, v - 1) <= h_E(P) + O_N(1), strictly one-sided
  in general since local contributions at S are bounded below by -O_N(1)
  but unbounded above), yielding both field branches of L13674:
  (i) Bounded-degree branch ([F : Q] <= r, taking B = threeFold(g_0 + r, floor(1/eps))):
  h_E^(fin, not in S)(P) <= eps*(h(u) + h(v)) + log rd(F) + B + weilTerm(S, eps, N) + O_N(1)
  (specializing at F = Q, r = 1 to B = threeFold(g_0 + 1, floor(1/eps)) and log rd(Q) = 0);
  (ii) Unrestricted all-degree branch (all F/Q, taking B = threeFold(g_0, floor(1/eps))):
  h_E^(fin, not in S)(P) <= eps*(h(u) + h(v)) +
  2^B*(B + weilTerm(S, eps, N))*(log(2*[F : Q]))^B*(1 + log rd(F)) + O_N(1),
  where log rd(F) = (1/[F : Q])*log |discr F|.
  For P = (2^m, 3^m) (m >= 1), P lies in cap_{i=1}^5 U_i and misses
  (K cup D cup A).support with sigma_0(P) = 1 != 0, and L328 together with
  L13674's Bounded e H predicate (deg H <= e, sum |c_a| <= 2^e) forces escape
  from Delta.exceptional(e) (e = max(G(g_0), B)) once m >= 360*e^(14.3).
  (c2) Because L13674's threeFold constant is triple-exponential in
  (1/eps)^(C_0), its optimal moving-GCD rate is
  eps_Vojta(m) = Theta((log log log m)^(-1/C_0)), strictly beaten by
  Clause (a)'s L13653 rate by one full exponential tower level.
  (c3) Neither L13653 nor L13674 breaks the unbounded-rank cycle wall
  or the GF(2)[t] Frobenius fence (witnessed by w = (6, 2, 1, 1, 1, 1, 2)
  at (K, A) = (7, 14), where deg gcd(rho_t(w), Delta_t) = 8 >= A/2 = 7).
status: proved
tier: 0
depends_on: [L328, L13653, L13674, L13677]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/_proof|_proof]]: Proof of L13686: effective BCZ moving-GCD at exponent -1/3 via
single-call n = 0 L13653 and L328 Rhin elimination, effective
conductor order growth at exponent 1 - o(1) via unitriangular p = 2
frame and L13677(b), and L13674 Silverman blowup comparison with
GF(2)[t] Frobenius fence.

[[theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/evidence/_index|evidence/]]: Exact int, Fraction Gaussian elimination, GF(2)[t] polynomial GCD,
and asymptotic verification suite (21 checks) for L13686: BCZ
telescoping and primitivity, full-rank hyperplane polynomial map,
uniform r < 27/eps^3 and -1/3 feasibility, generalized conductor
telescoping and linear-r order scaling, Bl_((1,1))(P^1 x P^1)
intersection ring, 5-chart blowup atlas and Bounded-H L328 escape,
tower comparison, and GF(2)[t] Frobenius fence.

***

**Conditional on provisional Alpöge statements `L13653` and `L13674`, this card establishes an effective BCZ moving-GCD bound at exponent `-1/3`, effective conductor order growth at exponent `1 - o(1)`, and an effective Silverman blowup moving-GCD via `L13674` showing that `L13653` beats `L13674` by one full exponential tower level.**

## Significance and scope

In Bugeaud–Corvaja–Zannier (2003), the Subspace Theorem is called at
fixed precision index $n = 0$ ($\delta = 1$) while the dimension scales
as $r = (k + 1)(h + 1) - 1 < 27/\varepsilon^3$. Clause (a) carries out
this exact single-call `L13653` construction together with
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
(Rhin 1987) hyperplane elimination, obtaining the `-1/3` effective rate
$5 m (\frac{\log_2\log_2\log_2 m}{\log_2\log_2 m})^{1/3}$ (twice as
sharp as a naive fixed-dimension `-1/6` precision optimization).

Clause (b) applies the same telescoping framework with a unitriangular
$p = 2$ frame (cancelling $2^{hS}$ identically) to any supercritical
conductor $M \mid (3^\Delta - 2^S)$ with $\log M \ge c L$. Because
$k = \lceil (6\log 3)/c \rceil$ is fixed, the dimension
$r = (k + 1)(h + 1) - 1 = O_c(h)$ grows only linearly in $h$, yielding
exponent `1 - o(1)` for $\operatorname{ord}_M(2)$ and
$\operatorname{ord}_M(2^S) \gg (\log_2\log_2 L)/(\log_2\log_2\log_2 L)$
via `L13677(b)` minimal-subsum elimination (while noting the honest gap
below exponential-order demands).

Clause (c) evaluates `L13674` (`VojtaConjecture`) on Silverman's fixed
surface $\operatorname{Bl}_{(1,1)}(\mathbb{P}^1 \times \mathbb{P}^1)$,
achieving all-degree moving-GCD effectivity with explicit chart choice
and `L328` escape, while proving that `L13653` outperforms `L13674` in
quantitative rate by an entire exponential tower level and that neither
statement breaches unbounded cycle rank or the $\mathbb{F}_2[t]$
Frobenius fence.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
  and [[../library/alpoge_2026_diophantine_statements/effective_subspace|effective_subspace]]:
  supplies the single-call $n = 0$ effective Subspace Theorem
  (`singleBound`) powering Clauses (a) and (b) and benchmarked against
  `L13674` in Clause (c2).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]]
  and [[../library/alpoge_2026_diophantine_statements/vojta_conjecture|vojta_conjecture]]:
  supplies `vojtaExplicit` and `vojtaBothDegrees` (`threeFold` /
  `fiveExponentials`) applied to $\operatorname{Bl}_{(1,1)}(\mathbb{P}^1 \times \mathbb{P}^1)$
  in Clause (c).
- [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  supplies Effective Evertse Corollary 1 (Clause (b) of `L13677`) used
  to kill the minimal vanishing subsum of $P(2^{m'}, 3^\Delta 2^{-S}) = 0$
  in Clause (b).
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  (tier 1): supplies the effective linear-form lower bound in $\log 2$
  and $\log 3$ used to kill the hyperplane polynomial $P(2^m, 3^m) = 0$
  in Clause (a) and escape `Delta.exceptional` in Clause (c1).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from
the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/evidence/main.py
```

Both the default run and `--quick` execute all 21 checks in under one
second.

## Current standing

Proved conditionally, tier 0. This card has **provisional conditional
standing**: its conclusions depend on the unreleased statements-only
imports `L13653` and `L13674` (from `statements_only.tar.gz`, treated
as proved for now pending release of their proofs). The deduction from
those imports (with `L13677(b)` and tier-1 `L328`) to Clauses (a)–(c)
has survived independent fresh-context hostile verification, including
exact column-rank checks on $c \mapsto P(u, v)$, the uniform analytic
bound $r < 27/\varepsilon^3$ across $(0, 1/2]$, exact generalized
telescoping on supercritical conductors, and the explicit $\mathbb{F}_2[t]$
Frobenius fence check.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653` and
      `L13674` are publicly released and audited.
- [ ] Extend Clause (b) to handle multi-prime conductors where
      $\log M = o(L)$ via a joint $(k, h)$ tradeoff.
