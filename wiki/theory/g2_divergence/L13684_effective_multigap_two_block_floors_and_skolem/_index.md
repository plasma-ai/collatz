---
name: theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem
desc: |
  Conditional on provisional Alpoge statements L13653, L13666, and
  L13667, establishes a single-index effective finite-prefix multi-gap
  rational height floor and explicit 2-adic irrationality exponent
  across all six ordered two-block pairs of L1206, L9960, and L9400,
  together with polynomial-in-height Skolem ceilings for 1-parameter
  Collatz templates, squarefree minimal-polynomial L269(d) trace
  decidability, and exact structural boundaries.
tags: []
sources: []
id: L13684
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13666, L13667).
  (a) EFFECTIVE SINGLE-INDEX FINITE-PREFIX MULTI-GAP HEIGHT FLOOR AND
  2-ADIC IRRATIONALITY MEASURE (from L13653, L13677, L13593, L13624):
  Let (B_0, B_1) be any of the six ordered admissible two-block pairs
  from L1206 ((110)^5 10, (110)^6 10), L9960 (110, 101), L9400
  (1110110, 1101110), and their swaps, with block lengths (L_0, L_1),
  odd counts (O_0, O_1), D_a = 3^(O_a) - 2^(L_a) > 0, contraction
  factors r_a = 2^(L_a) / 3^(O_a), rho = max(r_0, r_1) < 1, fixed
  points x_a* in Z_(2) cap Q, gamma = (1 - r_1)(x_0* - x_1*) with
  v_2(gamma) < L_1, and affine-map height factor kappa_pair
  (1419174, 4847346, 54, 72, 9882, 10854 respectively). Let m >= 1 and
  K >= m be integers, and let 0 <= I_0 < I_1 < ... < I_(K+1) define the
  finite block prefix W_(K+1) = B_(a_0) ... B_(a_(I_(K+1))) (a_j = 1
  iff j in {I_0, ..., I_(K+1)}). Put Q_k = L_0(I_k - k) + L_1 k,
  P_k = O_0(I_k - k) + O_1 k, and
  G_min(K, m) = min(Q_(K-m+1), min_(1 <= j <= m-1)(Q_(K-m+j+1) - Q_(K-m+j)), Q_(K+1) - Q_K).
  If delta > 0 satisfies Q_(K+1) - P_(K-m) log_2 3 >= delta P_K, set
  n = ceil((2 log_2 3) / delta) >= 1 and B(m+2, m+3, 1, n) from L13653.
  (a1) Every rational x_0 = A/B in Z_(2) (gcd(A, B) = 1, B >= 1 odd,
  H_rat(x_0) = max(|A|, B)) whose shortcut Collatz parity word begins
  with W_(K+1) satisfies
  ln H_rat(x_0) >= min((P_K ln 3) / B(m+2, m+3, 1, n) - (1 + ln 6),
  ((G_min(K, m) - 1) ln 2) / (4^(m+2) (m+3)^2 + 1) - 1) - ln kappa_pair.
  (a2) Consequently, for any fixed rational height bound H_rat(x_0) <= H,
  a single finite prefix W_(K+1) meeting explicit finite thresholds on
  P_K and G_min(K, m) excludes x_0 (removing both the infinite
  subsequence and diverging-gap requirements of L13624).
  (a3) For every infinite switch schedule c with I_(k_0) >= 1 and
  1 < alpha <= I_(k+1)/I_k <= Lambda for all k >= k_0, taking the
  minimal integer m >= 1 with alpha^(m+1) > (O_0 log_2 3)/L_0 and any
  delta in (0, (alpha/O_0)(L_0 - O_0 (log_2 3)/alpha^(m+1))), the
  2-adic limit x(c) in Z_2 satisfies
  |x(c) - x_0|_2 >= C_eff(c, delta) H_rat(x_0)^(-mu_eff)
  for all x_0 in Z_(2), with explicit C_eff(c, delta) > 0 and finite
  mu_eff = max((L_0 Lambda^2 ln 2)/(O_0 ln 3) B(m+2, m+3, 1, n),
  (2 Lambda^(m+1) (4^(m+2) (m+3)^2 + 1)) / min(1, alpha - 1)) + 1.
  (b) EFFECTIVE SKOLEM-POSITIVITY CEILINGS, L269(d) TRACE DECIDABILITY,
  AND BOUNDARIES (from L13667, L13666, L269):
  (b1) For any 1-parameter exponential Collatz word family
  w(k) = u_0 v_1^k u_1 ... v_s^k u_s (s >= 1, |v_j| >= 1), any integer
  M >= 1, and any fixed rational candidate x_0 = A/B of height <= M, the
  cleared cycle realization defect u_(w,x_0)(k) = D_w(B rho(w(k)) - A Delta(k)) in Z
  satisfies an automatically separable integer linear recurrence of
  exact order N = s + 1 with distinct positive integer roots
  lambda_i = 2^(sum_(j<i) |v_j|) 3^(sum_(j>=i) O(v_j)) and integer height
  bound H = C_w M (covering both recurrence coefficients |a_i| <= C_w <= C_w M
  and initial values |u_(w,x_0)(j)| <= C_w M for an integer C_w >= 1 depending
  only on w). Respecting L13667's reversed Group I vs. forward Group II
  indexing, whenever u_(w,x_0) is not identically zero, every cycle
  realization with Delta(k) != 0 obeys the polynomial-in-M ceiling
  k <= B_Sk(s + 1, C_w M) = O_(s,w)(M^(P(s+1) + (s+1)^2)); positivity
  is decided explicitly via L13667 at tower(7, (s+1)! + C_w M + 490)
  and existentially on residue classes via L13666.
  (b2) For the fixed-depth-R* census transfer matrix B_c(q) of L269(d)
  (c odd nonzero, q in Z_(>=1)), the squarefree minimal polynomials
  mu_(B_c(q)) = rad(chi_(B_c(q))) and
  mu_disc = rad((X - q^2) chi_(B_c(q))) in Z[X] are monic, separable,
  and nonzero at 0, annihilating tr(B_c(q)^k) and
  tr(B_c(q)^k) - q^(2k) respectively; hence zero-set finiteness,
  periodicity, and positivity are decidable at every fixed depth R*
  via L13667 (explicit tower 7) and L13666 (existential computable
  threshold).
  (b3) Exact scope boundaries: L13666 and L13667 do not decide
  varying-x_0 divisibility Delta(k) | rho(w(k)), the infinite-depth
  limit R* -> infinity of L269(c)'s cycle-half identity
  zeta_(+1)^real(u, z) = (1 - u z^2)^(-1), or non-commuting
  two-generator affine semigroups {B_0, B_1}^infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: [L269, L13593, L13624, L13653, L13666, L13667, L13677]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_proof|_proof]]: Proof of L13684: single-index effective finite-prefix multi-gap
rational height floor and 2-adic irrationality exponent for all six
ordered pairs of L1206, L9960, and L9400, plus separable order-(s+1)
Collatz Skolem-positivity ceilings, squarefree minimal-polynomial
L269(d) trace decidability, and scope boundaries.

[[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/evidence/_index|evidence/]]: Exact int, Fraction, polynomial GCD, and 256-bit flint.arb
verification suite (12 checks) for L13684: all six two-block pairs
and finite-prefix valuation checks, L13653 automatic subsumption,
bounded-ratio irrationality stress test, reversed-vs-forward L13667
indexing, and L269(d) separable trace recurrences for c = -1 and c = +5.

***

**Conditional on provisional Alpöge statements `L13653`, `L13666`, and `L13667`, every finite two-block prefix of `L1206`, `L9960`, and `L9400` yields a single-index explicit rational height floor and finite 2-adic irrationality exponent, while 1-parameter exponential Collatz templates and fixed-depth `L269(d)` census traces become effectively Skolem- and positivity-decidable up to three sharp structural boundaries.**

## Significance and scope

Clause (a) upgrades the qualitative ineffective irrationality result of
[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]]
in two structural ways simultaneously. First, by combining `L13653`'s
explicit `singleBound` and $(T, n)$-independent hyperplane height bound
with the exact valuation inequality $v_2(\gamma) < L_1$ across all six
ordered pairs of
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]],
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]],
and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]],
it removes both the infinite pigeonhole subsequence $\mathcal{K}'$ and
the diverging-gap hypothesis $\min_j (I_{K-m+j+1} - I_{K-m+j}) \to +\infty$,
yielding a single-index finite-prefix rational height floor. Second, for
every bounded-ratio exponential switch schedule
$1 < \alpha \le I_{k+1}/I_k \le \Lambda$, it delivers an explicit finite
effective $2$-adic irrationality exponent $\mu_{\mathrm{eff}}$ (whereas
super-exponential schedules $I_{k+1}/I_k \to \infty$ can produce $2$-adic
Liouville numbers with $\mu_2 = \infty$ and retain the finite-prefix
height floor).

Clause (b) pins down the exact reach of `L13667` (`SkolemProblem`) and
`L13666` (`SkolemPositivity`) on Collatz recurrences while respecting
`L13667`'s reversed Group I vs. forward Group II coefficient indexing.
Any 1-parameter exponential word family $w(k)$ against a fixed rational
candidate $x_0$ of height $\le M$ automatically produces a separable
order-$(s + 1)$ integer recurrence with polynomial-in-$M$ Skolem ceiling
whenever $u_{w, x_0} \not\equiv 0$ and $\Delta(k) \neq 0$, and every
fixed-depth `L269(d)` census transfer matrix $B_c(q)$ is diagonalizable
over $\mathbb{C}$ with nonzero eigenvalues so its squarefree minimal
polynomial $\operatorname{rad}(\chi_{B_c(q)})$ cleanly satisfies the
separability hypothesis even when $\chi_{B_c(q)}$ has repeated factors
(such as $c = +5$ or $(X - q^2)\chi_{B_{+1}(q)}$). Clause (b3) records
why neither statement closes varying-$x_0$ divisibility, infinite-depth
`L269(c)`, or non-commuting two-block semigroups.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
  and [[../library/alpoge_2026_diophantine_statements/effective_subspace|effective_subspace]]:
  supply the explicit effective Subspace Theorem cutoff `singleBound`
  and $(T, n)$-independent hyperplane height bound used in Clause (a).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/_index|L13667]]
  and [[../library/alpoge_2026_diophantine_statements/skolem_problem|skolem_problem]]:
  supply Group I (`SkolemDecidable`, `skolemBound_explicit`,
  `skolemZerosPeriodic_explicit`, reversed coefficients) and Group II
  (`positivityDecision`, `positivity_explicit` with `tower 7`, forward
  coefficients) used in Clause (b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/_index|L13666]]
  and [[../library/alpoge_2026_diophantine_statements/skolem_positivity|skolem_positivity]]:
  supply `positivitySimple` and existential computable
  `SignThresholdEffective` (forward coefficients) used in Clause (b).
- [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  records the canonical `L13653` height conventions (`affineHeight`,
  `formHeight`, `listHeight`) and primitive-scaling framework shared
  across the conditional cascade.
- [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]]
  (tier 0): supplies the exact finite telescoping identity
  (`L13593/_proof.md` display (68)) and two-block invariants for Clause (a).
- [[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]]
  (tier 0): supplies the $(m + 2)$-dimensional lattice vector and linear
  form frame architecture upgraded to single-index effective form in
  Clause (a).
- [[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269]]
  (tier 0): supplies the block-diagonal cyclic-shift census transfer
  matrix $B_c(q)$ in Clause (d) and the explicit $c = -1, +5$ examples
  in Clause (b).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from
the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/evidence/main.py
```

Both the default run and `--quick` execute all 12 exact `int`,
`Fraction`, polynomial GCD, and 256-bit `flint.arb` checks in under
one second.

## Current standing

Proved conditionally, tier 0. This card has **provisional conditional
standing**: its conclusions depend on the unreleased statements-only
imports `L13653`, `L13666`, and `L13667` (from `statements_only.tar.gz`,
treated as proved for now pending release of their proofs). The
deduction from those imports to Clauses (a)–(b) has survived independent
fresh-context hostile verification, including executable counterexample
and regression checks on both the bounded-ratio irrationality measure
and the squarefree minimal-polynomial reduction.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653`,
      `L13666`, and `L13667` are publicly released and audited.
- [ ] Investigate whether effective $2$-adic irrationality exponents
      from Clause (a3) can be sharpened via direct lower-dimension
      Padé approximants on specific bounded-ratio schedules.
