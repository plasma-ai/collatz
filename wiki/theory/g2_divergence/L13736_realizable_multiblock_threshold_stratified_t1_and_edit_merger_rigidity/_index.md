---
name: theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity
desc: |
  Whole-interval hybrid L13587 threshold pinned to interval width 706187 / 10^15
  (0.113025579 pass vs 0.113025578293813 realizable obstruction), stratified
  physical-shell T1 Parseval, cubic passage, balanced-stratum ternary suffix
  filtering, 9-level inverse Perron through M = 3^10 = 59049, exact physical
  p = 2, 3, 4 moments through L = 24, positive-density unrestricted-complement
  block merger under prefix strip flatness, zero-import k = 8186 3-block
  automaton, and off-diagonal Fourier / second-moment-via-fourth-moment saving
  on the canonical 24/25 five-cell family.
tags: []
sources: []
id: L13736
statement: |
  Write alpha = log_2(3), p_0 = 1/alpha, and for odd carry c in {1, -1, 5} write
  T_c(x) = x/2 (x even) and (3x + c)/2 (x odd), a_i(w) for the odd count in the
  prefix of length i of a parity word w, and C(w) = sum_(j=1)^a 2^(i_j) 3^(a-j)
  (0-indexed 1-positions i_1 < ... < i_a) so 2^(|w|) T_c^(|w|)(x) = 3^a x + c C(w).
  Prefix strip flatness with width w = o(B) means |alpha a_i - i| <= w for every
  prefix 0 <= i <= q.

  (a) [Corpus: L13587 for upper pass; zero-import for realizable obstruction]
  For the whole-interval hybrid L13587 localization problem at q = floor(L B),
  global prefix strip w = o(B), designated all-one runs covering d q bits, aligned
  marked all-one 64-cells covering the remaining (2/5 - d) q bits, slowly growing
  run count K <= K_*(B), and c in {1, -1, 5}, the passing threshold is pinned to
  interval width 706187 / 10^15 = 7.06187e-10:
  (1) At d = 113025579 / 10^9 (and all larger d) with L = 291105282 / 10^8, every
  length-2^B integer interval has limsup_(B -> inf) B^(-1) log_2 #{starts} <=
  499999999999 / 10^12 < 1/2, certified by an exact 17,193-box outward-squaring
  and homogeneous upper-tangent bisection (max depth 62).
  (2) At d = 113025578293813 / 10^15 (D = 10^20, rational log floors 10000, 119757,
  43160, false-positive mark loss < 54 / (64 * 2^52)), an explicit realizable
  mixed-cell family defeats every covering argument exposing raw words on a union
  of intervals with o(q) cuts and separate uniform numerator diameters per interval.

  (b) [Zero-import; threshold parameter Delta uses the L13632 rational constant]
  Set B = 2^L, s = floor(gamma L), h = 2L - s, H = 2^h, X = 2(1 - p_0), Y = 2 p_0,
  F(n) = X^(s - a_s(n)) Y^(a_s(n)), physical shell density
  D(u) = (H/B) sum_(n in [B, 2B), T_c^s(n) == u mod H) F(n),
  Z_s = B^(-1) sum_(n in [B, 2B)) F(n), f_hat(r) = B^(-1) sum_n F(n) e(r T_c^s(n)/H),
  K(v) = log_2((X^v + Y^v)/2), Delta = 2(1 - H_2(p_0)) - (1 - 5761472256199 / 6250000000000),
  and Theta(gamma, p) = p Delta - (2 - gamma)(p - 1) K(p/(p - 1)). Passing at (gamma, p)
  means L^(-1) log_2 E[D^p] < Theta(gamma, p).
  (1) Exact zero-mode Parseval gives E[D^2] - Z_s^2 = sum_(r=1)^(H-1) |f_hat(r)|^2
  and E[D^3] = sum_(r,t mod H) f_hat(r) f_hat(t) f_hat(-r - t), with Z_3 = 1 + (b + b^3)/2 > 1
  (b = Y - 1) already at L = 2, s = 3, c = 1 (H = 2).
  (2) For every gamma in [3/2, 2) and c in {1, -1, 5}, restricting D to final odd weight
  a/L <= max(0.707, 0.42 + 1.48*(gamma - 1.5)) or a/L >= gamma - 0.03 strictly passes
  Theta(gamma, 3), reducing full physical cubic T1 on [3/2, 2) to the middle slice.
  (3) On balanced strata (a/L -> gamma p_0, suffix length t/L -> gamma - 1, suffix odd
  count k/t -> p_0), ternary suffix filtering modulo 3^k yields sharp exponential saving
  (p - 1)(gamma - 1)(1 - H_2(p_0)) (> 1/20 at (p, gamma) = (3, 3/2)), with list sizes
  |R_(t,k)| = 35, 417, 4458, 57741 at (t, k) = (8, 5), (12, 7), (16, 10), (20, 12).
  (4) Iterating the inverse Perron operator A(v)_r = d v_(2r mod M) + 1_(r == 2 mod 3) n
  max_(0 <= i < 3) v_(((2r - 1)/3 + i M/3) mod M) across 9 levels M = 3^2 .. 3^10 = 59049
  certifies upper bound 1.334512137 against the exact 4/3 universal floor, yielding
  gamma = 6/5 distinct-endpoint survival eps > 0.06669304, while tilted M = 2187
  certificates give eps > 0.30108488, 0.42208608, 0.48279787 at gamma = 8/5, 9/5, 19/10.
  (5) Exact physical p = 2, 3, 4 moments over L in {12, 14, 16, 18, 20, 22, 24},
  gamma in {1.20, 1.25, 1.30, 1.40, 1.50, 1.60, 1.70, 1.80}, and c in {1, -1, 5}
  give pass counts 59/120, 57/120, 59/120 (L = 12..20) and 26/48 for all three signs
  (L = 22, 24), reveal non-monotonic reversal at gamma = 1.20 (all three rates rise from
  L = 22 to L = 24), and across all integer cuts s in [floor(6L/5), floor(9L/5)] for
  c = +1 certify exact thresholds gamma >= 15/11 (L = 22, p = 3, 4, inclusive),
  gamma >= 4/3 (L = 24, p = 3, 4, inclusive), gamma >= 37/24 (L = 24, p = 2, inclusive),
  and gamma > 1.5437927515047510... (L = 22, p = 2, strict), alongside a Z[1/5] control.

  (c) [Published literature: Corvaja-Zannier (2005), Ru-Vojta (1997), Vojta (1999,
  Theorem 7.7), Evertse-Schlickewei (2002, Theorem 3.1); zero-import for the k = 8186
  automaton and obstructions] Fix eta > 0, q = O(B), c in {1, -1, 5}, and prefix strip
  flatness |alpha a_i - i|, |alpha a'_i - i| <= w = o(B) for all 0 <= i <= q. Suppose two
  length-q parity words share a fixed number k of maximal common runs of lengths g_j with
  arbitrary positive-density edits in the complement.
  (1) If entrance weights agree (a_(t_j) = a'_(t_j)) and sum g_j >= (1 + eta)*B, any
  integer starts with |x - x'| < 2^B merge identically for all large B (Corvaja-Zannier).
  (2) For physical starts 1 <= x, x' < 2^B with arbitrary entrance weights in the flat
  strip w = o(B) and sum g_j >= (2 + eta)*B, trajectories merge identically for all
  large B (Ru-Vojta 1997 / Vojta 1999, Theorem 7.7).
  (3) For any computable w = W(B) = o(B) and fixed rational margins 2 + eta <= q/B <= C,
  finite-shell exhaustion gives a pointwise computable divergent adaptive Hamming radius
  (capped at floor(sqrt(B))), while Evertse-Schlickewei (2002, Theorem 3.1) supplies no
  bound on 2-adic valuations of covering hyperplane normals when k = k(B) -> inf.
  (4) Unconditionally (zero-import), the 3-block equal-length, equal-weight automaton at
  k = 8186 — High (1 -> -1, len 8192, wt 8188: u = 1^8187 01000, v = 0 1^8186 00011),
  Low (1 -> 1, len 8, wt 3: 00011001 / 11100000), Exit (1 -> 0, len 4, wt 1: 1000 / 0010)
  — forces exact merger in arbitrary 2^B-bins throughout q/B > 1 with > 40% aligned
  64-cell coverage and positive mismatch density, and after prepending 0^g / 1^g with
  g = o(B) (e.g. g = floor(sqrt(B))) forces exact merger with growing weight imbalance in
  the physical first bin throughout q/B >= 1 + eta. Moreover, any common run of length
  > (1 + eta)*B entered with weight difference k > 0 that shadows a rational N/D of
  log-height o(B) at fixed Hamming radius forces D | 3^k - 1 (ruling out fixed-radius
  translated counterexamples from periodic rational families c(3^a - 2^a)/(2^P - 3^a)
  with ceil(P/alpha) + 1 <= a < P),
  while Z[1/5] admits nonmerging starts in [1, 2) for any distinct words u, v.

  (d) [Corpus: L13587 for (1); zero-import for (2)]
  (1) Under prefix strip flatness |alpha a_i - i| <= w = o(B) in stratum (d, v) with
  M = 2^(q - B), H_* = log_2(M / (2^d 3^v)), and fixed delta > 0, equal-length,
  equal-weight middles agreeing outside an interior interval I of length l <= H_* - delta*B
  with both end guards >= delta*B have off-diagonal primitive-band contribution at most
  2^(l + eps*B + o(B)) sum_m W_(d,v)(m)^2 for every 0 < eps < delta, saving exponentially
  against the diagonal scale 2^(H_*) sum_m W_(d,v)(m)^2 (whose full-union unnormalized
  total exponent at L = 5/4 is <= 1/4 + (5/4)(H_2(2/5)/64 + (3/5) H_2((p_0 - 2/5)/(3/5)))
  < 0.99003).
  (2) On the complete canonical 24/25 five-cell profile at q/B = 5/4 (per-bit word-count
  exponent e_can = (3/320)(log_2 C(64, 24) + rho log_2(8/5)) = 0.545881237..., where
  rho = (64/3)(5 p_0 - 2) - 24), the second moment of F(k) = sum_w e(k Y_w / 3^A),
  bounded using fourth moments via exact mod-256 additive-energy ratios < 2/3
  (2056292842625919335696275 / 3345886641220718854994784 and
  9036952804341908008317749069 / 13704751682440064430058635264), satisfies
  M^(-1) sum_(0 < |k| < M) |F(k)|^2 <= 2^(((9/4) e_can - (3/1280) log_2(3/2) + o(1)) B)
  < 2^(1.226868 B). Conversely, Parseval and Jensen give
  (P^(-1) sum_(xi != 0) |F_edge(xi)|^4)^(1/2) >= N - N^2/P on an edge of size N << P,
  preventing any two-edge fourth-moment bound that treats the middle by cardinality alone
  from going below 2 e_can > 1.
  [map: multi-block Subspace threshold, stratified T1, and edit merger]
status: proved
tier: 0
depends_on:
  - L13587
  - L13632
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_proof|_proof]]: Proof of L13736: 17,193-box hybrid L13587 pass vs realizable mixed-cell obstruction,
physical-shell T1 Parseval, cubic weight reductions, balanced-stratum ternary suffix
filtering, 9-level inverse Perron, L <= 24 exact moments, positive-density block merger
under prefix strip flatness, zero-import k = 8186 3-block automaton, and off-diagonal /
second-moment-via-fourth-moment Fourier saving.

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence/_index|evidence/]]: Zero-assert exact Fraction and 80-dps outward mpmath.iv verifier for L13736:
full 17,193-box hybrid L13587 certificate, 36-term rational log-series realizable
obstruction, physical-shell T1 Parseval, all 8 asymptotic cubic bounds, ternary
suffix residue lists, all 9 inverse Perron levels through M = 59049 + 3 tilted
M = 2187 rows, k = 8186 automaton and physical q = 60 mergers, unnormalized
diagonal < 0.99003, live mod-256 additive-energy DP, and optional --replay-c
L = 12..24 C moment certification (assets/moments.c).

***

**The whole-interval hybrid `L13587` threshold is pinned to an interval of width $706187 / 10^{15} = 7.06187 \times 10^{-10}$ between an unconditional pass at $d = 0.113025579$ and a realizable mixed-cell obstruction at $d = 0.113025578293813$, accompanied by zero-import stratified $T_1$ moment bounds through $L = 24$, positive-density unrestricted-complement block merger under prefix strip flatness (both Diophantine and elementary $k = 8186$ automaton), and exponential off-diagonal / second-moment-via-fourth-moment Fourier saving.**

## Statement

Write $\alpha := \log_2 3$, $p_0 := 1/\alpha$, and for odd carry $c \in \{1, -1, 5\}$ write $T_c(x) = x/2$ ($x$ even) and $(3x + c)/2$ ($x$ odd), $a_i(w)$ for the odd count in the prefix of length $i$ of a parity word $w$, and $C(w) := \sum_{j=1}^a 2^{i_j} 3^{a - j}$ ($0$-indexed `1`-positions $i_1 < \dots < i_a$) so $2^{|w|} T_c^{|w|}(x) = 3^a x + c C(w)$. **Prefix strip flatness** with width $w = o(B)$ means $|\alpha a_i - i| \le w$ holds at **every** prefix $0 \le i \le q$.

**Provenance split.**

- **Clause (a):** upper pass (1) uses `L13587`; the realizable mixed-cell obstruction (2) is **wholly zero-import**.
- **Clause (b):** wholly **zero-import** (using the explicit rational constant $5761472256199 / 6250000000000$ from `L13632` inside the physical-shell threshold $\Theta(\gamma, p)$).
- **Clause (c):** Parts (1)–(2) invoke published Diophantine approximation theorems — [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005, Subspace Theorem)]], [[../library/ru_vojta_1997_subspace_moving_targets/_index|Ru-Vojta (1997)]] (*proof partially verified*), and [[../library/vojta_1999_nevanlinna_diophantine/_index|Vojta (1999, Theorem 7.7)]] (*claims checked*) — while Part (3) audits [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1|Evertse-Schlickewei (2002, Theorem 3.1)]]; Part (4) (the $k = 8186$ automaton, rational-shadow obstruction, and $\mathbb{Z}[1/5]$ control) is **wholly zero-import**.
- **Clause (d):** Part (1) uses `L13587`; Part (2) is **wholly zero-import**.

1. **(a) Sharp whole-interval hybrid `L13587` threshold.** Consider the whole-interval hybrid `L13587` localization problem at $q = \lfloor L B \rfloor$, global prefix strip $w = o(B)$, designated all-one runs covering $d q$ bits, aligned marked all-one $64$-cells covering the remaining $(2/5 - d) q$ bits, slowly growing run count $K \le K_*(B)$, and $c \in \{1, -1, 5\}$.
   - *(1, Corpus `L13587`)* At $d = 113025579 / 10^9$ (and all larger $d$ by run trimming) with $L = 291105282 / 10^8$, every length-$2^B$ interval of integers satisfies
     $$\limsup_{B \to \infty} \frac{\log_2 \#\{\text{starts}\}}{B} \le \frac{499999999999}{10^{12}} < \frac{1}{2},$$
     certified by an exact $17{,}193$-box outward-squaring and homogeneous upper-tangent bisection (max depth $62$).
   - *(2, Zero-import)* At $d = 113025578293813 / 10^{15}$ ($D = 10^{20}$, certified rational log floors $10000, 119757, 43160$, mark-forgetting loss $< 54/(64 \cdot 2^{52})$), an explicit realizable mixed-cell family defeats every covering argument exposing raw words on a union of intervals with $o(q)$ cuts and separate uniform numerator diameters per remaining interval — even with arbitrary contiguous regrouping, local entropy stratification, exact block diameters, intervals crossing designated runs, disclosed marks, and stripping of common powers of $2$ and $3$. The certified upper and lower endpoints differ by exactly $706187 / 10^{15} = 7.06187 \times 10^{-10}$.
2. **(b) Stratified physical-shell $T_1$ Parseval, cubic weight reductions, ternary suffix filtering, inverse Perron, and exact moments through $L = 24$ *(zero-import)*.** Set $B := 2^L$, $s := \lfloor \gamma L \rfloor$, $h := 2L - s$, $H := 2^h$, $X := 2(1 - p_0)$, $Y := 2 p_0$, $F(n) := X^{s - a_s(n)} Y^{a_s(n)}$, physical shell density
   $$D(u) := \frac{H}{B} \sum_{\substack{n \in [B, 2B) \\ T_c^s(n) \equiv u \bmod H}} F(n),$$
   $Z_s := B^{-1} \sum_{n \in [B, 2B)} F(n)$, $\hat{f}(r) := B^{-1} \sum_{n \in [B, 2B)} F(n) e(r T_c^s(n)/H)$, $K(v) := \log_2((X^v + Y^v)/2)$, $p' := p/(p - 1)$, $\Delta := 2(1 - H_2(p_0)) - (1 - 5761472256199 / 6250000000000)$, and threshold $\Theta(\gamma, p) := p\Delta - (2 - \gamma)(p - 1) K(p')$. Passing at $(\gamma, p)$ means $L^{-1}\log_2 \mathbb{E}[D^p] < \Theta(\gamma, p)$.
   - *(1, Exact zero-mode Parseval)* On every physical shell, $\mathbb{E}[D^2] - Z_s^2 = \sum_{r=1}^{H-1} |\hat{f}(r)|^2$ and $\mathbb{E}[D^3] = \sum_{r, t \bmod H} \hat{f}(r)\hat{f}(t)\hat{f}(-r - t)$. Replacing $Z_s^2$ by $1$ fails already at $L = 2, s = 3, c = 1$ ($H = 2$, odd counts $1, 1, 2, 3$, giving $Z_3 = 1 + (b + b^3)/2 > 1$ with $b = Y - 1$).
   - *(2, Asymptotic cubic passage)* For every $\gamma \in [3/2, 2)$ and $c \in \{1, -1, 5\}$, restricting $D$ to final odd weight $a/L \le \max(0.707, 0.42 + 1.48(\gamma - 1.5))$ or $a/L \ge \gamma - 0.03$ strictly passes $\Theta(\gamma, 3)$, reducing full physical cubic $T_1$ on $[3/2, 2)$ to the middle-weight slice.
   - *(3, Balanced-stratum ternary suffix filtering)* Cutting before the $k$-th last `1` (suffix length $t$) filters residue candidates to $\mathcal{R}_{t, k} = \{2^{-t} c C(v) \bmod 3^k : v_0 = 1, |v|_1 = k\}$. On balanced strata ($a/L \to \gamma p_0$, $t/L \to \gamma - 1$, $k/t \to p_0$), this yields exact exponential saving $(p - 1)(\gamma - 1)(1 - H_2(p_0))$ ($> 1/20$ at $(p, \gamma) = (3, 3/2)$); the list exponent $H_2(p_0)$ is sharp, and $|\mathcal{R}_{t, k}| = 35, 417, 4458, 57741$ at $(t, k) = (8, 5), (12, 7), (16, 10), (20, 12)$.
   - *(4, 9-level inverse Perron)* Iterating $A(v)_r := d v_{2r \bmod M} + \mathbf{1}_{r \equiv 2 \bmod 3} n \max_{0 \le i < 3} v_{((2r - 1)/3 + i M/3) \bmod M}$ across $M = 3^j$ ($j = 2, \dots, 10$, $M = 59{,}049$) certifies upper eigenvalue bound $1.334512137$ against the exact universal $4/3$ floor, yielding $\gamma = 6/5$ distinct-endpoint survival $\varepsilon > 0.06669304$. Tilted $M = 2187$ certificates yield $\varepsilon > 0.30108488$ ($\gamma = 8/5$), $0.42208608$ ($\gamma = 9/5$), and $0.48279787$ ($\gamma = 19/10$).
   - *(5, Exact physical moments through $L = 24$)* Exhaustive evaluation across $L \in \{12, 14, 16, 18, 20, 22, 24\}$, $\gamma \in \{1.20, 1.25, 1.30, 1.40, 1.50, 1.60, 1.70, 1.80\}$, and $c \in \{1, -1, 5\}$ certifies pass counts $59/120, 57/120, 59/120$ ($L = 12..20$) and $26/48$ for all three signs ($L = 22, 24$), reveals a non-monotonic reversal at $\gamma = 1.20$ (all three rates rise from $L = 22$ to $L = 24$ while equal-endpoint contributions exceed $1$), and across every integer cut $s \in [\lfloor 6L/5 \rfloor, \lfloor 9L/5 \rfloor]$ for $c = +1$ establishes exact thresholds $\gamma \ge 15/11$ ($L = 22$, $p = 3, 4$, inclusive), $\gamma \ge 4/3$ ($L = 24$, $p = 3, 4$, inclusive), $\gamma \ge 37/24$ ($L = 24$, $p = 2$, inclusive), and $\gamma > 1.5437927515047510\dots$ ($L = 22$, $p = 2$, strict), alongside a $\mathbb{Z}[1/5]$ rational control.
3. **(c) Unrestricted-complement block merger, $k = 8186$ automaton, and obstructions.** Fix $\eta > 0$, $q = O(B)$, $c \in \{1, -1, 5\}$, and impose **prefix strip flatness** $|\alpha a_i - i| \le w$ and $|\alpha a'_i - i| \le w$ for all $0 \le i \le q$, with $w = o(B)$. Suppose two length-$q$ parity words share a fixed number $k$ of maximal common runs $[t_j, e_j)$ of lengths $g_j = e_j - t_j$, while edits in the complement may have arbitrary count, length, and positive density.
   - *(1, Corvaja-Zannier 2005)* If cumulative odd weights agree at each selected run entrance ($a_{t_j} = a'_{t_j}$) and $\sum_{j=1}^k g_j \ge (1 + \eta) B$, any integer starts with $|x - x'| < 2^B$ merge identically by the end of the last edit for all sufficiently large $B$.
   - *(2, Ru-Vojta 1997 / Vojta 1999, Theorem 7.7)* For physical starts $1 \le x, x' < 2^B$, entrance weights may differ arbitrarily within the flat strip $w = o(B)$; whenever $\sum_{j=1}^k g_j \ge (2 + \eta) B$, trajectories merge identically for all sufficiently large $B$.
   - *(3, Adaptive radius and quantitative audit)* For any computable $w = W(B) = o(B)$ and fixed rational margins $2 + \eta \le q/B \le C$, exhausting the finite physical shell yields a pointwise computable divergent admissible Hamming radius (capped at $\lfloor \sqrt{B} \rfloor$). Conversely, Evertse-Schlickewei (2002, Theorem 3.1) provides no bound on the $2$-adic valuations of covering hyperplane normals, leaving a genuine gap if one tries to send $k = k(B) \to \infty$.
   - *(4, Zero-import $k = 8186$ automaton and controls)* The three equal-length, equal-weight block pairs — High ($1 \to -1$, len $8192$, wt $8188$: $u = 1^{8187} 01000$, $v = 0\,1^{8186} 00011$), Low ($1 \to 1$, len $8$, wt $3$: $u = \text{00011001}$, $v = \text{11100000}$), Exit ($1 \to 0$, len $4$, wt $1$: $u = \text{1000}$, $v = \text{0010}$) — force exact merger in arbitrary $2^B$-bins throughout $q/B > 1$ with $> 40\%$ aligned $64$-cell coverage and positive mismatch density; after prepending $0^g / 1^g$ with any $g = o(B)$ (e.g. $g = \lfloor \sqrt{B} \rfloor$), they force exact merger with growing total-weight imbalance in the physical first bin throughout $q/B \ge 1 + \eta$. Moreover, any common run longer than $(1 + \eta) B$ entered with entrance-weight difference $k > 0$ that shadows a rational $N/D$ of log-height $o(B)$ at fixed Hamming radius forces $D \mid 3^k - 1$, ruling out fixed-radius translated counterexamples from periodic rational families $c(3^a - 2^a)/(2^P - 3^a)$ ($\lceil P/\alpha \rceil + 1 \le a < P$), while $\mathbb{Z}[1/5]$ admits nonmerging starts in $[1, 2)$ for any distinct words $u, v$.
4. **(d) Off-diagonal Fourier cancellation and second-moment saving via fourth moments on the canonical 24/25 family.**
   - *(1, Corpus `L13587`)* Under prefix strip flatness $|\alpha a_i - i| \le w = o(B)$, in stratum $(d, v)$ with $M = 2^{q - B}$, $H_* = \log_2(M/(2^d 3^v))$, and fixed $\delta > 0$, equal-length, equal-weight middles agreeing outside an interior interval $I$ of length $\ell \le H_* - \delta B$ with both end guards $\ge \delta B$ have off-diagonal primitive-band contribution at most $2^{\ell + \varepsilon B + o(B)} \sum_m W_{d,v}(m)^2$ for every $0 < \varepsilon < \delta$, saving exponentially against the diagonal scale $2^{H_*} \sum_m W_{d,v}(m)^2$ (whose full-union unnormalized total exponent at $L = 5/4$ satisfies $\le \frac{1}{4} + \frac{5}{4}\bigl(\frac{1}{64} H_2(2/5) + \frac{3}{5} H_2((p_0 - 2/5)/(3/5))\bigr) < 0.99003$).
   - *(2, Zero-import — second moment bounded using fourth moments)* On the complete canonical $24/25$ five-cell profile at $q/B = 5/4$ ($2/5$ marked all-one $64$-cells and $3/5$ free $64$-cells of weights $24$ or $25$ with weight-$25$ fraction $\rho := \frac{64}{3}(5 p_0 - 2) - 24$, giving per-bit word-count exponent $e_{\mathrm{can}} := \frac{3}{320}(\log_2\binom{64}{24} + \rho \log_2(8/5)) = 0.545881237\dots$), bounding the second moment of $F(k) = \sum_w e(k Y_w / 3^A)$ using fourth moments via exact mod-$256$ additive-energy ratios $< 2/3$ ($2056292842625919335696275 / 3345886641220718854994784$ and $9036952804341908008317749069 / 13704751682440064430058635264$) yields
     $$\frac{1}{M} \sum_{0 < |k| < M} |F(k)|^2 \le 2^{\left[\frac{9}{4} e_{\mathrm{can}} - \frac{3}{1280}\log_2(3/2) + o(1)\right] B} < 2^{1.226868 B}.$$
     Conversely, Parseval and Jensen give $\bigl(P^{-1} \sum_{\xi \ne 0} |F_{\mathrm{edge}}(\xi)|^4\bigr)^{1/2} \ge N - N^2/P$ on an edge of size $N \ll P \asymp M$, preventing any two-edge fourth-moment bound that treats the middle by cardinality alone from pushing below $2 e_{\mathrm{can}} > 1$.

## What it says

**Pinning the whole-interval hybrid `L13587` threshold.** Clause (a) pins the whole-interval hybrid `L13587` passing threshold to an interval of width $706187 / 10^{15} = 7.06187 \times 10^{-10}$ between $0.113025578293813$ and $0.113025579$. Piercing $0.112$ therefore requires coupled multi-interval congruence or offset restrictions rather than finer whole-interval freezing.

**Physical-shell $T_1$, positive-density merger, and Fourier saving.** Clause (b) reduces full physical cubic $T_1$ on $[3/2, 2)$ to the middle-weight slice, pushes inverse Perron bounds to $M = 59{,}049$ near the exact $4/3$ floor, and computes exact physical $p = 2, 3, 4$ moments through $L = 24$ (revealing the $\gamma = 1.20$ reversal and exact all-cut thresholds). Clause (c) extends block merger to arbitrary positive-density complementary edits under prefix strip flatness, gives a zero-import $k = 8186$ automaton, and identifies the $2$-adic valuation gap in Evertse-Schlickewei (2002, Theorem 3.1). Clause (d) establishes exponential off-diagonal saving for interior local edits on the full union and a zero-import second-moment saving via fourth moments on the canonical $24/25$ family alongside its exact Parseval/Jensen barrier $2 e_{\mathrm{can}} > 1$.

## What it does not give

- **Sub-$0.112$ hybrid localization:** Clause (a)(2) proves that whole-interval freezing cannot reach $d \le 0.113025578293813$; it does not rule out coupled multi-interval restrictions and does not produce a lower bound on actual integer starts.
- **Full physical $T_1$ or full `(B4.2)`:** The middle-weight slice of physical cubic $T_1$ on $[3/2, 2)$ remains open, and Clause (d)(2) shows that two-edge fourth-moment bounds treating the middle by cardinality cannot cross $1$ ($2 e_{\mathrm{can}} > 1$).
- **Growing run count $k(B) \to \infty$ or unrestricted unequal-weight translated merger:** Clause (c)(1)–(2) requires fixed run count $k$ and prefix strip flatness $w = o(B)$; Clause (c)(3) explicitly documents why Evertse-Schlickewei (2002, Theorem 3.1) does not close $k = k(B) \to \infty$.

## What was on file and what is new

- `L13587` supplied the multi-block rational Subspace localization tool; `L13736` pins its whole-interval hybrid threshold to width $7.06187 \times 10^{-10}$, proves exponential off-diagonal Fourier saving for interior local edits on the full union, and provides standalone zero-import stratified $T_1$ moment bounds ($L \le 24$), positive-density block merger, the $k = 8186$ automaton, and mod-$256$ additive-energy bounds.

## Standing

- **Tier 0 (`status: proved`).** Provenance is strictly separated by clause: (a)(2), (b), (c)(4), and (d)(2) are wholly zero-import; (a)(1) and (d)(1) use `L13587`; (c)(1)–(2) invoke carded published theorems (`Corvaja-Zannier 2005`, `Ru-Vojta 1997`, `Vojta 1999 Theorem 7.7`). Every computational certificate in (a), (b)(1)–(4), (c)(4), and (d) is live-replayed in default mode of `evidence/main.py`, and all 13 `L = 12..24` C moment streams are archived in `evidence/assets/moments.c`.

## How to verify

Run from the repository root:
```shell
uv run --no-sync python -O wiki/theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence/main.py
```
Default mode live-verifies the 17,193-box hybrid certificate (`b5dee206...`), the 36-term rational log-series realizable obstruction (`e9c4e87b...`), real physical-shell zero-mode Parseval at $L = 2, s = 3$ and $L = 4, s = 5$, all 8 asymptotic cubic bounds, the $t = 8, 12, 16, 20$ ternary suffix lists (`d3dee375...`), all 9 inverse Perron levels through $M = 59{,}049$ (`1b072d24...`) and 3 tilted $M = 2187$ rows (`68cfd577...`), the $k = 8186$ automaton (`efae1790...`) and physical $q = 60$ mergers, the unnormalized diagonal $< 0.99003$, the live mod-$256$ additive-energy DP (`aa8b3594...`), and the exact $(9/4)e_{\mathrm{can}} - (3/1280)\log_2(3/2) < 1.226868$ & $2 e_{\mathrm{can}} > 1$ bounds. Pass `--replay-c` to also compile and execute `evidence/assets/moments.c` (`-O3 -Wall -Wextra -Werror`) and verify all 13 `L = 12..24` SHA-256 streams, all 96 table integers, all 6 pass counts, and all 6 all-cut thresholds in 80-dps outward `mpmath.iv`.

## Roadmap

- Closing the middle-weight slice of physical cubic $T_1$ on $[3/2, 2)$, designing coupled multi-interval congruence constraints to pierce $d \le 0.112$, and controlling $2$-adic valuations of covering hyperplane normals for growing $k = k(B) \to \infty$ remain the next open targets.
