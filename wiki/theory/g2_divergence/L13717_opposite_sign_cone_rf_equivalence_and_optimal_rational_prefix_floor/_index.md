---
name: theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor
desc: |
  Unconditional positive-rational linear-floor results: zero-import
  opposite-sign-cone equivalence for (RF_c), concatenation failure
  S(UV)/(S(U)S(V)) < 6/2^m, random-entropy peak 2/alpha = 1.2618595071...;
  optimal prefix floor log_2(Pq) > (1-eps)N for fixed e >= 0 (Schlickewei
  1977, zero (V2)); golden-ratio 3rd-run floor > 1.04596725...m and sharp
  2-run cap < 0.92714362...m; growing-(m,D) tube floor (L13555(a)); S(w) >=
  2^(n/6)/24 on a 3^(D/2)-branching {110,101}^infty family.
tags: []
sources: []
id: L13717
statement: |
  Let T be the shortcut map on reduced positive rationals x_0 = a/q > 0
  (a, q >= 1, q odd, gcd(a, q) = 1) with height H(a/q) := max(a, q) and
  P := a + q. Put alpha := log_2 3 = 1.5849625007... and
  c_0 := 1 - 1 / alpha = 0.3690702464... . For any binary word w in {0, 1}^t
  with M = 2^t and starting residue r(w) in [0, M) (so a/q realizes w iff
  a == r(w) q mod M), define the opposite-sign-cone minimum and dual height
    L(w) := min{b + d : b, d in Z_(>= 0), b + d > 0, b + r(w) d == 0 mod M},
    S(w) := M / L(w).
  Then:
  (a) OPPOSITE-SIGN-CONE EQUIVALENCE FOR (RF_c), CONCATENATION FAILURE, AND
  RANDOM-ENTROPY PEAK (100% zero-import):
  (a1) For any fixed c in (0, 1), the positive-rational linear floor (RF_c)
  (there exists B >= 0 such that E_t(a/q) >= c t - B (1 + log_2 H(a/q)) for all
  reduced a/q > 0, q odd, t >= 0) holds if and only if there exists C >= 0 such
  that c t - E(w) <= C (1 + log_2 S(w)) for every finite binary word w in {0, 1}^t.
  (a2) For every integer m >= 3, P_0 := 2^m, q := 2^m - (3^m mod 2^m),
  a_0 := P_0 - q, U := 1^m, V := 0 1^(m - 1) give reduced a_0/q realizing U V
  with S(U) >= 2^(m - 1), S(V) >= 2^m / 3, and S(U V) <= H(a_0/q) < 2^m, so
  S(U V) / (S(U) S(V)) < 6 / 2^m -> 0.
  (a3) Over theta in [0, c_0], f(theta) := 2 (c_0 - theta) / (1 - H_2(theta))
  attains its unique global maximum at theta = 1/4 with exact value
  2 / alpha = 1.2618595071... (and 1 / alpha = 0.6309297535... for q = 1).
  (b) MINKOWSKI-OPTIMAL RATIONAL PREFIX FLOOR (via published Schlickewei 1977,
  Arch. Math. 29, 267-270; zero (V2)): Fix an integer e >= 0 and eps in (0, 1).
  There exists N_0(e, eps) such that every reduced positive rational a/q > 0
  (q odd, P = a + q) whose length-N prefix has at most e even steps (arbitrary
  positions) satisfies, for all N >= N_0(e, eps),
    log_2(P q) > (1 - eps) N,   log_2 H(a/q) > ((1 - eps) / 2) N - 1/2,
  and log_2(a + 1) > (1 - eps) N when q = 1. Consequently, k >= 1 odd runs of
  lengths >= m separated by gaps <= G satisfy
  log_2 H(a/q) >= ((1 - eps) / 2) k m - O_(k, G, eps)(1), and for fixed G >= 1,
  liminf_(k, m -> infinity) (log_2 H(a/q)) / m = +infinity.
  (c) GOLDEN-RATIO THIRD-RUN PROHIBITION AND SHARP 2-RUN CAP (100% zero-import):
  Let a/q > 0 (q odd, P_0 = a + q) have first three odd runs d_0, d_1, d_2 >= m >= 2
  separated by gaps g, h in [1, G], and put K := 2^G - 1. If (3/2)^m >= 2 K, then
    log_2 P_0 > (2 - alpha + 1/alpha) m + (1 - log_2 K) / alpha = 1.04596725... * m + (1 - log_2 K) / alpha.
  Moreover, for every m >= 3 on the explicit 2-run family P_0 = 2^m,
  q = 2^m - (3^m mod 2^m) (where g = 1 automatically) whose second gap also has
  length h = 1, the third odd run satisfies
    d_2 + 1 < alpha (alpha - 1) m = 0.92714362... * m
  (both m >= 3 and h = 1 are sharp).
  (d) GROWING-(m, D) LINEAR TUBE FLOOR (via L13555(a)): Let m >= 100 with
  100 | m, D >= 65536 m, and let a/q > 0 (q odd) have its first m even steps at
  p_j = j D + j - 1 + s_j with |s_j| <= m (1 <= j <= m). Then
    log_2 H(a/q) > 0.00334 m D - 1,   and for q = 1: log_2(a + 1) > 0.2 m D.
  (e) NONPERIODIC {110, 101}^infty POSITIVE-CONE CERTIFICATE (100% zero-import):
  Encoding 110 -> 0 and 101 -> 1, form stages D = 2^k (k >= 0) of three
  consecutive rows of D macro digits whose D vertical columns are arbitrary
  permutations of (1, 0, 0) (fixing the first D/2 columns at D >= 2 to (1, 0, 0),
  leaving 3^(D/2) free choices per stage and ruling out eventual periodicity).
  For every tape in this family and every prefix w of n >= 1 complete macros,
    H(a/q) >= S(w) >= 2^(n / 6) / 24.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13555
  - L13582
created: 2026-12-08T14:34:51Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_proof|_proof]]: Proof of L13717: Minkowski lattice duality for opposite-sign-cone (RF_c),
Folner-box equivalence classes + Schlickewei (1977) for the Minkowski-optimal
rational prefix floor, elementary 3-run elimination and sharp 2-run cap,
L13555(a) tube polynomial floor, and 3-row column-sum-1 positive-cone bound.

[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/evidence/_index|evidence/]]: Exact integer, Fraction, and 100-dps mpmath.iv verification suite for L13717:
opposite-sign-cone lattice checks, S(U V) concatenation refutation witness,
random-entropy peak 2/alpha and L13582(3) witness ratio, golden-ratio 3-run
constant 1.04596725... and sharpness controls at m = 2, 3, 4, L13555(a) tube
margins, and exact 3-row column-sum-1 positive-cone certificates.

***

**This card proves an exact zero-import opposite-sign-cone lattice equivalence
for the positive-rational linear floor `(RF_c)`, establishes the
Minkowski-optimal slope `(1 - eps) N` rational prefix floor for arbitrary
bounded even-step counts (zero `(V2)`), proves a zero-import golden-ratio
third-run floor `> 1.04596725... m`, extends `L13555(a)` to growing `(m, D)`
tube words, and constructs an explicit `3^(D/2)`-branching nonperiodic
`{110, 101}^infty` positive-cone certificate.**

## Statement

With $\alpha = \log_2 3 = 1.5849625007...$, $c_0 = 1 - 1/\alpha = 0.3690702464...$,
$L(w) = \min\{b + d : b, d \in \mathbb{Z}_{\ge 0}, b + d > 0, b + r(w) d \equiv 0 \pmod{2^t}\}$,
and $S(w) = 2^t / L(w)$:

- **(a) Opposite-sign-cone equivalence for `(RF_c)`, concatenation failure,
  and entropy peak (zero-import).** `(RF_c)` holds iff
  $c t - E(w) \le C(1 + \log_2 S(w))$ for all finite binary words $w$. Block
  multiplicativity fails ($S(UV)/(S(U) S(V)) < 6/2^m \to 0$ on $U = 1^m$,
  $V = 0 1^{m-1}$, $P_0 = 2^m$, $q = 2^m - (3^m \bmod 2^m)$). The defect ratio
  $2(c_0 - \theta)/(1 - H_2(\theta))$ peaks uniquely at $\theta = 1/4$ with
  value $2/\alpha = 1.2618595071...$ (vs. `L13582(3)` witness $26847/5921$ at
  $1.0290476794...$).
- **(b) Minkowski-optimal rational prefix floor (published Schlickewei 1977).**
  For fixed $e \ge 0$ and $\varepsilon \in (0, 1)$, every reduced positive
  rational $a/q > 0$ ($q$ odd, $P = a + q$) with $\le e$ even steps in its
  length-$N$ prefix satisfies $\log_2(P q) > (1 - \varepsilon) N$ and
  $\log_2 H(a/q) > \frac{1 - \varepsilon}{2} N - \frac{1}{2}$ for all
  $N \ge N_0(e, \varepsilon)$, with no `(V2)` assumption and no slope decay
  in $e$.
- **(c) Golden-ratio third-run prohibition & sharp 2-run cap (zero-import).**
  If $(3/2)^m \ge 2(2^G - 1)$ and the first three odd runs are $\ge m \ge 2$
  with gaps $g, h \in [1, G]$, then
  $\log_2 P_0 > (2 - \alpha + 1/\alpha) m + (1 - \log_2(2^G - 1))/\alpha = 1.04596725...\, m + (1 - \log_2(2^G - 1))/\alpha$.
  On Clause (a2)'s 2-run family with $m \ge 3$ and $h = 1$,
  $d_2 + 1 < \alpha(\alpha - 1) m = 0.92714362...\, m$ (sharp at $m = 2$,
  $x_0 = 1/3$, and at $m = 3, 4$ with $h = 2$, $x_0 = 3/5, 1/15$).
- **(d) Growing-$(m, D)$ tube floor (via `L13555(a)`).** For $m \ge 100$
  ($100 \mid m$), $D \ge 65536 m$, and first $m$ even steps at
  $p_j = j D + j - 1 + s_j$ ($|s_j| \le m$), $\log_2 H(a/q) > 0.00334 m D - 1$
  (and $\log_2(a + 1) > 0.2 m D$ for $q = 1$).
- **(e) Nonperiodic `{110, 101}^\infty` positive-cone certificate
  (zero-import).** The 3-row column-sum-1 stage construction ($3^{D/2}$ free
  nonperiodic choices per stage $D = 2^k$) satisfies
  $H(a/q) \ge S(w) \ge 2^{n/6}/24$ for every prefix of $n \ge 1$ complete
  macros.

The complete proof is on [the proof page](_proof.md).

## Dependency roles and literature disclosure

- [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582]]:
  supplies the `(RF_{c_0})` baseline and the `26847/5921` witness compared
  against Clause (a3)'s exact random-entropy peak $2/\alpha$.
- [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]:
  Clause (a) drives Clause (d)'s effective growing-$(m, D)$ tube floor.
- Published peer-reviewed journal-only citation (no local `library/` card yet):
  Schlickewei (1977, *Arch. Math.* 29, 267–270, *The $p$-adic
  Thue–Siegel–Roth–Schmidt theorem*, subsumed by carded
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei 2002]])
  is used in Clause (b).

## What it does not give

- **No proof of uniform `(RF_{c_0})` or `L529`.** Clause (a) reformulates
  `(RF_c)` as a lattice-cone inequality; Clause (b) fixes the even-step count
  $e$ (ineffective $N_0(e, \varepsilon)$); Clause (d) requires $D \ge 65536 m$.
- **Clause (e) does not separate fixed-source exclusion from `L9971`.** Fixing
  the first $D/2$ columns of stage $D$ to $(1, 0, 0)$ places $D/2$ consecutive
  ones at the start of row 1 (split into adjacent equal blocks of length $D/4$
  at $j = 3 D - 3$, which satisfies `L9971`'s exclusion criterion); Clause (e)
  supplies the quantitative positive-cone lower bound $S(w) \ge 2^{n/6}/24$
  directly without invoking `L9971`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero-import in Clauses (a), (c),
and (e); published Schlickewei (1977) in Clause (b); `L13555(a)` in Clause (d).
No tier-granting review record is filed under the verification contract, and
no Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import for Clauses (a), (c), (e); subject to Schlickewei 1977 in Clause (b) and `L13555(a)` in Clause (d)).
- [ ] Establish uniform `(RF_{c_0})` across unbounded even-step counts and unrestricted words toward `L529`.
