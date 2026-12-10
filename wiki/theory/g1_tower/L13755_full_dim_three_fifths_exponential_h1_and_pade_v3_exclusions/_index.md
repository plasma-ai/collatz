---
name: theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions
desc: |
  Full Hausdorff dimension 3/5 exponential-growth irregular H1 exclusion
  (d_(i+1)/d_i >= r > 1, Subspace Theorem, attained-maxima fence, forced-0
  guard for all-pd-run-starts corollary) and whole-box H1 iff/dimension;
  zero-import raw-row threshold core, Pade forced v_3(X/G) = J and real
  diagonal-dominance bound (t_R = 1 or t_(R+1) = 1), multi-row K_l(w+1) = o(i)
  obstruction + 18-bit gain, Gauss 2-cut witnesses, slow-growth H1, and
  exact TM valuations.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), no. 3, 737-748, Subspace Theorem, p. 741 (library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem)."
id: L13755
statement: |
  Use the shifted shortcut map U = x + 1 -> 3U/2 (odd), (U + 1)/2 (even) on
  odd-denominator rationals P/q (q > 0 odd, signed P), with alpha := log_2 3
  = 1.5849625007... and u := log_2(3/2) = alpha - 1 = 0.5849625007... . For a
  block tape 1^(d_0) g_0 1^(d_1) g_1 ... (main run start c_i, exit e_i = c_i + d_i,
  gap g_i of length G_i >= 1 starting and ending with 0, odd count o_i, carry
  B_i = B(g_i) = sum_(z : g_(i, z) = 0) 2^z 3^(#{h > z : g_(i, h) = 1}),
  s_i = d_i + o_i, delta_i = G_i + d_(i+1)), integer rows F_i(U) = a_i U + C_i
  (a_i = 3^(D_i), H_i = max(a_i, C_i)) and odd banks M_i = (a_i P + C_i q)/2^(e_i)
  satisfy 2^(delta_i) M_(i+1) = 3^(s_i) M_i + B_i q and
  B(g) <= 3^o (2^(G - o - 1) - 1) + 2^(G - 1) < 2^G (3/2)^o.
  (a) EXPONENTIAL-GROWTH IRREGULAR H1 EXCLUSIONS AND FULL HAUSDORFF DIMENSION 3/5:
  (a1) Multi-hop {2, 3, infinity} Subspace Theorem exclusion (conditional on the
  finite-place rational Subspace Theorem,
  library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem):
  Every block tape obeying eventually d_(i+1) >= r d_i (r > 1), G_i <= A d_(i+1)
  (finite A), and u o_i <= (1 - eta) d_(i+1) (eta > 0) has irrational shifted
  entrance (no fixed odd-denominator rational P/q of either sign follows the tape).
  In particular G_i <= (3/2) d_(i+1) with arbitrary gap interiors suffices (since
  3u/2 = 0.87744375... < 1), and G_i <= gamma d_i, o_i <= rho G_i suffices whenever
  u rho gamma < r. Explicit parameters for (r, A, rho) = (21/20, 3/2, 1):
  C_0 = 103/2, eta = 1/10, k = 176.
  (a2) Formal H1 corollary (L577 + Subspace Theorem): Every formal H1 parity word
  with attained future discounted maxima (hence infinitely many present-dominated
  run starts and Q_i -> infinity along pd anchors by L577) whose consecutive pd
  run starts satisfy eventually d_(i+1) >= r d_i (r > 1, arbitrary upper ratio
  including infinity, arbitrary mixed gaps) satisfies 3 d_(i+1) - 2 G_i > 0
  eventually and has irrational entrance.
  (a3) Whole-box H1 iff, exact Hausdorff dimension, and full dimension 3/5 families:
  On a nondegenerate box (1 < r < R <= infinity, r d_i <= d_(i+1) <= R d_i,
  G_i <= gamma d_i, o_i <= rho G_i, large d_0), every tape has attained future
  discounted maxima and tending pd depths (H1) iff
      R <= 5/3,   2 gamma < 3 r,   3 rho gamma <= 2 R / (R - 1)
  (zero-import, sharp on all three failing sides and holding at boundary equalities).
  In the prefix metric on {0, 1}^N, both the ceiling-growth slice
  (d_(i+1) = ceil(r d_i), G_i = floor(gamma d_i)) and the full variable-length box
  have exact Hausdorff dimension h_2(min(rho, 1/2)) gamma / (r + gamma) (zero-import).
  Taking d_0 >= 64, d_(i+1) = ceil(21 d_i / 20), m_i = ceil(sqrt(d_i)), and
  G_i = floor(3 d_(i+1)/2) - 2 m_i with a zero-dimension-cost forced 0 at every
  multiple of m_i inside each gap g_i (and at gap endpoints, all other gap letters
  free in {0, 1}) yields a formal H1 family with attained future maxima whose
  exact set of pd run starts is {c_0, c_1, ...} (zero internal pd run starts),
  exact Hausdorff dimension 3/5, and irrational entrance on every tape via (a2)
  verbatim. Without the guard, G_i = floor(3 d_(i+1)/2) - m_i with unrestricted
  interiors also has exact Hausdorff dimension 3/5, is formal H1, and is excluded
  directly by the block theorem (a1) (though all-ones gap interiors create internal
  pd run starts with B(e_i + 1) - B(c_(i+1)) = 5 G_i - 3 d_(i+1) - 8 > 0).
  (b) ZERO-IMPORT RAW-ROW CORE, PADE FORCED v_3(X/G) = J AND REAL DOMINANCE,
  TWO-SIDED TM VALUATIONS, MULTI-ROW OBSTRUCTION, GAUSS 2-CUT WITNESSES, AND
  SLOW-GROWTH H1:
  (b1) Zero-import raw-row threshold core: On a box with K := u + gamma(alpha rho - 1)_+
  and L := u rho gamma, if (r - 1 > K and r > L) or (r - 1 = K, r > L, and
  alpha rho < 1), then every tape has e_i - log_2 H_i -> +infinity (excluding every
  fixed odd-denominator rational entrance); conversely, whenever r - 1 < K or
  r <= L (including r = L and rho = 1), some tape in the box has bounded-above
  raw surplus at every late cut.
  (b2) Adapted Pade forced v_3(X/G) = J and diagonal-dominance real bound (zero-import):
  On the paired Thue-Morse series S(Y) = sum_(j >= 0) c_j Y^j (z = 2/3, y = 8 z^131,
  t_j = popcount(j) mod 2, h_t = 1 + 2 z t, H_j = h_(t_j) + 2 z^(64+2j) (2z^2)^(t_j) h_(1-t_j),
  c_j = z^(2j(j-1)) H_j, 2U = 1 - S(y)), for all R >= m >= 1 the cleared Pade
  cofactors (X, Y) = 3^(E_3) 2^(-E_2)(2 A_*, A_* - B_*) (G = gcd(X, Y) coprime to 6,
  order V = 4Rm + 2R(R+1) + 134(R+m+1) - 1) obey unconditionally
      v_3(X/G) = 131(R - m) + 2(R - m)^2 + 65 + t_(R - m) =: J.
  Hence V - log_2 H_prim <= V - alpha J -> -infinity quadratically for every fixed m
  and whenever limsup m/R < (alpha + 1 - sqrt(3 alpha + 1))/alpha = 0.11737049... (> 1/10);
  for all 1 <= m <= 4 and all R >= m, the primitive margin is strictly negative
  (analytic for R >= 32; exhaustive max floor <= -21 for m <= R <= 31). Moreover,
  whenever m > R/10 and either t_R = 1 or t_(R+1) = 1,
      log_2 max(|X|, |Y|) >= (2/3) alpha m^3 - O(R^2).
  (b3) Two-sided Thue-Morse determinant valuations (zero-import core, aligned to end+1):
  With one prepended dummy zero (Y_0 = 2P - q) and pre-run-stretch indexing
  Y_j = 8 z^(131+4j) Y_(j+1) - H_j q, (T_j, A_j) = (2j^2 + 132j, 2j^2 + 129j),
  every odd-denominator follower obeys Y_j == -h_(t_j) q (mod 8) and
  Y_j / 3^(63+2j) == t_(j-1) q (mod 3). For D_mat = det[Y_(D + p i + j)]_(0 <= i,j < n)
  (D, p >= 1): v_3(D_mat) >= n(63 + 2D) + (p + 1) n(n - 1) (exact if
  3 nmid q det[t_(D + p i + j - 1)]); at p = 1 and 2^h | D with 2^h >= 2n - 1,
  v_2(D_mat) >= 2(n - 1), with equality v_2(D_mat) = 2(n - 1) for every
  odd-denominator follower iff det[(-1)^(t_(i+j))]_(0 <= i,j < n) / 2^(n-1) is odd
  (verified for (D, p, n) in {(4,1,2), (8,1,3), (8,1,4), (16,1,6), (16,1,8)} with
  v_2 = 2, 4, 6, 10, 14, and at dyadic shift (8, 8, 2) with (v_2, v_3) = (83, 176),
  all aligned to original bit lengths 1021, 2053, 2429, 3023 at end + 1).
  (b4) Multi-row growing-cardinality obstruction and i = 4 18-bit gain (zero-import):
  On the single-run Thue-Morse tape (s_j = 64 + j + t_j + t_(j+1),
  delta_j = 66 + j + 3 t_(j+1), B_j = 1 + 6 t_(j+1)), for any l >= 2 distinct
  offsets 0 = h_1 < ... < h_l = w and nonzero integers c_h with max |c_h| <= 2^(i/2),
  writing K_l := l * 135^(l-1), whenever K_l(w + 1) = o(i), the aligned combination
  L_i = sum_h c_h 2^(e_(i+w) - e_(i+h)) F_(i+h) has primitive surplus at most
  -(alpha - 1) i^2 / 2 + o(i^2) (with O_l(i) error at fixed span). At i = 4, rows
  4, 5, 6 with multipliers (-10, 31, -27) yield raw order 557, intercept v_3 = 68,
  post-3^68 height < 2^539, and net positive gain > 18 bits.
  (b5) Constructive positive 2-cut next-bit witnesses via Gauss reduction (zero-import):
  On any tape with irrational shifted entrance (in particular every tape in (a)),
  Gauss reduction of Lambda_N = {(a, c) : a r_N + c == 0 mod 2^N} (lambda_N -> infinity)
  with coset-(1, 1) rounding of (a mod 2, (a r_(N+1) + c)/2^N mod 2) produces
  computable positive forms a U + c (a, c > 0) with exact order v_2(a U + c) = N,
  height O(2^N / lambda_N), diverging gain, and exact representation (after scaling
  by I = 2^(d_0) B_0) in Z F_0 + Z F_1; conversely, a rational entrance precludes
  diverging gain on nonroots.
  (b6) Slow-growth linear/polynomial long-gap H1 exclusion (zero-import): For
  d_i = 64 + i or d_i = (8 + i)^2 with G_i = d_i and arbitrary gap interiors having
  o_i <= d_i / 4, the tape is formal H1 (attained maxima, c_i/d_i -> infinity,
  3 d_(i+1) - 2 G_i >= d_i -> infinity) and raw recursion gives f_i <= (3^(5/4)/4)^(d_i)
  and h_i <= ((3/2)^(1/4)/2)^(d_i), forcing e_i - log_2 H_i -> +infinity and
  excluding every fixed odd-denominator rational entrance (first-hop all-even gains
  65 and 81; unit gaps fail with e_i - log_2 a_i -> -infinity).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L577
created: 2026-12-10T01:21:08Z
updated: 2026-12-10T01:21:08Z
---

# theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_proof|_proof]]: Complete proof of L13755: multi-hop {2, 3, inf} Subspace Theorem exclusion
for d_(i+1)/d_i >= r > 1, attained-maxima H1 corollary, whole-box H1 iff
and dimension formula, guarded and unguarded dim-3/5 families; zero-import
raw-row core, Pade forced v_3(X/G) = J and diagonal dominance, two-sided
TM valuations at end+1, multi-row K_l(w+1) = o(i) obstruction + i = 4
18-bit witness, Gauss 2-cut witnesses, and slow-growth long-gap H1.

[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
L13755: 1,024 exhaustive gaps, multi-hop S-absolute products, guarded and
unguarded dim-3/5 internal-pd checks, 26-row Pade table and exhaustive
m <= 4, R <= 31 sweep, diagonal-dominance bounds, end+1 TM determinants
(1021..3023 bits), multi-row windows + 18-bit witness, Gauss 2-cut
witnesses, slow-growth H1, and six hostile controls.

***

**Proves that every formal `H1` tape with attained future discounted maxima
and eventual lower exponential depth ratio $d_{i+1}/d_i \ge r > 1$ (arbitrary
upper ratio, arbitrary mixed gaps) excludes every fixed odd-denominator
rational entrance via the finite-place rational Subspace Theorem — realizing
explicit excluded formal `H1` families of exact Hausdorff dimension $3/5$
(including a forced-`0`-guarded family whose exact pd run starts are the main
block starts) — alongside zero-import raw-row threshold, Padé forced
$v_3(X/G) = J$ and diagonal-dominance real bounds, aligned two-sided
Thue–Morse determinant valuations, multi-row growing-cardinality obstructions
($K_l(w + 1) = o(i)$) with an $i = 4$ $18$-bit witness, Gauss $2$-cut next-bit
witnesses, and slow-growth long-gap `H1` exclusions.**

## Statement

Use the shifted shortcut map $U = x + 1 \mapsto 3U/2$ ($x$ odd), $(U + 1)/2$
($x$ even) on odd-denominator rationals $P/q$ ($q > 0$ odd, signed $P$), with
$\alpha := \log_2 3 = 1.5849625007...$ and
$u := \log_2(3/2) = \alpha - 1 = 0.5849625007...$. Along a block tape
$1^{d_0} g_0 1^{d_1} g_1 \dots$ (main run starts $c_i$, exits $e_i = c_i + d_i$,
gaps $g_i$ of length $G_i \ge 1$ starting and ending with $0$, odd counts
$o_i$, carries $B_i = B(g_i) = \sum_{z : g_{i, z} = 0} 2^z 3^{\#\{h > z : g_{i, h} = 1\}}$),
the integer rows $F_i(U) = a_i U + C_i$ ($H_i = \max(a_i, C_i)$) and odd banks
$M_i = (a_i P + C_i q)/2^{e_i}$ obey
$2^{G_i + d_{i+1}} M_{i+1} = 3^{d_i + o_i} M_i + B_i q$ and
$B(g) \le 3^o(2^{G - o - 1} - 1) + 2^{G - 1} < 2^G (3/2)^o$.

- **(a) Exponential-growth irregular `H1` exclusions and exact Hausdorff
  dimension $3/5$.**
  1. *Multi-hop $\{2, 3, \infty\}$ Subspace Theorem exclusion (conditional on
     [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja–Zannier (2005) Subspace Theorem]]).*
     Every block tape obeying eventually $d_{i+1} \ge r d_i$ ($r > 1$),
     $G_i \le A d_{i+1}$ (finite $A$), and $u o_i \le (1 - \eta) d_{i+1}$
     ($\eta > 0$) has irrational shifted entrance (no fixed odd-denominator
     rational $P/q$ of either sign follows the tape). In particular
     $G_i \le \frac{3}{2} d_{i+1}$ with arbitrary gap interiors suffices
     ($\frac{3}{2} u = 0.87744375... < 1$), and $G_i \le \gamma d_i, o_i \le \rho G_i$
     suffices whenever $u \rho \gamma < r$. For $(r, A, \rho) = (21/20, 3/2, 1)$,
     explicit valid parameters are $C_0 = 103/2, \eta = 1/10, k = 176$.
  2. *Formal `H1` corollary ([[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
     + Subspace Theorem).* Every formal `H1` parity word **with attained future
     discounted maxima** (hence infinitely many pd run starts and
     $Q_i \to \infty$ along pd anchors by `L577`, fenced off from `L601`'s
     pd-free vacuity stratum) whose consecutive pd run starts satisfy
     eventually $d_{i+1} \ge r d_i$ ($r > 1$, arbitrary upper ratio including
     $\infty$, arbitrary mixed gaps) satisfies $3 d_{i+1} - 2 G_i > 0$
     eventually and has irrational entrance.
  3. *Whole-box `H1` iff, exact Hausdorff dimension, and full dimension $3/5$
     families.* On a nondegenerate box ($1 < r < R \le \infty$,
     $r d_i \le d_{i+1} \le R d_i$, $G_i \le \gamma d_i$, $o_i \le \rho G_i$,
     large $d_0$), every tape has attained future discounted maxima and tending
     pd depths (`H1`) iff $R \le 5/3$, $2\gamma < 3 r$, and
     $3 \rho \gamma \le 2 R / (R - 1)$ (zero-import; sharp on all three failing
     sides and valid at boundary equalities). Both the ceiling-growth slice and
     the full variable-length box have exact prefix-metric Hausdorff dimension
     $h_2(\min(\rho, 1/2)) \frac{\gamma}{r + \gamma}$ (zero-import). Putting
     $d_0 \ge 64$, $d_{i+1} = \lceil 21 d_i / 20 \rceil$,
     $m_i = \lceil \sqrt{d_i} \rceil$, and
     $G_i = \lfloor 3 d_{i+1}/2 \rfloor - 2 m_i$ with a forced `0` guard at
     every multiple of $m_i$ inside each gap $g_i$ (and at gap endpoints, all
     other gap letters free in $\{0, 1\}$) yields a formal `H1` family with
     attained future maxima whose exact set of pd run starts is
     $\{c_0, c_1, \dots\}$ (zero internal pd run starts), exact Hausdorff
     dimension $3/5$, and irrational entrance on every tape by (a2) verbatim.
     Without the guard, $G_i = \lfloor 3 d_{i+1}/2 \rfloor - m_i$ with
     unrestricted interiors also has exact Hausdorff dimension $3/5$, is formal
     `H1`, and is excluded directly by the block theorem (a1) (all-ones gap
     interiors create internal pd run starts with
     $B(e_i + 1) - B(c_{i+1}) = 5 G_i - 3 d_{i+1} - 8 > 0$).

- **(b) Zero-import raw-row core, Padé forced $v_3(X/G) = J$ and real
  dominance, two-sided Thue–Morse valuations, multi-row obstruction, Gauss
  $2$-cut witnesses, and slow-growth `H1`.**
  1. *Zero-import raw-row threshold core.* With $K := u + \gamma(\alpha \rho - 1)_+$
     and $L := u \rho \gamma$, if ($r - 1 > K$ and $r > L$) or
     ($r - 1 = K$, $r > L$, and $\alpha \rho < 1$), then every tape in the box
     has $e_i - \log_2 H_i \to +\infty$ (excluding every fixed odd-denominator
     rational entrance); conversely, whenever $r - 1 < K$ or $r \le L$, some
     tape in the box has bounded-above raw surplus at every late cut.
  2. *Adapted Padé forced $v_3(X/G) = J$ and diagonal-dominance real bound
     (zero-import).* On the paired Thue–Morse series $S(Y) = \sum c_j Y^j$
     ($2U = 1 - S(y)$), for every $R \ge m \ge 1$ the cleared Padé cofactors
     $(X, Y) = 3^{E_3} 2^{-E_2}(2 A_*, A_* - B_*)$ ($G = \gcd(X, Y)$ coprime to
     $6$, order $V = 4Rm + 2R(R + 1) + 134(R + m + 1) - 1$) satisfy
     unconditionally $v_3(X/G) = 131(R - m) + 2(R - m)^2 + 65 + t_{R - m} =: J$.
     Hence $V - \log_2 H_{\mathrm{prim}} \le V - \alpha J \to -\infty$
     quadratically for every fixed $m$ and whenever
     $\limsup m/R < (\alpha + 1 - \sqrt{3\alpha + 1})/\alpha = 0.11737049... > 1/10$;
     for all $1 \le m \le 4$ and all $R \ge m$, the primitive margin is
     strictly negative ($R \ge 32$ analytic; $m \le R \le 31$ exhaustive, max
     floor $\le -21$). Whenever $m > R/10$ and either $t_R = 1$ or
     $t_{R + 1} = 1$, $\log_2 \max(|X|, |Y|) \ge \frac{2}{3}\alpha m^3 - O(R^2)$.
  3. *Two-sided Thue–Morse determinant valuations (zero-import core, aligned to
     `end+1`).* With one prepended dummy zero ($Y_0 = 2P - q$) and
     pre-run-stretch indexing $Y_j = 8 z^{131+4j} Y_{j+1} - H_j q$,
     $(T_j, A_j) = (2j^2 + 132j, 2j^2 + 129j)$, every odd-denominator follower
     obeys $Y_j \equiv -h_{t_j} q \pmod 8$ and
     $Y_j / 3^{63+2j} \equiv t_{j-1} q \pmod 3$. For
     $\mathcal{D} = \det[Y_{D+pi+j}]_{0 \le i,j < n}$ ($D, p \ge 1$),
     $v_3(\mathcal{D}) \ge n(63 + 2D) + (p + 1) n(n - 1)$ (exact when
     $3 \nmid q \det[t_{D+pi+j-1}]$); for $p = 1$ and $2^h \mid D$ with
     $2^h \ge 2n - 1$, $v_2(\mathcal{D}) \ge 2(n - 1)$, with exact equality
     $v_2(\mathcal{D}) = 2(n - 1)$ for every odd-denominator follower iff
     $\det[(-1)^{t_{i+j}}]_{0 \le i,j < n} / 2^{n-1}$ is odd (verified for
     $(D, p, n) \in \{(4,1,2), (8,1,3), (8,1,4), (16,1,6), (16,1,8)\}$ with
     $v_2 = 2, 4, 6, 10, 14$, plus $(8, 8, 2)$ with $(v_2, v_3) = (83, 176)$ at
     exact `end+1` bit lengths $1021, 2053, 2429, 3023$).
  4. *Multi-row growing-cardinality obstruction and $i = 4$ $18$-bit gain
     (zero-import).* On the single-run Thue–Morse tape, for $l \ge 2$ distinct
     offsets $0 = h_1 < \dots < h_l = w$ and nonzero integers $|c_h| \le 2^{i/2}$
     with $K_l := l \cdot 135^{l-1}$ satisfying $K_l(w + 1) = o(i)$,
     $L_i = \sum_h c_h 2^{e_{i+w} - e_{i+h}} F_{i+h}$ has primitive surplus
     $\le -(\alpha - 1) i^2/2 + o(i^2)$. At $i = 4$, rows $4, 5, 6$ with
     multipliers $(-10, 31, -27)$ achieve raw order $557$, intercept $v_3 = 68$,
     post-$3^{68}$ height $< 2^{539}$, and net gain $> 18$ bits.
  5. *Constructive positive $2$-cut next-bit witnesses via Gauss reduction
     (zero-import).* On any tape with irrational shifted entrance, Gauss
     reduction of $\Lambda_N = \{(a, c) : a r_N + c \equiv 0 \pmod{2^N}\}$
     with coset-$(1, 1)$ rounding of $(a \bmod 2, (a r_{N+1} + c)/2^N \bmod 2)$
     produces computable positive forms $a U + c$ ($a, c > 0$) of exact order
     $N$, height $O(2^N / \lambda_N)$, diverging gain, and exact representation
     (after scaling by $I = 2^{d_0} B_0$) in $\mathbb{Z} F_0 + \mathbb{Z} F_1$;
     conversely, a rational entrance precludes diverging gain on nonroots.
  6. *Slow-growth linear/polynomial long-gap `H1` exclusion (zero-import).*
     For $d_i = 64 + i$ or $d_i = (8 + i)^2$ with $G_i = d_i$ and
     $o_i \le d_i / 4$, the tape is formal `H1` and raw recursion gives
     $f_i \le (3^{5/4}/4)^{d_i}, h_i \le ((3/2)^{1/4}/2)^{d_i}$, forcing
     $e_i - \log_2 H_i \to +\infty$ and excluding every fixed odd-denominator
     rational entrance (all-even first-hop gains $65$ and $81$; unit gaps fail
     with $e_i - \log_2 a_i \to -\infty$).

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) establishes a complete Diophantine exclusion across the entire
exponential-growth irregular `H1` regime ($d_{i+1}/d_i \ge r > 1$, arbitrary
upper ratio including $\infty$, arbitrary mixed gaps) via a single
fixed-dimensional application of the $\{2, 3, \infty\}$ Subspace Theorem where
growing valuation spacings eliminate every exceptional hyperplane. Combined
with the exact whole-box `H1` criterion and prefix-metric Hausdorff dimension
formula, this reaches the sharp full dimension $3/5$ — and a zero-dimension-cost
forced-`0` guard every $\lceil \sqrt{d_i} \rceil$ gap letters eliminates all
internal pd runs so the family sits inside the all-pd-run-starts `H1` corollary
verbatim.

Clause (b) maps the surrounding zero-import landscape: the elementary raw-row
threshold core (strict interior and $\alpha \rho < 1$ boundary, sharp on both
failing sides), an unconditional Padé obstruction for all fixed $m$ and all
$m/R < 0.11737049...$ (plus cubic real lower bounds for $t_R = 1$ or
$t_{R+1} = 1$), exact two-sided valuations of aligned Thue–Morse determinants,
an obstruction to bounded-coefficient multi-row combinations up to
$K_l(w + 1) = o(i)$ contrasted with an $18$-bit finite $i = 4$ gain, a
constructive Gauss conversion from qualitative irrationality to positive
$2$-cut next-bit witnesses, and an elementary exclusion for linear/polynomial
depths when long gaps ($G_i = d_i, o_i \le d_i/4$) are guaranteed.

## What it does not give

- **No effective height threshold in Clause (a).** The finite-place rational
  Subspace Theorem is ineffective, so Clause (a1)–(a2) yields qualitative
  irrationality (and constructive diverging-gain finite witnesses via (b5))
  without an explicit height bound in terms of prefix length.
- **No exclusion of sub-exponential `H1` tapes with short gaps, or of the
  single Thue–Morse tape.** Slow-growth exclusion (b6) requires long gaps
  ($G_i = d_i, o_i \le d_i/4$) and fails for unit gaps; on the single
  Thue–Morse tape, the Padé phase $t_R = t_{R+1} = 0$ and unrestricted
  combinations outside $K_l(w + 1) = o(i)$ remain open.
- **Omitted uncarded external-theorem extensions.** Two classical extensions
  are intentionally omitted pending dedicated library cards: (i) the critical
  raw-row boundary subcase $r - 1 = K, r > L, \alpha \rho \ge 1$ in (b1)
  (whose known argument imports Pisot's $\ell^2$-distance theorem and
  Gelfond–Schneider), and (ii) the extension of the mod-$2$ oddness of
  $\det[(-1)^{t_{i+j}}]/2^{n-1}$ in (b3) from verified finite orders to all
  $n \ge 1$ (Allouche–Peyrière–Wen–Wen 1998).
- **Literature standing on Clause (a).** Clauses (a1)–(a2) and the irrationality
  conclusions in (a3) consume the published finite-place rational Subspace
  Theorem of
  [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja–Zannier (2005)]]
  (read status: **claims checked**; classical theorem imported). All of
  Clause (b), the whole-box `H1` iff, and the Hausdorff dimension proofs in
  (a3) are 100% zero-import.

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Clause (b), the whole-box `H1`
characterization, and the exact Hausdorff dimension computations in Clause (a3)
are completely zero-import. Clauses (a1)–(a2) and the irrationality conclusions
in (a3) consume the finite-place rational Subspace Theorem of Corvaja–Zannier
(2005) at its claims-checked library standing.

**Dependency roles.**

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]: supplies
  the anchor-clearance equivalence for formal `H1` tapes with attained future
  discounted maxima (infinitely many pd run starts and $Q_i \to \infty$ along
  pd anchors) consumed in Clauses (a2), (a3), and (b6).
- [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja–Zannier (2005) Subspace Theorem]]:
  supplies the fixed-dimensional finite-place rational Subspace Theorem on
  $S = \{\infty, 2, 3\}$ (claims checked; classical theorem imported) consumed
  in Clauses (a1)–(a3).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/evidence/main.py
```

Default (full) mode runs all exact integer, `Fraction`, `flint.fmpz_mat`, and
256-bit `flint.arb` checks across Clauses (a) and (b) — including all $1{,}024$
gaps of length $1 \le G \le 11$, multi-hop $S$-absolute products, guarded vs
unguarded dimension-$3/5$ internal-pd verification, the $26$-row Padé table,
the exhaustive $1 \le m \le 4, m \le R \le 31$ Padé sweep, diagonal-dominance
real bounds ($1 \le m \le R \le 9$), aligned `end+1` two-sided Thue–Morse
determinants through $n = 8$, multi-row windows including the $i = 4$ $18$-bit
witness, constructive Gauss $2$-cut next-bit witnesses, slow-growth `H1`
witnesses, and all six hostile cycle controls (`-5`, `-17`, `23/5`, `187/5`,
`3811/29`, and `L13737`) — in under ten seconds. Pass `--quick` for a reduced
sweep in under two seconds.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Add library cards for Pisot's $\ell^2$-distance theorem (Salem 1964),
      Gelfond–Schneider, and Allouche–Peyrière–Wen–Wen (1998) to cover the
      remaining critical raw-row face ($\alpha \rho \ge 1$) and all-$n$
      aligned Thue–Morse determinant parity.
- [ ] Resolve the Padé phase $t_R = t_{R+1} = 0$ and extend irregular `H1`
      exclusions to sub-exponential depth growth with short gaps toward
      [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
