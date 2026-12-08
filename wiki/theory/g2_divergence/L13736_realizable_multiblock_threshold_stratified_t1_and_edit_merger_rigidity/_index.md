---
name: theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity
desc: |
  Whole-interval hybrid L13587 threshold pinned within 706187 / 10^15
  (0.113025579 pass vs 0.113025578293813 realizable obstruction), stratified
  physical-shell T1 Parseval, cubic passage, 9-level inverse Perron through
  M = 3^10 = 59049, exact physical p = 2, 3, 4 moments through L = 24,
  positive-density unrestricted-complement block merger, zero-import k = 8186
  3-block merger automaton, and off-diagonal Fourier / fourth-moment saving
  on the canonical 24/25 five-cell family.
tags: []
sources: []
id: L13736
statement: |
  (a) [Corpus: L13587 for upper pass; zero-import for realizable obstruction]
  The whole-interval hybrid L13587 threshold is pinned within 706187 / 10^15
  (< 7.07e-10): it passes at d = 0.113025579 (L = 2.91105282, start exponent
  <= 499999999999 / 10^12 < 1/2, certified by a 17,193-box bisection), while
  an explicit realizable mixed-cell obstruction occurs at
  d = 0.113025578293813 (D = 10^20, rational log floors 10000, 119757, 43160,
  false-positive loss < 54 / (64 * 2^52)).
  (b) [Zero-import] On physical T1 shells: (1) exact zero-mode Parseval gives
  E[D^2] - Z_s^2 = sum_(r=1)^(H-1) |f_hat(r)|^2; (2) asymptotic cubic passage
  holds on 3/2 <= gamma < 2 whenever a/L <= max(0.707, 0.42 + 1.48*(gamma -
  1.5)) or a/L >= gamma - 0.03; (3) ternary suffix filtering saves
  (p - 1)*(gamma - 1)*(1 - H_2(p_0)) > 1/20 at (p, gamma) = (3, 3/2); (4) a
  9-level inverse Perron certificate through M = 3^10 = 59049 (eigenvalue
  bound 1.334512137 against the exact 4/3 floor) yields gamma = 6/5 survival
  eps > 0.06669304, with tilted M = 2187 bounds 0.30108488, 0.42208608, and
  0.48279787 at gamma = 8/5, 9/5, 19/10; (5) exact physical p = 2, 3, 4
  moments through L = 24 exhibit non-monotonic reversal at gamma = 1.20 and
  all-cut thresholds 15/11 (L = 22 cubic/quartic), 4/3 (L = 24 cubic/quartic),
  37/24 (L = 24 quadratic), and 1.5437927515047510... (L = 22 quadratic).
  (c) [Published literature: Corvaja-Zannier (2005), Ru-Vojta (1997), Vojta
  (1999, Theorem 7.7), Evertse-Schlickewei (2002, Theorem 3.1); zero-import
  for the k = 8186 automaton and obstructions] Fix eta > 0, q = O(B),
  c in {1, -1, 5}, and a sublinear strip w = o(B). For two length-q parity
  words sharing a fixed number k of maximal common runs of lengths g_j with
  arbitrary positive-density edits in the complement: (1) if entrance weights
  agree and sum g_j >= (1 + eta)*B, any starts with |x - x'| < 2^B merge
  identically (Corvaja-Zannier 2005); (2) for physical starts 1 <= x, x' < 2^B
  with arbitrary entrance weights in the strip w = o(B) and
  sum g_j >= (2 + eta)*B, trajectories merge identically (Ru-Vojta 1997 /
  Vojta 1999, Theorem 7.7); (3) finite-shell exhaustion gives a pointwise
  computable adaptive Hamming radius, while Evertse-Schlickewei (2002,
  Theorem 3.1) supplies no bound on 2-adic valuations of covering hyperplane
  normals when k = k(B) -> inf; (4) unconditionally (zero-import), the
  3-block structured-edit automaton at k = 8186 (High u = 1^8187 01000,
  v = 0 1^8186 00011; Low 00011001 / 11100000; Exit 1000 / 0010) forces
  exact merger throughout q/B > 1 with > 40% aligned 64-cell coverage and
  floor(sqrt(B)) weight imbalance in the physical first bin, accompanied by a
  rational-shadow obstruction (D | 3^k - 1) and a Z[1/5] nonmerging control.
  (d) [Corpus: L13587 for (1); zero-import for (2)] (1) For interior local
  edits of length l <= H_* - delta*B with end guards >= delta*B, the
  off-diagonal primitive-band Fourier contribution is at most
  2^(l + eps*B + o(B)) * sum W_(d,v)(m)^2 for every 0 < eps < delta, saving
  exponentially against the diagonal scale 2^(H_*) * sum W_(d,v)(m)^2 (whose
  full-union total exponent is < 0.99003 at L = 5/4). (2) On the complete
  canonical 24/25 five-cell family at q/B = 5/4, the fourth-moment Fourier
  average is < 2^(1.226868*B) via exact mod-256 additive-energy ratios < 2/3
  (2056292842625919335696275 / 3345886641220718854994784 and
  9036952804341908008317749069 / 13704751682440064430058635264), while
  Parseval and Jensen prevent pushing the two-edge fourth-moment bound below
  2 * e_can > 1 by cardinality alone.
  [map: multi-block Subspace threshold, stratified T1, and edit merger]
status: proved
tier: 0
depends_on:
  - L13587
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T15:11:51Z
---

# theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_proof|_proof]]: Proof of L13736: 17,193-box hybrid L13587 pass vs realizable mixed-cell
obstruction, physical-shell T1 Parseval, cubic passage, 9-level inverse
Perron, L <= 24 exact moments, positive-density block merger via
Corvaja-Zannier (2005) and Ru-Vojta (1997) / Vojta (1999, Theorem 7.7),
zero-import k = 8186 3-block automaton, and off-diagonal / fourth-moment
Fourier saving.

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence/_index|evidence/]]: Pure-Python exact rational and 110-dps outward mpmath.iv checks for L13736:
hybrid L13587 threshold gap 706187 / 10^15, realizable obstruction
inequalities, exact L = 2 s = 3 T1 zero-mode Parseval, ternary suffix
saving > 1/20, exact k = 8186 3-block automaton transition identities and
physical mergers across c in {1, -1, 5}, and exact mod-256 additive-energy
ratios < 2/3 and < 1.226868 exponent certificate.

***

**The whole-interval hybrid `L13587` threshold is pinned within $7.07 \times 10^{-10}$ between an unconditional pass at $d = 0.113025579$ and a realizable mixed-cell obstruction at $d = 0.113025578293813$, accompanied by zero-import stratified $T_1$ moment bounds through $L = 24$, positive-density unrestricted-complement block merger (both Diophantine and elementary $k = 8186$ automaton), and exponential off-diagonal / fourth-moment Fourier saving.**

## Statement

**Provenance split.**

- **Clause (a):** upper pass uses `L13587`; the realizable mixed-cell obstruction is **zero-import**.
- **Clause (b):** wholly **zero-import**.
- **Clause (c):** Parts (1)–(2) invoke published Diophantine approximation theorems — [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005, Subspace Theorem)]], [[../library/ru_vojta_1997_subspace_moving_targets/_index|Ru-Vojta (1997)]] (*proof partially verified*), and [[../library/vojta_1999_nevanlinna_diophantine/_index|Vojta (1999, Theorem 7.7)]] (*claims checked*) — with Part (3) auditing Evertse-Schlickewei (2002, Theorem 3.1); Part (4) (the $k = 8186$ automaton, rational-shadow obstruction, and $\mathbb{Z}[1/5]$ control) is **zero-import**.
- **Clause (d):** Part (1) uses `L13587`; Part (2) is **zero-import**.

1. **(a) Sharp whole-interval hybrid `L13587` threshold.**
   - *(Corpus `L13587`)* The hybrid multi-block threshold passes at $d = 0.113025579$ ($L = 2.91105282$), with certified start exponent $\le 499999999999 / 10^{12} < 1/2$ across a $17{,}193$-box bisection.
   - *(Zero-import)* An explicit realizable mixed-cell distribution obstructs passage at $d = 0.113025578293813$ ($D = 10^{20}$, certified rational log floors $10000$, $119757$, $43160$, false-positive loss $< 54/(64 \cdot 2^{52})$), pinning the threshold within $706187 / 10^{15} < 7.07 \times 10^{-10}$.
2. **(b) Stratified physical-shell $T_1$ Parseval, inverse Perron, and exact moments through $L = 24$ *(zero-import)*.**
   - *(Parseval)* On every physical $T_1$ shell, $\mathbb{E}[D^2] - Z_s^2 = \sum_{r=1}^{H-1} |\hat{f}(r)|^2$.
   - *(Asymptotic cubic passage)* On $3/2 \le \gamma < 2$, cubic passage holds whenever $a/L \le \max(0.707, 0.42 + 1.48(\gamma - 1.5))$ or $a/L \ge \gamma - 0.03$.
   - *(Ternary suffix filtering)* At $(p, \gamma) = (3, 3/2)$ with $p_0 = 1/\log_2 3$, suffix filtering saves $(p - 1)(\gamma - 1)(1 - H_2(p_0)) > 1/20$.
   - *(9-level inverse Perron)* Through $M = 3^{10} = 59{,}049$, the certified eigenvalue bound $1.334512137$ against the exact $4/3$ floor yields $\gamma = 6/5$ survival $\varepsilon > 0.06669304$, and tilted $M = 2187$ certificates give $0.30108488$, $0.42208608$, and $0.48279787$ at $\gamma = 8/5, 9/5, 19/10$.
   - *(Exact physical moments through $L = 24$)* Exact $p = 2, 3, 4$ moments through $L = 24$ establish non-monotonic reversal at $\gamma = 1.20$ and all-cut thresholds $15/11$ ($L = 22$ cubic/quartic), $4/3$ ($L = 24$ cubic/quartic), $37/24$ ($L = 24$ quadratic), and $1.5437927515047510...$ ($L = 22$ quadratic).
3. **(c) Unrestricted-complement block merger, $k = 8186$ automaton, and obstructions.** Fix $\eta > 0$, $q = O(B)$, $c \in \{1, -1, 5\}$, and a sublinear strip $w = o(B)$. Suppose two length-$q$ parity words share a fixed number $k$ of maximal common runs of lengths $g_j$, while edits in the complement may have arbitrary count, length, and positive density.
   - *(1, Corvaja-Zannier 2005)* If cumulative odd weights agree at each selected run entrance and $\sum_{j=1}^k g_j \ge (1 + \eta)B$, then any integer starts with $|x - x'| < 2^B$ merge identically by the end of the last edit for all sufficiently large $B$.
   - *(2, Ru-Vojta 1997 / Vojta 1999, Theorem 7.7)* For physical starts $1 \le x, x' < 2^B$, entrance weights may differ arbitrarily within the strip $w = o(B)$; whenever $\sum_{j=1}^k g_j \ge (2 + \eta)B$, trajectories merge identically for all sufficiently large $B$.
   - *(3, Adaptive radius and quantitative audit)* Finite-shell exhaustion gives a pointwise computable divergent admissible Hamming radius (capped at $\lfloor \sqrt{B} \rfloor$). Conversely, Evertse-Schlickewei (2002, Theorem 3.1) provides no bound on the $2$-adic valuations of covering hyperplane normals, leaving a genuine gap if one tries to send $k = k(B) \to \infty$.
   - *(4, Zero-import $k = 8186$ automaton and controls)* The three equal-length, equal-weight block pairs — High ($1 \to -1$, len $8192$, wt $8188$: $u = 1^{8187} 01000$, $v = 0\,1^{8186} 00011$), Low ($1 \to 1$, len $8$, wt $3$: $u = \text{00011001}$, $v = \text{11100000}$), Exit ($1 \to 0$, len $4$, wt $1$: $u = \text{1000}$, $v = \text{0010}$) — force exact merger throughout $q/B > 1$ with $> 40\%$ aligned $64$-cell coverage and $\lfloor \sqrt{B} \rfloor$ total-weight imbalance in the physical first bin. Moreover, any common run longer than $(1 + \eta)B$ shadowing a rational $N/D$ of log-height $o(B)$ at fixed Hamming radius forces $D \mid 3^k - 1$, ruling out fixed-radius translated counterexamples from periodic rational families, while $\mathbb{Z}[1/5]$ admits nonmerging starts in $[1, 2)$ for any distinct words $u, v$.
4. **(d) Off-diagonal Fourier cancellation and fourth-moment saving on the canonical 24/25 family.**
   - *(1, Corpus `L13587`)* In stratum $(d, v)$ with $M = 2^{q - B}$, $H_* = \log_2(M/(2^d 3^v))$, and fixed $\delta > 0$, equal-length, equal-weight middles agreeing outside an interior interval of length $\ell \le H_* - \delta B$ with both end guards $\ge \delta B$ have off-diagonal primitive-band contribution at most $2^{\ell + \varepsilon B + o(B)} \sum_m W_{d,v}(m)^2$ for every $0 < \varepsilon < \delta$, saving exponentially against the diagonal scale $2^{H_*} \sum_m W_{d,v}(m)^2$ (whose full-union total exponent is $< 0.99003$ at $L = 5/4$).
   - *(2, Zero-import)* On the complete canonical $24/25$ five-cell profile at $q/B = 5/4$, the fourth-moment Fourier average satisfies
     $$\frac{1}{M} \sum_{0 < |k| < M} |F(k)|^2 \le 2^{\left[\frac{9}{4} e_{\mathrm{can}} - \frac{3}{1280}\log_2(3/2) + o(1)\right] B} < 2^{1.226868 B}$$
     via exact mod-$256$ additive-energy ratios $< 2/3$ ($2056292842625919335696275 / 3345886641220718854994784$ and $9036952804341908008317749069 / 13704751682440064430058635264$). Conversely, Parseval and Jensen prevent pushing the two-edge fourth-moment bound below $2 e_{\mathrm{can}} > 1$ by bounding the middle by cardinality alone.

## What it says

**Closing the hybrid `L13587` gap and sharpening edit rigidity.** Clause (a) pins the whole-interval hybrid `L13587` threshold to ten decimal places ($7.07 \times 10^{-10}$), proving that further improvement requires changing the decomposition rather than refining box precision. Clause (b) maps the exact $T_1$ physical-shell moment landscape through $L = 24$ without external imports, while Clauses (c)–(d) push edit-merger rigidity into the positive-density complementary-edit regime and certify off-diagonal Fourier and fourth-moment cancellation on the canonical $24/25$ five-cell family.
