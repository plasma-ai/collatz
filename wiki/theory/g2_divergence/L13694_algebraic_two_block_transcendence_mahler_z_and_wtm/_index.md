---
name: theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm
desc: |
  Effective algebraic single-index height floors, transcendence, and 2-adic
  transcendence measures for L1206/L9960/L9400 across all degrees d >= 1 from
  L13653 over number fields, sharp L13650 vs L13653 algebraic Mahler Z_{p/q}
  and close-repetition ceilings, and 4-way quantitative L13598 (w_tm) obstruction.
tags: []
sources: []
id: L13694
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13650, L13651, L13674, L13666, L13667).
  (a) SINGLE-INDEX EFFECTIVE ALGEBRAIC HEIGHT FLOOR, TRANSCENDENCE, AND 2-ADIC
  TRANSCENDENCE MEASURE ON TWO-BLOCK SEEDS (FROM L13653): Let (B_0, B_1) be any
  of the six ordered admissible two-block pairs (L1206, L9960, L9400, and their
  swaps), with parameters (O_0, O_1), (L_0, L_1), x_0^*, x_1^*, gamma,
  rho <= 8/9, and kappa_pair as in L13684. Let m >= 1, K >= m, d >= 1, let
  0 <= I_0 < ... < I_{K+1} define the finite prefix W_{K+1}, and suppose
  delta > 0 satisfies Q_{K+1} - d*P_{K-m}*log_2 3 >= d*delta*P_K. Put
  n := ceil(2*log_2 3 / delta) and B := singleBound(m + 2, m + 3, d, n).
  (a1) Every algebraic 2-adic integer x_0 in Q_bar intersect Z_2 of degree
  d = [Q(x_0) : Q] >= 1 whose shortcut Collatz 2-adic parity word starts with
  W_{K+1} obeys
  h(x_0) >= min(((P_K*ln 3)/B - (1 + ln kappa_pair + d*ln(6*d))) / (d^2*(d - 1) + 1),
  (G_min(K, m)*ln 2) / (2*d*(2*4^(m + 2)*(m + 3)^2 + 1)) - (1 + ln kappa_pair)).
  (a2) For every infinite switch schedule with liminf_{k -> infinity} I_{k+1}/I_k > 1,
  the 2-adic limit x(c) is transcendental over Q (x(c) not in Q_bar).
  (a3) Whenever I_{k_0} >= 1 and 1 < alpha <= I_{k+1}/I_k <= Lambda for all
  k >= k_0, for every degree bound D >= 1 (choosing minimal m >= 1 with
  alpha^(m + 1) > D*O_0*(log_2 3)/L_0 and valid delta > 0), there is an explicit
  C_tr(c, D, delta) > 0 and exponent
  mu_tr(D) := max((L_0*Lambda^2*ln 2 / (O_0*ln 3))*(D^2*(D - 1) + 1)*B(m+2, m+3, D, n),
  4*D*Lambda^(m + 1)*(2*4^(m + 2)*(m + 3)^2 + 1) / min(1, alpha - 1)) + 1
  such that every algebraic x_0 in Q_bar intersect Z_2 of degree <= D obeys
  |x(c) - x_0|_2 >= C_tr(c, D, delta) * exp(-mu_tr(D) * h(x_0)).
  (b) EFFECTIVE ALGEBRAIC MAHLER Z_{p/q} DICHOTOMY, CLOSE-REPETITION CEILING,
  AND EXPONENT -2 WALL (FROM L13650, L13651, L13653, L13674):
  (b1) Let xi in R be an algebraic irrational of degree d >= 2 with primitive
  minimal polynomial f in Z[X], p > q >= 2 coprime (S = {ell | p*q}), and
  eta in (0, 1). Put t := ceil(ln p / ln(1/eta)) - 1 >= 0. Then every n >= 1
  with ||xi*(p/q)^n|| < eta^n satisfies for every eta in (0, 1) (without
  requiring gcd(x_n, p) = 1) via L13650:
  n < max(ln||f||_1 / ln(p/(q*eta)),
  (ridoutExplicit(d, t)*(1 + ln||f||_1 + sum_{ell in S} ln ell) + ln(|xi| + 1)) / ln q)
  (sharpening ln q to ln p when gcd(x_n, p) = 1, x_n != 0). In the deeper
  regime eta < (q/p)^(d - 1), setting delta_eta := ln((q/p)^(d - 1)/eta) > 0
  and n_0 := ceil(2*d*ln p / delta_eta), L13653 over Q(xi) beats L13650 by two
  exponential levels with
  n <= max(ln||f||_1 / ln(p/(q*eta)), 4*d*ln(|xi| + 1) / delta_eta,
  (B(2, 3, d, n_0)*(1 + h(xi) + ln|Delta_K| + d*ln rad(p*q)) + ln(|xi| + 1)) / ln q),
  whereas on (q/p)^(d - 1) <= eta < 1, L13653 at r = 2 loses decay and L13650
  strictly dominates in scope.
  (b2) For Mahler's recurrence x_{n+1} = ceil(3*x_n / 2) (x_0 >= 1) with
  algebraic irrational limit xi = lim x_n*(2/3)^n of degree d >= 2, for every
  epsilon > 0 there is an explicit C_rep(d, h(xi), |Delta_K|, epsilon) such
  that no pair 0 <= a < c with c > C_rep obeys 2^m | (x_c - x_a) with
  m >= (((d - 1)/d)*log_2(3/2) + epsilon)*c.
  (b3) For constant windows {xi*(3/2)^n} < 1/2 with gcd(x_n, 3^n) = 3^(o(n)),
  the Ridout product saturates at 1/(2*g_n*Y_n^2), leaving unrestricted
  algebraic Z_{3/2}-numbers open under L13650, L13651, L13653, and L13674.
  (c) FOUR-WAY QUANTITATIVE OBSTRUCTION ON L13598 (w_tm): For L13598's
  Thue-Morse ramp series S(4/9, z) at z = 4*(4/9)^(d + 1), (i) Archimedean
  Ridout exponent is 2 - log_3 2 = 1.3690702... < 2; (ii) 2-adic exponent is
  1 / log_2 3 = 0.6309297... < 1; (iii) simultaneous {inf, 2, 3}-adic L13653
  suffers exact 2-adic cancellation leaving saving H^(-2*(m+1)/N + O(1/N^2))
  (forcing singleBound >> 2*N^2*ln 3 for both fixed and growing m); and
  (iv) L13598's infinite Mahler orbit and absence of linear Q^2-difference
  equations block L13666, L13667, and L13674. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13650, L13651, L13674, L13666, L13667, L13677, L13684, L13593, L13598, L13624]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_proof|_proof]]: Complete proof of L13694: Hadamard discriminant bound and number-field L13653
transcendence measure for L1206/L9960/L9400, sharp L13650 vs L13653 Mahler
Z_{p/q} dichotomy and Galois-conjugation close-repetition ceiling, and 4-way
quantitative obstruction on L13598 (w_tm).

[[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/evidence/_index|evidence/]]: Verification suite for L13694 checking the Hadamard discriminant bound for
d = 1..5, quadratic 2-adic Hensel lift and height shift on sqrt(17), Condition
(1) subsumption, Odlyzko-Wilf factor-match equivalence and K(3), L13650 vs
L13653 dichotomy, Higham 4/19 control, and exact 2-adic cancellation on L13598
at both z = 1 and z = 4*(4/9)^(d + 1).

***

## Significance and scope

`L13684` lifted `L13624` from qualitative irrationality to effective rational height floors and $2$-adic irrationality measures. Lifting `L13653` to arbitrary number fields $K_{\mathrm{f}} = \mathbb{Q}(x_0)$ of degree $d \ge 1$ upgrades those results to **all algebraic seeds** and settles the conditional landscape for algebraic Mahler $Z_{p/q}$ orbits and `L13598` (`w_tm`):

- **Effective transcendence and $2$-adic transcendence measures on `L1206`/`L9960`/`L9400`:** Placing the pure rational integer vector $\mathbf{x}_K \in \mathbb{Z}^{m+2}$ directly into `L13653` over $K_{\mathrm{f}}$ at the unique embedding place $v_0 \mid 2$ ($e_{v_0} f_{v_0} = 1$) with a 3-line Hadamard bound $|\Delta_{K_{\mathrm{f}}}| \le d^d e^{d^2(d - 1) h(x_0)}$ proves $x(c) \notin \overline{\mathbb{Q}}$ for every $\liminf I_{k+1}/I_k > 1$ and gives an explicit finite-degree $2$-adic transcendence measure $\mu_{\mathrm{tr}}(D)$.
- **Sharp `L13650` vs `L13653` algebraic Mahler $Z_{p/q}$ dichotomy & close-repetition ceiling:** `L13650` covers all $\eta \in (0, 1)$ without requiring $\gcd(x_n, p) = 1$ (using $Y_n > q^n / (|\xi| + 1)$ and Cauchy's $|\xi| > \|f\|_1^{-1}$), while `L13653` beats `L13650` by two exponential levels on $\eta < (q/p)^{d-1}$ and yields an effective close-repetition ceiling via $r = 3 \to r = 2$ descent + Galois conjugation. Constant-window algebraic $Z_{3/2}$-numbers saturate at exact exponent $-2$.
- **4-way quantitative `L13598` (`w_tm`) obstruction:** Quantifies why none of the provisional imports resolves irrationality of the Thue–Morse ramp series $S(4/9, z)$ at $z = 4(4/9)^{d+1}$.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/_index|L13650]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/_index|L13651]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/_index|L13666]], and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/_index|L13667]] are the provisional statements-only imports, building on [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] and [[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_index|L13684]].
- [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]] and [[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]] supply the finite two-block telescoping display (68) and multi-gap framework; [[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|L13598]] supplies the `w_tm` ramp series and Mahler/difference-equation obstruction.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports `L13653`, `L13650`, `L13651`, `L13674`, `L13666`, and `L13667`, treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653`, `L13650`, `L13651`, `L13674`, `L13666`, and `L13667` are released and independently verified.
