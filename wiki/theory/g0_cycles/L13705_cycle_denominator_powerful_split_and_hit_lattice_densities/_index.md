---
name: theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities
desc: |
  Conditional squarefree-powerful split of cycle denominators D = 2^n - 3^K
  (zero powerful D for n >= n_pow and linear P^+(2^n - 3^K) floor from L13637,
  L13653, and L328) and exact rank-2 Collatz hit-lattice prime densities
  (0.69750135..., 0.576586..., 0.282951...) with coupled {2, 3}-adic
  entanglement and mod-24 parity laws from L13655, L13639, L13645, and L13687.
tags: []
sources: []
id: L13705
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13637, L13653, L13655,
  L13639, L13645).
  (a) ARITHMETIC OF CYCLE DENOMINATORS D = 2^n - 3^K > 0 (n, K >= 1, FROM
  L13653, L13637, L328): Factor D = D_sf * D_pow uniquely with
  gcd(D_sf, D_pow) = 1, D_sf := prod_{p || D} p, and
  D_pow := prod_{p^2 | D} p^(v_p(D)), with the convention P^+(1) := 1 for
  the degenerate case (n, K) = (2, 1), D = 1.
  (a1) On L13653 (r = 2, R = 3, d = 1, n = 0; B_{2,3,1,0} :=
  singleBound(2, 3, 1, 0) = 2^(96^76 * 2^14)),
  n*ln 2 <= ln 2 + B_{2,3,1,0} * (1 + ln(6*rad(D))) and
  P^+(2^n - 3^K) > (ln 2 / (1.000081 * B_{2,3,1,0}))*(n - 1) -
  (1 + ln 6)/1.000081.
  (a2) On L13637 and L328 (any integer n_abc >= 0, eps := 1/(n_abc + 1),
  K_abc(n_abc) := tower(3, 12*n_abc + 90)),
  rad(D) >= (1/6) * K_abc(n_abc)^(-1/(1 + eps)) * 2^(n/(1 + eps)),
  P^+(2^n - 3^K) > (ln 2 / (1.000081*(1 + eps)))*n -
  ln(6*K_abc(n_abc)^(1/(1 + eps)))/1.000081,
  D_pow <= 36 * K_abc(n_abc)^(2/(1 + eps)) * 2^(2*eps*n/(1 + eps)), and
  D_sf >= (ln 2 / (12996 * K_abc(n_abc)^(2/(1 + eps)))) * K^(-133/10) *
  2^(((1 - eps)/(1 + eps))*n).
  In particular, at n_abc = 2 (eps = 1/3), D = 2^n - 3^K is never powerful
  (squarefull) for any n >= n_pow :=
  ceil(4*log_2(12996/ln 2) + 6*log_2 K_abc(2)).
  (b) EXACT RANK-2 COLLATZ HIT-LATTICE PRIME DENSITIES (FROM L13655, L13639,
  L13645, L13687, L73): For every prime p >= 5, the hit lattice
  Lambda_p := {(n, K) in Z^2 : 2^n == 3^K (mod p)} has covolume
  det(Lambda_p) = [Z^2 : Lambda_p] = |<2, 3> mod p| = lcm(ord_p(2), ord_p(3)),
  and every (n, K) in Lambda_p obeys s_p | n and t_p | K where
  s_p := [<2, 3> : <3>] and t_p := [<2, 3> : <2>] (gcd(s_p, t_p) = 1).
  (b1) Maximal-covolume primes M_{2,3} := {p : det(Lambda_p) = p - 1}: for
  every squarefree m >= 1, [Q(zeta_m, 2^(1/m), 3^(1/m)) : Q] = m^2 * phi(m),
  yielding natural density
  delta(M_{2,3}) = prod_{l prime} (1 - 1/(l^2*(l - 1))) = 0.69750135...
  (b2) Unobstructed-K primes U_K := {p : t_p = 1} and unobstructed-n primes
  U_n := {p : s_p = 1}: Q(sqrt(-3)) is the sole entanglement in the infinite
  rank-2 Kummer tower, yielding exact symmetry and coupled {2, 3}-adic excess
  +27/5824:
  delta(U_K) = delta(U_n) = (921/1456) * prod_{l >= 5} (1 - l/(l^3 - 1)) =
  0.576586...
  (b3) Zero-divisibility-constraint primes E_{2,3} := {p : ord_p(2) =
  ord_p(3)}: coupled {2, 3}-adic excess +27/1456 yields
  delta(E_{2,3}) = (71/208) * prod_{l >= 5} (1 - 2*l/(l^3 - 1)) = 0.282951...
  (b4) Mod-24 parity-obstruction partition: unconditionally, p == 7, 17
  (mod 24) forces 2 | t_p (p not in U_K); p == 11, 13 (mod 24) forces 2 | s_p
  (p not in U_n); p == 5, 19 (mod 24) forces v_2(ord_p(2)) = v_2(ord_p(3)) >= 1;
  p == 23 (mod 24) forces v_2(ord_p(2)) = v_2(ord_p(3)) = 0; and on
  p == 1 (mod 24), conditional 2-adic densities under L13655 are exactly
  19/28 for v_2(ord_p(2)) >= v_2(ord_p(3)) and 5/14 for equality.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13637, L13653, L13655, L13639, L13645, L13687, L73, L328]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_proof|_proof]]: Complete proof of L13705: squarefree-powerful split and linear smoothness of
D = 2^n - 3^K from L13653, L13637, and L328, plus commutator-subgroup,
Kronecker-Weber, and F_{r+1} Kummer-disjointness proof of exact rank-2
hit-lattice prime densities and mod-24 parity laws.

[[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/evidence/_index|evidence/]]: Verification suite for L13705 checking D = D_sf * D_pow identities, strict
1 - exp(-Lambda_0) > (ln 2 / 361) K^(-133/10) and 36*361 = 12996, exact
n = 473 cutoff for n^(133/10) < 2^(n/4), exact rational coupled {2, 3}-adic
factors (921/1456, 71/208, 19/28, 5/14), Euler products with wheel-30 tail
bracket, and empirical/deterministic mod-24 verification on primes up to 300000.

***

## Significance and scope

Every nontrivial positive $T$-cycle of length $n$ and $K$ odd steps has denominator $D = 2^n - 3^K > 0$, whose prime divisors $p \mid D$ are governed by the rank-$2$ Collatz hit lattice $\Lambda_p = \{(n, K) \in \mathbb{Z}^2 : 2^n \equiv 3^K \pmod p\}$ (`L73`). `L13705` advances both sides of the denominator arithmetic:

- **Squarefree dominance & linear smoothness of $2^n - 3^K$ (Clause (a)):** Under `L13653` and `L13637` + `L328`, $P^+(2^n - 3^K)$ grows linearly in $n$, $1 - o(1)$ of the bits of $2^n - 3^K$ lie in exact-first-power primes $p \parallel D$, and $D = 2^n - 3^K$ is never powerful (squarefull) for $n \ge n_{\mathrm{pow}}$.
- **Exact rank-$2$ hit-lattice prime densities (Clause (b)):** Extending [[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|L13687]] from rank-$1$ Artin sets to the rank-$2$ tower $\mathbb{Q}(\zeta_m, 2^{1/m}, 3^{1/m})$, commutator-subgroup and Kronecker–Weber disjointness isolate $\mathbb{Q}(\sqrt{-3})$ as the unique entanglement, pinning $\delta(\mathcal{M}_{2, 3}) = 0.69750135...$ (cross-linked with [[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702]] Clause (d)'s mod-$p$ affine expansion), $\delta(\mathcal{U}_K) = \delta(\mathcal{U}_n) = 0.576586...$, $\delta(\mathcal{E}_{2, 3}) = 0.282951...$, and exact mod-$24$ parity laws.
- **Honest thin-sequence boundary:** Exactly as in `L13687` Boundary 2 (`THIN-ARTIN`), $\mathcal{M}_{2, 3}$, $\mathcal{U}_K$, $\mathcal{U}_n$, and $\mathcal{E}_{2, 3}$ are positive-density prime sets while $D = 2^n - 3^K$ is exponentially sparse, so neither `L13655` nor `L13639`/`L13645` pins the prime factorization of an individual cycle denominator toward [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] or [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]].

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]], and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]] are the provisional statements-only imports (`https://alpo.ge/statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs unreleased).
- [[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|L13687]] supplies the Artin–Kummer GRH bridge from `L13655` + `L13639` + `L13645`; [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]] supplies the Collatz hit-lattice framework; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies the effective linear-form lower bound on $n \ln 2 - K \ln 3$.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem** (the deterministic mod-$24$ laws on $p \not\equiv 1 \pmod{24}$ in Clause (b4) are unconditional). Depends on the unreleased statements-only imports `L13637`, `L13653`, `L13655`, `L13639`, and `L13645` (`https://alpo.ge/statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs unreleased), treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13637`, `L13653`, `L13655`, `L13639`, and `L13645` are released and independently verified.
