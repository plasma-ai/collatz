---
name: theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups
desc: |
  Conditional on provisional Alpoge statements L13668, L13669, L13637,
  L13653, L13644, L13663, L13670, L13660, and L13659, constructs globally
  minimal everywhere-semistable Collatz Frey-Hellegouarch curves W_min and
  universally non-CM 3-square Collatz elliptic curves, establishes the exact
  precision-dependent L13653 / L13637 / L13669 / L13668 dominance hierarchy
  and Dedekind base-change cancellation, proves uniform Serre surjectivity,
  CM-torsion, canonical and Faltings height, and class-group l-torsion bounds
  (beaten on Frey rank by elementary 2-descent), and proves a 4-part wild-prime
  obstruction on DEN(c, C).
tags: []
sources: []
id: L13698
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13668, L13669, L13637,
  L13653, L13644, L13663, L13670, L13660, L13659).
  (a) GLOBALLY MINIMAL SEMISTABLE COLLATZ FREY CURVES AND 3-SQUARE CURVES
  (unconditional):
  (a1) For every coprime nonzero integer triple (A_0, B_0, C_0) with
  A_0 + B_0 = C_0, A_0 == -1 (mod 4), and 16 | B_0 (covering every cycle
  conductor equation 3^k + D = 2^E with k >= 1, E >= 4 via (A_0, B_0, C_0) =
  (3^k, -2^E, -D) for odd k and (-3^k, 2^E, D) for even k, and, after dividing
  out the odd gcd and choosing the global sign so A_0 == -1 (mod 4), every
  L580 two-anchor hop 3^a m_1 +/- 2^b m_2 = C with b >= 4), the Weierstrass
  model W_min : y^2 + x y = x^3 + ((B_0 - A_0 - 1) / 4) x^2 - (A_0 B_0 / 16) x
  is Q-isomorphic to Y^2 = X (X - A_0)(X + B_0) with gcd(c_4, Delta_min) = 1,
  c_4 = (A_0^2 + B_0^2 + C_0^2) / 2 in [(3/4) M^2, M^2] (M = max(|A_0|,
  |B_0|, |C_0|)), Delta_min = (A_0 B_0 C_0)^2 / 256 >= 225, everywhere
  semistable reduction of Kodaira type I_(v_p(Delta_min)), exact conductor
  N_E = rad(Delta_min) (equal to rad(A_0 B_0 C_0) if 32 | B_0 and
  rad(A_0 B_0 C_0) / 2 if 16 || B_0), exact split/non-split Tamagawa law
  (on Family F1, 3^k + D = 2^E with k >= 1, E >= 5: split at p = 2 iff k is
  even; split at p = 3 iff E == k (mod 2); even-index floor 4 * 2^(omega(D))
  <= prod c_p <= prod v_p(Delta_min)), and unconditional non-CM for every
  admissible triple (since |Delta_min| >= 225 and gcd(c_4, Delta_min) = 1
  force j = c_4^3 / Delta_min not in Z; in particular v_3(j) = -2 k <= -2 on
  Family F1 with k >= 1).
  (a2) For any shift d in Q^x, any parity word w in {0, 1}^n, and any
  0 <= t_0 < t_1 < t_2 <= n with odd counts o_(t_0) < o_(t_1) < o_(t_2),
  the 3-square Collatz elliptic curve E^prod_(w; t_0, t_1, t_2) :
  y^2 = L_(t_0)(x) L_(t_1)(x) L_(t_2)(x) has d-independent j-invariant
  256 (U^2 + U V + V^2)^3 / (U^2 V^2 (U + V)^2) where
  U = 3^(o_(t_2) - o_(t_1)) rho(w[t_0 : t_1)) and
  V = 2^(t_1 - t_0) rho(w[t_1 : t_2)), satisfying
  v_3(j) = -2 (o_(t_2) - o_(t_1)) <= -2 < 0, hence is universally non-CM.
  (b) SZPIRO GEOMETRIC BOUNDS, DOMINANCE HIERARCHY, AND DEDEKIND BASE-CHANGE
  CANCELLATION (from L13669, L13668, L13637, L13653):
  (b1) On W_min, L13669.OverRationals with K_Szp(n) = tower(3, 12 n + 150)
  and B = 6 (K_Szp(n) (36 N_E)^(1 + 1/(n + 6)))^((n + 6) / (2 (n + 1)))
  gives h_F(W_min) <= log B,
  M <= (72 / sqrt(3)) K_Szp(n)^(1 + 5/(n + 1)) (36 N_E)^(1 + 6/(n + 1))
  (using c_4^3 >= (27/64) M^6 and (64/27)^(1/6) = 2 / sqrt(3)), and for every
  integer j >= 1, prod c_p(W_min) <= (2 j)^(2^j) B^(12/j).
  (b2) Exact dominance on the same observable: on every Family F1 equation
  3^k + D = 2^E (k >= 1, E >= 4, M = max(3^k, 2^E, |D|)) and every target
  exponent 1 + 1/(m + 1) (m >= 0), all three theorems L13637,
  L13669.OverRationals (at n = 6 m + 5), and L13653 (at r = 2, R = 3, d = 1,
  T = {2, 3}, precision index m_sub = m + 1) yield multiplicative bounds
  M <= C_method(m) |D|^(1 + 1/(m + 1)) on the same height M. Comparing the
  iterated logarithms of the comparison constants C_method(m):
  L13637 > L13669.OverRationals (= L13668.OverRationals on Q) >
  L13669.OverField > L13668.OverField, with
  log_2 log_2 log_2 C_abc(m) = 12 m + 90 + O(2^(-90)),
  log_2 log_2 log_2 C_Szp(m) = 72 m + 210 + O(2^(-210)), and
  log_2 log_2 C^*(1, 0) = 10^(224.08...) for L13669.OverField at d = 1, m = 0,
  while L13653 gives C_Sub(m) = 2 exp((1 + ln 6) B(2, 3, 1, m + 1)) with
  log_2 log_2 log_2 C_Sub(m) = 514.457... + 6 log_2(m + 2) +
  7 log_2((floor(log_2(2 (m + 2))) + 1) / 2) + O(2^(-500)). Thus C_abc(m) <
  C_Sub(m) for 0 <= m <= 39 (90 vs 524.552... at m = 0; 558 vs 559.254... at
  m = 39) and C_Szp(m) < C_Sub(m) for 0 <= m <= 4 (210 vs 524.552... at
  m = 0; 498 vs 536.967... at m = 4), whereas C_Sub(m) < C_Szp(m) for all
  m >= 5 (538.301... vs 570) and C_Sub(m) < C_abc(m) for all m >= 40
  (559.462... vs 570), winning asymptotically by an exponential level in m
  (and L13653 also handles 4-term L580 hops directly at r = 3, R = 4). The
  Tamagawa product bound is strictly weaker than the unconditional divisor
  bound prod c_p <= prod v_p(Delta_min) <= j^(2^j) |Delta_min|^(1/j) <
  (2 j)^(2^j) B^(12/j) for every integer j >= 1. For every number field
  F / Q of degree d >= 2, Dedekind's different theorem forces
  logTameCond((W_min)_F) + (log |D_F|) / d >= log N_E (equality iff F / Q is
  tamely ramified solely inside N_E) while C^*(d, m) > C^*(1, m), so base
  change never improves the Q-bound.
  (c) SERRE UNIFORMITY, CM-TORSION, CANONICAL AND FALTINGS HEIGHTS (from
  L13663, L13670, L13660, L13659):
  (c1) By L13663, every W_min and E^prod_(w; t_0, t_1, t_2) has surjective
  mod-p Galois image over Q for all p > 2^(2^161) and image containing
  SL_2(F_p) over every degree-D number field F for all p > 2^(2^(2^20)) D^4.
  Combined with Wiles modularity and Ribet level-lowering, 2^n - 3^K = +/- z^p
  has no integer solutions for n >= 5, K >= 1, and prime p > 2^(2^161) (already
  unconditional for every prime p >= 5 over Q via Mazur 1978 and Kenku
  1979/1982 on X_0(20)(Q), X_0(28)(Q)).
  (c2) By L13670, every g-dimensional Collatz Jacobian A / F obeys
  |A(F * Q^CM)_tors| <= (ack(6, g + 9) D)^(ack(6, g + 9)).
  (c3) By L13660 (since Generates {P} holds at n = 1 for every non-torsion
  P in E(F)), h_hat_c(P) >= (2 D)^(-ack(32, 1)) max(1, sum_(v in S_bad)
  log N(v), h_Faltings(E/F), h_Neron(E)) with explicit HeightGap count.
  (c4) By L13659, for any finite set S of places of F containing all bad
  places of A and any integer m >= 0, h_stab(A) <= (g / 2 + 1 / (m + 1)) *
  (sum_(v in S) log N(v) + log |discr(F)|) / D + ack(28, g + m + D + 5).
  (d) CLASS-GROUP l-TORSION, 2-DESCENT DOMINANCE, AND 4-PART DEN(c, C)
  OBSTRUCTION (from L13644 and all elliptic imports):
  (d1) By L13644, for every prime l >= 2, integer g >= 0, and
  D = |2^E - 3^k| > 0 with K_D^(+/-) = Q(sqrt(+/- D)),
  |Cl(O_(K_D^(+/-)))[l]| <= C_5(3 l, g) (4 D)^(1 / (g + 1)) (including
  square-collapse d_sf = 1 where K_D^+ = Q has trivial class group), and for
  every integer d >= 2 and g >= 0 the number of degree-d fields unramified
  outside 2 A_0 B_0 C_0 is at most C_5(d, g) rad(2 A_0 B_0 C_0)^(1 / (g + 1)).
  On Frey rank, unconditional elementary 2-descent rk E(Q) <= 2 omega(2 A_0 B_0 C_0) <=
  2.7682 log(2 N_E) / log log(2 N_E) strictly beats L13644 l-descent
  Theta_(l, g)(log N_E) for every fixed odd prime l >= 3 and g >= 0.
  (d2) Four obstructions block any new wild-prime constraint on DEN(c, C)
  or L526: quadratic-twist collapse (X = x_0 X', Y = x_0^2 Y') making
  E^cyc_w the x_0-quadratic twist of the word-blind base curve E^Frey_(n, K)
  (making j(E^cyc_w) and the projective Galois representation word-independent,
  while conductors and Kodaira types at primes dividing the squarefree part of
  x_0 distinguish words); prime/squarefree
  conductor controls (Delta = -139, 5, 13, -7153) killing Ribet
  level-lowering; radical-invariant ceilings and naive-vs-canonical height
  gaps; and torsion/class-group decoupling from rho(w) mod Delta.
status: proved
tier: 0
depends_on: [L328, L580, L4770, L13637, L13644, L13653, L13659, L13660, L13663, L13668, L13669, L13670, L13677, L13681]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_proof|_proof]]: Proof of L13698: minimal semistable Collatz Frey curves and 3-square
curves, Szpiro dominance and Dedekind base-change cancellation, Serre
uniformity, CM-torsion, canonical and Faltings heights, class-group
l-torsion vs. elementary 2-descent, and 4-part DEN(c, C) obstruction.

[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/evidence/_index|evidence/]]: Exact integer and Fraction verification suite (12 checks) for L13698:
globally minimal semistable Collatz Frey invariants, split/non-split
Tamagawa laws (including p = 3 split iff E == k mod 2), 3-square curve
j-invariant and universal non-CM, precision-dependent L13653 / L13637 /
L13669 / L13668 dominance, Dedekind cancellation on Q(sqrt(-3)), elementary
divisor and 2-descent bounds, quadratic-twist collapse, prime-conductor
controls, and modular curve genera g_0(N).

***

**Conditional on provisional Alpöge statements `L13668`, `L13669`, `L13637`, `L13653`, `L13644`, `L13663`, `L13670`, `L13660`, and `L13659`, this card constructs globally minimal everywhere-semistable Collatz Frey–Hellegouarch curves and universally non-CM 3-square Collatz elliptic curves, proves the exact precision-dependent `L13653` / `L13637` / `L13669` / `L13668` dominance hierarchy with Dedekind base-change cancellation, discharges uniform Serre, CM-torsion, canonical/Faltings height, and class-group $\ell$-torsion bounds, and proves a 4-part wild-prime obstruction on `DEN(c, C)`.**

## Significance and scope

This card consolidates the complete elliptic-curve and class-group probe of
Collatz arithmetic. Unconditionally (Clause (a)), every coprime ternary
Collatz cycle-denominator or reduced `L580` hop equation admits a globally
minimal, everywhere-semistable Frey model $W_{\min}/\mathbb{Z}$ with
$\gcd(c_4, \Delta_{\min}) = 1$, $|\Delta_{\min}| \ge 225$, exact
split/non-split Tamagawa numbers, and non-CM $j = c_4^3/\Delta_{\min} \notin \mathbb{Z}$
(with $v_3(j) = -2k \le -2 < 0$ on Family F1, $k \ge 1$), while every
3-square Collatz elliptic curve $E^{\mathrm{prod}}_{w; t_0, t_1, t_2}$ has a
shift-independent subword-carry $j$-invariant with
$v_3(j) = -2(o_{t_2} - o_{t_1}) \le -2 < 0$ (universally non-CM).

Clauses (b)–(d) extract every genuine arithmetic-geometry output of the nine
provisional elliptic, Szpiro, and class-group imports — uniform full Galois
images over arbitrary degree-$D$ number fields (`L13663`), uniform CM-torsion
(`L13670`), Néron–Tate bad-reduction height floors (`L13660`), stable
Faltings heights (`L13659`), geometric invariants (`L13669`/`L13668`), and
class-group $\ell$-torsion on $\mathbb{Q}(\sqrt{\pm\Delta})$ (`L13644`) —
while proving sharp dominance and obstruction boundaries: `L13637` beats
`L13669`/`L13668` everywhere and beats `L13653` at modest precision
($0 \le m \le 39$), whereas `L13653` overtakes `L13669.OverRationals` at
$m \ge 5$ and `L13637` at $m \ge 40$ (and handles 4-term `L580` hops directly),
elementary $2$-descent beats `L13644` $\ell$-descent on Frey rank, Dedekind's
different theorem blocks any base-change gain, and four structural obstructions
block any new wild-prime constraint on `DEN(c, C)` or `L526`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/_index|L13668]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/_index|L13669]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]],
  and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]:
  compared head-to-head in Clause (b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/_index|L13663]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/_index|L13670]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/_index|L13660]],
  and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/_index|L13659]]:
  supply the Galois-image, CM-torsion, canonical-height, and Faltings-height
  bounds in Clause (c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/_index|L13644]]:
  supplies the class-group $\ell$-torsion and unramified-field bounds in
  Clause (d1).
- [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]],
  [[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_index|L13681]],
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]],
  and [[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770]]:
  provide the Collatz hop/cycle equations and `DEN(c, C)` baselines.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/evidence/main.py
```

Both the default run and `--quick` execute all 12 checks in under one second.

## Current standing

Proved conditionally, tier 0. Clauses (b)–(d1) carry **provisional
conditional standing** on the statements-only imports `L13668`, `L13669`,
`L13637`, `L13653`, `L13644`, `L13663`, `L13670`, `L13660`, and `L13659`,
while Clause (a), the Dedekind base-change cancellation, the elementary
$2$-descent rank bound, the Tamagawa divisor bound, and the 4-part
obstruction of Clause (d2) hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for the provisional
      imports are publicly released and audited.
- [ ] Extend the `L13670` and `L13659` applications to higher-genus Collatz
      curve Jacobians constructed in `L13699`.
