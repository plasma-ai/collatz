---
name: theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors
desc: |
  Unconditional prime-support classification of nontrivial positive T-cycles
  (omega(C) >= 3 and effective prime/radical ceilings forcing omega(C) = 3
  finiteness), plus conditional arbitrary-circuit cycle radical, smoothness,
  geometric-mean radical, and peak-drop bounds from L13653 and L13637.
tags: []
sources: []
id: L13703
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13637) FOR PARTS
  (b)-(c); PART (a) IS UNCONDITIONAL.
  For any nontrivial positive T-cycle C with K >= 1 odd elements y_1, ..., y_K
  in Syracuse order 3*y_i + 1 = 2^(a_i) * y_{i+1}, n = sum_{i=1}^K a_i,
  y_min = min_i y_i, and y_max = max_i y_i, define the odd prime support
  S_C := {p odd prime : exists i with p | y_i}, omega(C) := |S_C|,
  R_C := prod_{p in S_C} p = rad(prod_{i=1}^K y_i), and P^+(C) := max S_C.
  (a) UNCONDITIONAL PRIME-SUPPORT CLASSIFICATION (L3, L77, L328, L13628;
  ZERO ALPOGE AXIOMS): Every nontrivial positive T-cycle satisfies
  omega(C) >= 3 (omega(C) = 1 is impossible; omega(C) = 2 forces even K and
  7^(K/2) <= y_max < exp(U(K)) where U(K) := (K - 1)*ln(3/2) +
  (1/6)*ln((2*K + 3)/3) + ln(120/ln 2) + (143/10)*ln K, forcing K <= 132,
  contradicting L13628(1a)'s K >= 12276). Every nontrivial positive T-cycle
  with omega(C) = 3 (S_C = {p < q < r}) satisfies
  1/ln p + 1/ln q + 1/ln r > 1.19920753... (from U(12276)/12276 =
  0.41694201...), forcing p in {5, 7, 11}, q <= 31, r <= 6145850
  (asymptotically r <= 27243), and R_C = p*q*r <= 215104750 < 2.16 * 10^8,
  hence at most finitely many nontrivial positive T-cycles have omega(C) = 3.
  (b) ARBITRARY-CIRCUIT SMOOTHNESS AND RADICAL FLOOR (FROM L13653 AT r = 2,
  R = 3, d = 1, n = 0): Put B_{2,3,1,0} := singleBound(2, 3, 1, 0) =
  2^(96^76 * 2^14) (log_2 log_2 B_{2,3,1,0} = 514.457...). Every nontrivial
  positive T-cycle of arbitrary circuit count m obeys
  ln(3*y_max + 1) <= B_{2,3,1,0} * (1 + ln(6*R_C)) and
  P^+(C) > (1/1.000081) * (ln(3*y_max + 1)/B_{2,3,1,0} - 1 - ln 6). In
  particular, every Y-smooth T-cycle (P^+(C) <= Y, arbitrary m) satisfies
  ln(3*y_max + 1) <= B_{2,3,1,0} * (1 + ln 6 + 1.000081*Y), and every
  omega(C) = 3 cycle satisfies ln(3*y_max + 1) < 22*B_{2,3,1,0} and
  K < 83*B_{2,3,1,0}. Analogously, every negative T-cycle (equivalently
  positive 3x - 1 cycle with maximum odd magnitude |y|_max) satisfies
  ln(3*|y|_max) <= B_{2,3,1,0} * (1 + ln(6*R_C)) via the swapped Archimedean
  frame f_I(infty) = {L_1, L_2}.
  (c) ARBITRARY-CIRCUIT SHARP SLOPE-1 RADICAL FLOOR, GEOMETRIC-MEAN RADICAL
  FLOOR, AND PEAK-DROP EXCLUSION (FROM L13637): For any integer n_abc >= 0,
  put eps := 1/(n_abc + 1) and K_abc(n_abc) := tower(3, 12*n_abc + 90). Every
  nontrivial positive T-cycle of arbitrary circuit count m obeys:
  (c1) R_C >= (1/6) * ((3*y_max + 1)/K_abc(n_abc))^(1/(1 + eps)) and
  P^+(C) > (1/(1.000081*(1 + eps))) * (ln(3*y_max + 1) - ln K_abc(n_abc)) -
  (ln 6)/1.000081;
  (c2) (prod_{i=1}^K rad(y_i))^(1/K) >=
  (6^(1 + eps) * K_abc(n_abc))^(-1/(2*(1 + eps))) *
  (2^(n/K) * (prod_{i=1}^K y_i)^(1/K))^(1/(2*(1 + eps))) >
  (6^(1 + eps) * K_abc(n_abc))^(-1/(2*(1 + eps))) *
  (3*y_min)^(1/(2*(1 + eps)));
  (c3) if any odd element y_0 in C satisfies rad(y_0) <= y_0^theta
  (theta in [0, 1)) and its Syracuse step 3*y_0 + 1 = 2^a * y_1 drops by
  2^a >= y_0^(theta + delta) (delta > 0), then with n_delta := ceil(2/delta)
  and eps_delta := 1/(n_delta + 1) < delta/2, we have
  y_0^(delta/2) < (1/3) * K_abc(n_delta) * 24^(1 + eps_delta). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13637, L3, L77, L328, L13628]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_proof|_proof]]: Complete proof of L13703: unconditional omega(C) >= 3 and omega(C) = 3
prime/radical ceilings, L13653 arbitrary-circuit smoothness and negative-cycle
swapped-frame bounds, and L13637 radical, geometric-mean, and peak-drop bounds.

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/evidence/_index|evidence/]]: Verification suite for L13703 checking the harmonic product bound,
monotonicity of U(K)/K, exact omega(C) = 2 cutoff K <= 132, exhaustive
omega(C) = 3 prime and radical ceilings, L13653 exact Lambda = H^(-3)
equalities (positive and swapped negative frames), Schoenfeld theta(p)
bound, and 3x - 1 cycle controls.

***

## Significance and scope

Most Diophantine cycle exclusions (such as `L13680` and `L13693`) require fixing or slowly growing the circuit count $m$. `L13703` operates directly on individual Syracuse steps $3 y_i + 1 = 2^{a_i} y_{i+1}$ and the prime-support graph of $C$, giving results valid for **arbitrary circuit count $m$**:

- **Unconditional prime-support classification (Part (a)):** Without any Alpöge axiom, pairing `L77`'s prime-support closure and disjoint consecutive supports $\gcd(y_i, y_{i+1}) = 1$ with `L328` and `L13628(1a)` ($K \ge 12276$) rules out $\omega(C) \le 2$ ($K \le 132$) and forces every $\omega(C) = 3$ cycle into $p \in \{5, 7, 11\}$, $q \le 31$, $r \le 6{,}145{,}850$, $R_C < 2.16 \times 10^8$, yielding unconditional finiteness via Mahler/Győry. The elementary counting barrier breaks cleanly at $\omega(C) = 4$.
- **Single-exponential smoothness & effective $\omega(C) = 3$ ceilings (Part (b)):** Applying `L13653` at $r = 2, R = 3, d = 1, n = 0$ upgrades $Y$-smooth arbitrary-circuit cycle heights to single-exponential in $Y$ (vs. super-exponential Baker–Wüstholz) and bounds $\omega(C) = 3$ cycles explicitly by $\ln(3 y_{\max} + 1) < 22 B_{2,3,1,0}$ and $K < 83 B_{2,3,1,0}$. Swapping the Archimedean frame handles negative $T$-cycles ($3x - 1$) identically.
- **Sharp slope-$1$ radical/smoothness, geometric-mean radical, and peak-drop exclusion (Part (c)):** `L13637` gives $R_C \ge c_\varepsilon y_{\max}^{1/(1+\varepsilon)}$, linear $P^+(C)$ growth in $\ln y_{\max}$, a cycle-wide geometric-mean radical floor, and exclusion of small-radical peaks followed by large $2$-adic drops, while leaving squarefree large-radical cycles ($\omega(C) \ge 4$, $R_C \ge y_{\max}$) open toward [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## Dependency roles

- [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]], [[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77]], [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]] supply the unconditional cycle product identity, $3 \nmid y_i$ / prime-support closure, Rhin irrationality measure, and $K \ge 12276$ lower bound for Part (a).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]] are the provisional statements-only imports (`https://alpo.ge/statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs unreleased) used in Parts (b) and (c).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **mixed standing: Part (a) is unconditional; Parts (b)–(c) are provisional conditional theorems**. Parts (b)–(c) depend on the unreleased statements-only imports `L13653` and `L13637` (`https://alpo.ge/statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs unreleased), treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing of Parts (b)–(c) if and when proofs for `L13653` and `L13637` are released and independently verified.
