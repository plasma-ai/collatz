---
name: theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries
desc: |
  Conditional on provisional Alpoge statements L13655, L13639, and
  L13645, deduces full Artin-Kummer GRH across all three Collatz Kummer
  families, discharges all seven recorded corpus Kummer-ERH gaps
  (Hooley A_2, exact index-2 density (3/4)A, Erdos-Murty, Kurlberg,
  Kurlberg-Pomerance, |C|=1 inclusion-exclusion Chebotarev, and exact
  Hasse partition with O_k(x^(1/2)(log x)^2) summed error), and proves
  four sharp obstructions including the universal U(y) >= 1 character
  orthogonality barrier.
tags: []
sources: []
id: L13687
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13655, L13639, L13645).
  (a) ARTIN-KUMMER GRH AND EXACT KUMMER FACTORIZATIONS (from L13655,
  L13639, L13645):
  (a1) For every finite Galois extension L/K of number fields and every
  nontrivial irreducible representation rho of Gal(L/K), the Artin
  L-function L(s, rho) extends to an entire function on C whose zeros
  in {Re(s) > 0} all lie on Re(s) = 1/2.
  (a2) ERH and Artin-GRH hold simultaneously across all layers of the
  three Collatz Kummer families: (I) K_n = Q(zeta_n, 2^(1/n)) for
  squarefree n >= 1 of exact degree n phi(n), with
  zeta_(K_ell)(s) = zeta_(Q(zeta_ell))(s) L(s, rho_ell)^(ell - 1) for
  odd primes ell; (II) K_(2,n) = Q(zeta_(2n), (-2)^(1/n)) and
  K_tilde_(4m) = Q(zeta_(8m), 2^(1/(4m))) with
  [Q(zeta_8, 2^(1/4)) : Q(zeta_8)] = 2; (III) for every odd prime
  ell >= 3 and e >= 1, L_(ell,e) = Q(zeta_(ell^e), 3^(1/ell^e)) of
  degree ell^(2e - 1)(ell - 1) and compositum
  M_(ell,e) = Q(zeta_(ell^e), 2^(1/ell^e), 3^(1/ell^e)) of exact
  degree ell^(3e - 1)(ell - 1), Galois group
  (Z/ell^e Z)^2 rtimes (Z/ell^e Z)^x, entire compositum zeta-quotient
  by L13645, and root discriminant
  (1/[M_(ell,e):Q]) log |D_(M_(ell,e))| <= (3e + 1) log ell + log 6.
  (b) DISCHARGE OF ALL SEVEN RECORDED CORPUS KUMMER-ERH GAPS (combining
  Clause (a) with published conditional theorems of Hooley, Lenstra,
  Moree, Serre, Erdos-Murty, Kurlberg, and Kurlberg-Pomerance):
  (b1) Artin primitive-root density delta(A_2) = A = 0.3739558136...
  with error O(x log log x / (log x)^2), and exact index-2 reservoir
  density delta(I_2) = (1/2) A (p = 7 mod 8, odd ord_p(2)) + (1/4) A
  (p = 1 mod 8, even ord_p(2)) = (3/4) A = 0.2804668602...
  (b2) Erdos-Murty (for every function f(p) -> inf as p -> inf,
  ord_p(2) > p / f(p) on density-1 primes), Kurlberg (for every eps > 0,
  ord_N(2) >> N^(1 - eps) on density-1 odd moduli), and Kurlberg-Pomerance
  average order asymptotics.
  (b3) Inclusion-exclusion effective Chebotarev at |C| = 1 via the
  intermediate field M'_(ell,e) = Q(zeta_(ell^e), 3^(1/ell^e), 2^(1/ell))
  of degree ell^(2e)(ell - 1): putting
  P_(ell,e)^(3) := {p prime : p = 1 mod ell^e and 3 in (F_p^x)^(ell^e)} and
  P_(ell,e)^(3, not 2) := {p in P_(ell,e)^(3) : 2 not in (F_p^x)^ell},
  pi_(P_(ell,e)^(3))(x) = (1 / (ell^(2e - 1)(ell - 1))) li(x) + O(x^(1/2) log(3 ell^e x))
  and
  pi_(P_(ell,e)^(3, not 2))(x) = (1 / ell^(2e)) li(x) + O(x^(1/2) log(6 ell^e x)).
  (b4) Exact Hasse 2-adic valuation partition d_k = delta({p : v_2(ord_p(2)) = k})
  with d_0 = 7/24, d_1 = 7/24, d_2 = 1/3, d_k = 1/(3 * 2^k) (k >= 3),
  Chebotarev error O(x^(1/2) log(2^r x)) per finite (r, k) layer, and
  summed ERH error O_k(x^(1/2) (log x)^2) over all r (and
  O(x^(1/2) (log x)^2) for the full 17/24 vs. 7/24 split).
  (c) FOUR SHARP STRUCTURAL BOUNDARIES (from L73):
  (c1) L73(vi) unimodular parity fence: every consecutive convergent
  pair of log_2 3 and its mediant hits (E odd, k even), where every
  prime p | (2^E - 3^k) has (2|p) = +1 and p not in A_2.
  (c2) Exponential thin-sequence sparsity: D_n = |2^(E_n) - 3^(k_n)|
  has O(log X) elements <= X (density 0), outside Hooley/Lenstra and
  Kurlberg density-1 theorems.
  (c3) Universal short-window character-sum orthogonality wall: for
  every odd D >= 3, a in (Z/DZ)^x, 1 <= W <= ord_D(2), and
  1 <= y <= (D - 1)/2, put W_set := {a*2^j mod D : 0 <= j < W},
  c(y) := #{1 <= n <= y : gcd(n, D) = 1},
  S_chi(y) := sum_(1 <= n <= y, gcd(n, D) = 1) chi(n), and
  c_chi := (1/phi(D))*sum_(n in W_set) conj(chi(n)) (the Dirichlet-character
  Fourier coefficients of 1_(W_set) on (Z/DZ)^x). Whenever
  1 <= c(y) <= phi(D) - 1, any uniform nonprincipal character-sum bound
  |S_chi(y)| <= B satisfies B >= 1 and triangle-inequality upper bound
  U(y) = W c(y) / phi(D) + B sum_(chi != chi_0) |c_chi| >= 1 ALWAYS
  (with error >= main term whenever W^2(phi(D) - 1) <= (phi(D) - W)^2
  and c(y) <= phi(D)/2).
  (c4) Twin-blindness: Clauses (a)-(b) depend only on 2^E - 3^k and
  never distinguish 3x + 1 from 3x - 1.
status: proved
tier: 0
depends_on: [L73, L13639, L13645, L13655]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_proof|_proof]]: Proof of L13687: Artin-Kummer GRH from L13655 + L13639, Galois
degrees and discriminant bounds across all three Kummer families with
L13645 Compositum, discharge of all seven corpus Kummer-ERH gaps, and
proof of the four sharp structural boundaries.

[[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/evidence/_index|evidence/]]: Exact integer, Fraction, prime-order, convergent-ladder, and
character-orthogonality verification suite for L13687: Artin A,
index-2 (3/4)A split, exact Hasse valuation partition (7/24, 7/24,
1/3, 1/(3*2^k)), single conjugacy class and |C|=1 inclusion-exclusion
identity, Family III prime densities, L73(vi) unimodular parity
fence, and exact Parseval / U(y) >= 1 character-sum barrier.

***

**Conditional on provisional Alpöge statements `L13655`, `L13639`, and `L13645`, full Artin–Kummer GRH discharges all seven recorded corpus Kummer-ERH gaps cleanly, while four sharp structural obstructions (including the universal $U(y) \ge 1$ character-orthogonality wall) show why ERH alone cannot close `L568`, `L273`, or `L378`.**

## Significance and scope

Clause (a) verifies that `L13655` (ERH for all Dedekind zeta functions
on $\operatorname{Re}(s) > 0$) and `L13639` (Artin holomorphy for every
nontrivial irreducible representation) combine without any missing
meromorphic-continuation or non-vanishing step to yield full Artin GRH
on $\operatorname{Re}(s) > 0$, together with exact Galois degrees,
root-discriminant bounds, and `L13645` (`Compositum`) zeta-quotient
holomorphy across all three Collatz Kummer families.

Clause (b) discharges every recorded Kummer-ERH gap in the corpus:
Hooley's Artin primitive-root density $\mathcal{A}_2$, Lenstra–Moree's
exact index-$2$ density $\delta(\mathcal{I}_2) = \frac{1}{2}A + \frac{1}{4}A = \frac{3}{4}A$,
Erdős–Murty / Kurlberg / Kurlberg–Pomerance average and density-$1$
multiplicative orders, clean $|C| = 1$ inclusion-exclusion effective
Chebotarev on $\mathcal{P}_{\ell, e}^{(3)}$ and
$\mathcal{P}_{\ell, e}^{(3, \neg 2)}$ via $M'_{\ell, e}$, and Hasse's
exact $2$-adic valuation partition ($d_0 = 7/24$, $d_1 = 7/24$,
$d_2 = 1/3$, $d_k = 1/(3\cdot 2^k)$) with $O(x^{1/2}\log(2^r x))$ per
finite $(r, k)$ layer and $O_k(x^{1/2}(\log x)^2)$ summed over $r$.

Clause (c) proves four hard obstructions that remain unbroken even
under full ERH + Artin + Dedekind: the
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]`(vi)`
unimodular parity fence barring $\mathcal{A}_2$ from infinitely many
convergent rungs, exponential thin-sequence sparsity of
$|2^{E_n} - 3^{k_n}|$, the universal character-orthogonality identity
$U(y) \ge 1$ proving that no uniform per-character bound $B$ can ever
certify an anchored short window empty, and twin-blindness between
$3x + 1$ and $3x - 1$.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]]
  and [[../library/alpoge_2026_diophantine_statements/extended_riemann_hypothesis|extended_riemann_hypothesis]]:
  supplies entire $(s - 1)\zeta_F(s)$ with all zeros in
  $\operatorname{Re}(s) > 0$ on $\operatorname{Re}(s) = 1/2$, driving
  Clauses (a) and (b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]]
  and [[../library/alpoge_2026_diophantine_statements/artin_holomorphy|artin_holomorphy]]:
  supplies holomorphy of every nontrivial irreducible Artin
  $L$-function $L(s, \rho)$, eliminating pole cancellation in Clause (a1).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]]
  and [[../library/alpoge_2026_diophantine_statements/dedekind_conjecture|dedekind_conjecture]]:
  supplies `Compositum` zeta-quotient holomorphy for Family III
  $M_{\ell, e}$ in Clause (a2) (note this abelian relative quotient also
  follows from `L13639`).
- [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]:
  supplies the `(vi)` quadratic-character parity criterion driving
  Clause (c1). (Corpus context cards `L568`, `L273`, and `L378` are
  discussed in Significance as targets left open by Clauses (a)–(c),
  not premises of the proof.)

## How to verify

Read [the proof page](_proof.md), then run the verification suite from
the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/evidence/main.py
```

The default run checks all odd primes up to `300,000` (about 1–2
seconds); pass `--quick` to check primes up to `50,000` (under 0.5
seconds).

## Current standing

Proved conditionally, tier 0. This card has **provisional conditional
standing**: Clauses (a)–(b) depend on the unreleased statements-only
imports `L13655`, `L13639`, and `L13645` (from `statements_only.tar.gz`,
treated as proved for now pending release of their proofs), while
Clause (c)'s four sharp boundaries hold unconditionally. The entire
deduction survived independent fresh-context hostile verification,
including exact verification of the $|C| = 1$ inclusion-exclusion
sub-extension $M'_{\ell, e}$, the exact Hasse $k = 1$ density $7/24$
and $O_k(x^{1/2}(\log x)^2)$ summed ERH error, and the universal
$U(y) \ge 1$ Parseval identity.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13655`,
      `L13639`, and `L13645` are publicly released and audited.
- [ ] Investigate non-uniform / bilinear character-sum approaches that
      avoid the per-character triangle inequality blocked by Clause (c3).
