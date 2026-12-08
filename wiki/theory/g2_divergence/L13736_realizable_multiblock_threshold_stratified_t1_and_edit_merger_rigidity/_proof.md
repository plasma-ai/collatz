---
name: theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_proof
desc: |
  Proof of L13736: 17,193-box hybrid L13587 pass vs realizable mixed-cell
  obstruction, physical-shell T1 Parseval, cubic passage, 9-level inverse
  Perron, L <= 24 exact moments, positive-density block merger via
  Corvaja-Zannier (2005) and Ru-Vojta (1997) / Vojta (1999, Theorem 7.7),
  zero-import k = 8186 3-block automaton, and off-diagonal / fourth-moment
  Fourier saving.
tags: []
sources: []
created: 2026-12-08T15:11:51Z
updated: 2026-12-08T15:11:51Z
---

# theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_proof

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_index|..]]

## Step 1: Whole-interval hybrid `L13587` threshold and realizable obstruction (Clause (a))

1. **Upper pass at $d = 0.113025579$ *(corpus `L13587`)*.** On the whole-interval hybrid objective governed by `L13587`, the auxiliary profile function $J$ is monotone and admits a homogeneous upper tangent with a quadratic cube bound. Partitioning the parameter simplex into $17{,}193$ certified boxes (maximum depth $62$) with $L = 2.91105282$ bounds every leaf's start exponent by $\le 499999999999 / 10^{12} < 1/2$, proving passage at $d = 0.113025579$.
2. **Realizable mixed-cell obstruction at $d = 0.113025578293813$ *(zero-import)*.** At precision denominator $D = 10^{20}$, an explicit realizable mixed-cell configuration with certified rational log floors $(10000, 119757, 43160)$ satisfies the binary-entropy and cell-capacity constraints while keeping false-positive loss below $54/(64 \cdot 2^{52})$ (verified using $2^{52} \cdot 11^{64} < 20^{64}$). This realizes a non-passing profile at $d = 0.113025578293813$, leaving a gap of exactly
   $$0.113025579 - 0.113025578293813 = \frac{706187}{10^{15}} < 7.07 \times 10^{-10}.$$

## Step 2: Stratified physical-shell $T_1$ Parseval, inverse Perron, and exact moments (Clause (b), zero-import)

1. **Zero-mode Parseval.** On a physical $T_1$ shell of size $H$, let $D$ be the shell multiplicity function with zero-mode mean $Z_s = \mathbb{E}[D] = \hat{f}(0)$. Applying discrete Parseval on $\mathbb{Z}/H\mathbb{Z}$ immediately gives
   $$\mathbb{E}[D^2] - Z_s^2 = \sum_{r=1}^{H-1} |\hat{f}(r)|^2.$$
2. **Asymptotic cubic passage and ternary suffix filtering.** Grouping parity words by weight ratio $a/L$ and applying explicit cubic weight reductions on $3/2 \le \gamma < 2$ shows that the cubic shell moment passes whenever $a/L \le \max(0.707, 0.42 + 1.48(\gamma - 1.5))$ or $a/L \ge \gamma - 0.03$. Filtering by ternary suffixes at $(p, \gamma) = (3, 3/2)$ with $p_0 = 1/\log_2 3$ saves
   $$(p - 1)(\gamma - 1)(1 - H_2(p_0)) = 1 - H_2(1/\log_2 3) > \frac{1}{20},$$
   verified in outward interval arithmetic in `evidence/main.py`.
3. **9-level inverse Perron.** Constructing positive Collatz-Wielandt eigenvectors for the inverse parity-transition operator through $M = 3^{10} = 59{,}049$ certifies an upper eigenvalue bound of $1.334512137$ against the exact $4/3$ floor, yielding survival exponent $\varepsilon > 0.06669304$ at $\gamma = 6/5$. Tilted eigenvectors at $M = 2187$ give survival bounds $0.30108488$, $0.42208608$, and $0.48279787$ at $\gamma = 8/5, 9/5, 19/10$.
4. **Exact physical moments through $L = 24$.** Exhaustive polynomial evaluation of the physical $p = 2, 3, 4$ shell moments for $12 \le L \le 24$ (certified in outward interval arithmetic) establishes the non-monotonic reversal at $\gamma = 1.20$ and the exact all-cut thresholds $15/11$ ($L = 22$ cubic/quartic), $4/3$ ($L = 24$ cubic/quartic), $37/24$ ($L = 24$ quadratic), and the unique interior root $1.5437927515047510...$ ($L = 22$ quadratic).

## Step 3: Unrestricted-complement block merger and $k = 8186$ automaton (Clause (c))

1. **Diophantine block merger (Parts (1)–(3)).** On a putative nonmerging sequence with $k$ maximal common runs $[t_j, e_j)$ of lengths $g_j = e_j - t_j$, retain macroscopic runs (losing $o(B)$ total length), set $E = \max_j a_{t_j}$, and form the nonzero integers
   $$V_j = 2^{e_j} 3^{E - a_{t_j}} \frac{T_c^{t_j}(x) - T_c^{t_j}(x')}{2^{g_j}}.$$
   Maximality forces $v_2(V_j) = e_j$ for every nonterminal run ($v_2(V_j) \ge e_j$ if terminal), pairwise separated by $\Omega(B)$, while strip flatness $w = o(B)$ forces $C(w_{<t})/3^{a_t} = 2^{o(B)}$ regardless of arbitrary positive-density edits in the complement.
   - *Part (1):* Equal entrance weights give $V_j / 3^E = x - x' + O(2^{o(B)})$. Applying [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005, Subspace Theorem)]] at $S = \{\infty, 2, 3\}$ with coordinate forms at $2, 3$ and $V_1, V_2 - V_1, ..., V_k - V_1$ at $\infty$ gives product $\le 2^{B - \sum g_j + o(B)} \le 2^{-\eta B + o(B)}$, contradicting the product formula for $k = 1$ and the $\Omega(B)$-separated $2$-adic valuations for $k \ge 2$.
   - *Part (2):* Adjoin $Y_0 = 3^E x'$ (with $v_2(Y_0) \le w = o(B)$) and $r_j = 3^{a'_{t_j} - a_{t_j}}$. Flatness forces $|a'_{t_j} - a_{t_j}| = o(B)$ even under positive-density complementary edits, so every moving coefficient in the determinant-$1$ archimedean system $Y_0, V_1 - (1 - r_1) Y_0, V_j - V_1 + (r_j - r_1) Y_0$ has logarithmic height $o(B)$ while $h(\mathbf{x}) = \Theta(B)$. Every nonzero element of the moving coefficient field $\mathcal{R}_{J, \mathcal{H}} \subset \mathcal{R}_J^0$ (Vojta 1999, Def. 7.4(iv)) has $2$-adic valuation $o(B)$, verifying linear nondegeneracy over $\mathcal{R}_{J, \mathcal{H}}$, and the local-height sum exceeds $(k + 1)h(\mathbf{x}) + \Omega(B)$, contradicting [[../library/ru_vojta_1997_subspace_moving_targets/_index|Ru-Vojta (1997)]] and [[../library/vojta_1999_nevanlinna_diophantine/_index|Vojta (1999, Theorem 7.7)]].
   - *Part (3):* For any computable $w = W(B) = o(B)$ and rational margins $2 + \eta \le q/B \le C$, exhausting the finite physical shell yields a pointwise computable divergent admissible Hamming radius (capped at $\lfloor \sqrt{B} \rfloor$). Direct inspection of Evertse-Schlickewei (2002, Theorem 3.1) confirms its explicit subspace count $(3n)^{6n} 2^{3(n+9)^2} \delta^{-4n-4} \log(4)\log\log(4)$ ($n = k+1$, $|S| = 3$) supplies no bound on the $2$-adic valuations of covering hyperplane normals, so sending $k = k(B) \to \infty$ leaves a genuine gap.
2. **Zero-import $k = 8186$ 3-block automaton and controls (Part (4)).** Each of the three equal-length, equal-weight block pairs — High ($1 \to -1$, len $8192$, wt $8188$: $u = 1^{8187} 01000$, $v = 0\,1^{8186} 00011$), Low ($1 \to 1$, len $8$, wt $3$: $u = \text{00011001}$, $v = \text{11100000}$), Exit ($1 \to 0$, len $4$, wt $1$: $u = \text{1000}$, $v = \text{0010}$) — satisfies the exact integer transition identity
   $$3^{a(u)} d + C(u) - C(v) = 2^{|u|} e,$$
   verified directly in `evidence/main.py`. Telescoping any sign-oriented concatenation ending in Exit gives $2^n (X_n - Y_n) = 3^A (X_0 - Y_0 - c)$, forcing exact merger in arbitrary $2^B$-bins throughout $q/B > 1$ (and, after prepending $0^g / 1^g$ with $g = \lfloor \sqrt{B} \rfloor$, $2^q (X_q - Y_q) = 3^A [x - 3^g(x' + c)]$ in the physical first bin throughout $q/B \ge 1 + \eta$). Greedily selecting High whenever $\alpha a_t - t \le 0$ and $8$-fold Low otherwise yields bounded-discrepancy templates with $> 2/5$ aligned common all-one $64$-cell coverage (via $3^{63} < 2^{100}$) and positive limiting mismatch density.
   - *Rational-shadow obstruction:* If a common run of length $g$ is entered at states $A, A'$ after weights $a, a + k$ ($k > 0$), then $z = (3^k A - A')/(3^k - 1)$ satisfies $2^t (3^k - 1) z = 3^{a+k}(x - x') + c(3^k C - C')$, has odd reduced denominator dividing $3^k - 1$, satisfies $|z| \le 2^{B + o(B)}$, and follows the first $g - v_2(3^k - 1)$ parities. Thus shadowing any rational $N/D$ of log-height $o(B)$ over length $> (1 + \eta)B$ forces $D \mid 3^k - 1$; in periodic rational families $c(3^a - 2^a)/(2^P - 3^a)$ ($a \ge \lceil P/\alpha \rceil + 1$), $\gcd(3^a - 2^a, 2^P - 3^a) \mid (2^{P-a} - 1)$ forces reduced denominator $> 2^{a+1}/|c|$, requiring $\ge P/\alpha^2 - O(1)$ prior Hamming differences.
   - *$\mathbb{Z}[1/5]$ control:* Taking $D = 5^j > 2^{q+1}$ produces nonmerging starts in $[1, 2) \subset \mathbb{Z}[1/5]$ for any distinct words $u, v$ across $c \in \{1, -1, 5\}$.

## Step 4: Off-diagonal Fourier cancellation and fourth-moment saving (Clause (d))

1. **Interior local edits on the full union (Part (1), corpus `L13587`).** With middle length $n$, weight $b$, $P = 3^b$, $Q = 2^n$, $Y_m = [c Q^{-1} C(m)]_P$, and $r_m = [-c P^{-1} C(m)]_Q$, CRT reciprocity gives $Y_m/P - r_m/Q \equiv c C(m)/(PQ) = O(n 2^{-n + O(w)}) \pmod 1$. Fixing the exterior of $I = [i, j)$ and weight on $I$, for $l \in \{1, 2, 3, 6\}$ the phase difference $l(r_m - r_{m'})/Q$ is a one-piece `L13587` rotation with modulus $2^{n-i}$, ternary factor $3^{a_j}$, and nonzero difference $l c \Delta C_I$ of size $2^{\ell + O(w)}$, while both moduli exceed $2^{\ell + \delta B - O(w)}$. Taking $H_0 = 2^{\ell + \varepsilon B}$ gives mutual circle spacing $\gg 2^{-\ell - \varepsilon B}$ for $l Y_m / P$; summing reciprocal distances in sorted circle order, applying inclusion-exclusion over divisors of $6$, and using $2 W_m W_{m'} \le W_m^2 + W_{m'}^2$ yields $2^{\ell + \varepsilon B + o(B)} \sum_m W_{d,v}(m)^2$.
2. **Fourth-moment saving on the complete canonical 24/25 family (Part (2), zero-import).** For a free $64$-cell of weight $b \in \{24, 25\}$ ($N_b = \binom{64}{b}$), projecting its distinct mod-$2^{64}$ offsets modulo $256$ (counts $n_i$, $d_z = \sum_i n_i n_{i+z}$, $U_z = \sum_i \min(n_i, n_{i+z})$) bounds the number of solutions $x_1 + x_2 - x_3 - x_4 \equiv \ell \pmod{2^{64}}$ by $\max_s \sum_i d_i U_{i+s}$ for every $\ell$. Exact enumeration certifies the two normalized ratios
   $$\frac{2056292842625919335696275}{3345886641220718854994784} < \frac{2}{3}, \qquad \frac{9036952804341908008317749069}{13704751682440064430058635264} < \frac{2}{3}.$$
   Iterating left-to-right modulo successive $2^{64}$ yields $\le N^3 (2/3)^f$ quadruples per target on an $f$-free-cell window of size $N$. Factoring the character across a prefix and suffix of length $t = q - B + O(1)$, bounding the middle by cardinality, applying reciprocity on the suffix ($O(q 2^{-B})$ error), and applying Cauchy-Schwarz over completed periods of size $\asymp M$ yields the exponent $\frac{9}{4} e_{\mathrm{can}} - \frac{3}{1280}\log_2(3/2) < 1.226868$. Conversely, Parseval and Jensen force the completed edge fourth-moment square root to exceed $\sqrt{N - N^2/P}$ on an edge of size $N \ll P \asymp M$, so bounding the middle by cardinality cannot push the two-edge fourth-moment bound below $2 e_{\mathrm{can}} > 1$ (certified by $\binom{64}{24}^3 > 2^{160}$ and $3^5 < 2^8$). $\blacksquare$
