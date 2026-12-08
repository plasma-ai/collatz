---
name: theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof
desc: |
  Proof of L13713: elementary block Holder inequality for signed
  autocorrelations, correlated {0, 3, 4, 7} integer-projection spread bounds
  (2.8464 / 2.8419), Gaussian PSD arbitrary-kernel obstruction (> 0.806516),
  explicit 311/194 fourth-moment saddle-Weyl bound, Robert-Sargos Lemma 4 +
  Bourgain (2017) asymptotic d_2/d_3 bounds, and all-period 2.68179 bootstrap.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T15:11:51Z
---

# theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|..]]

***

## Lemma 1: Elementary block Hölder inequality for signed autocorrelations

Let each block $i$ carry a centrally symmetric integer alphabet $A_i$ with
midpoint $a_{0, i}$, a symmetric probability law $\sigma_i$ on $A_i$, and the
autocorrelation $W_i$ of a finitely supported real vector (so
$\widehat{W_i} = \mu_i \ge 0$ is even on $\mathbb{T}$, even if $W_i$ takes
negative values). For even $h \ge 2$, define

$$
g_i(a) := \mathbb{E}_{\sigma_i^{h - 1}} W_i\!\left(a + \sum_{j = 1}^{h - 1} X_j - h a_{0, i}\right),
\qquad E_i := \sum_{a \in A_i} \sigma_i(a) g_i(a),
\qquad b_i := \frac{(\min_{a \in A_i} g_i(a))^h}{E_i^{h - 1}},
$$

assuming $\min_a g_i(a) > 0$. Centering each alphabet at $a_{0, i}$, symmetry
gives $\widehat{\sigma_i}(\theta_i) \in \mathbb{R}$. For any joint row law
$\nu$ on $\prod_i A_i$, Fubini gives
$I := \int_{\mathbb{T}^m} \widehat{\nu}(\theta) \prod_i \widehat{\sigma_i}(\theta_i)^{h - 1}\, d\mu_i(\theta_i) = \mathbb{E}_{a \sim \nu}\prod_i g_i(a_i) \ge \prod_i \min_a g_i(a) > 0$.
Applying Hölder's inequality with exponents $(h, h/(h - 1))$ against the
nonnegative product measure $\prod d\mu_i$ and raising to $h$ gives, for the
difference $D_i$ of two independent $h/2$-sums of block $i$ under $\nu$,

$$
\mathbb{E}\prod_i W_i(D_i) \ge \prod_i b_i.
$$

## Proof of Clause (a): Correlated integer-projection all-alphabet spread

Under common-wrap normalization $Y_i = (2 - b_i) x_i$, $e_i = m_i + b_i - b_{i + 1}$.
For $S_0 \le 3$, three consecutive free sites have zero phase measure and
every adjacent free pair has $m_i = 2$, so all four pairs
$(b_i, b_{i + 1}) \in \{0, 1\}^2$ are legal and contribute the integer
alphabet $A = \{0, 3, 4, 7\}$ (via $3 d + 4 e$) before ternary reduction.
Partitioning the clock into $B$-step blocks and merging adjacent free sites
inside the same block into a single integer symbol
$v = 3 d + 4 e \in \{-7 h/2, \dots, 7 h/2\}$ with weight $f(v) = W(v)^2$,
distinct realized signed endpoint numerators $z'$ yield distinct projected
symbol vectors (since $3^k > 8 h q z$).

Combining Lemma 1, the triangle inequality, and Cauchy–Schwarz preserves exact
piece carries and the single $q$-charge in
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/_index|Corvaja–Zannier (2005)]]
(p. 741). Letting $G_B$ be the normalized ternary distribution
($n_f = \sum f$), irrational equidistribution of $B p$ gives
$\min(d_h, y - 1) \le r_h y$ ($r_h = c_h + 1/99999$, with $d_6 = 3$ and
$d_{10} = 4$ by Carbery–Li–Pang–Yung 2026, *J. Geom. Anal.* 36, art. 48,
Thm 6.1, eq. (33)), where

$$
c_h = \frac{4}{3 B \theta} \int_0^1 \left\{\frac{1}{4}\log_2 B_2(G_B(x)) + \sum_{\text{symbols in block}} \log_2\frac{n_f}{b^2}\right\} dx.
$$

Clamping the carry transition $c \mapsto (2^m c + \delta)/3^t$ at radius
$R = 11$ (a rigorous majorant because the completion weight is a Fourier
coefficient of a nonnegative fourth-power product, maximized at $0$) with
symmetric pair laws $v = 267140/10^6$ ($h = 6$) and $311539/10^6$ ($h = 10$)
on $\{0, 3, 4, 7\}$ certifies at $B = 2048$:

- At $S_0 = 2.8464$: $\lfloor 10^9 r_6 \rfloor = 667253620$ and
  $\lfloor 10^9 r_{10} \rfloor = 777576802$, satisfying $(1 - r_6) y_0 > 1$,
  $r_{10} + r_6 / 3 < 1$, and $4 / r_{10} > 5.1163051$, contradicting
  [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]
  and proving (a1);
- At $S_0 = 2.8419$: $\lfloor 10^9 r_6 \rfloor = 664273579$ and
  $\lfloor 10^9 r_{10} \rfloor = 774178316$, satisfying $(1 - r_6) y_0 > 1$,
  $r_{10} + r_6 / 3 < 1$, and $4 / r_{10} > 31/6$, contradicting
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
  and proving (a2).

## Proof of Clause (b): Zero-import arbitrary-kernel obstruction at $h \ge 12$

Put $s = 1 - 1/r \in [0, 1)$ and $P_i = 2^{-12}\binom{12}{i}$ ($0 \le i \le 12$).
Testing the uniform row law bounds any universal mass guarantee by
$\mathbb{E}_{P^{\otimes m}}|W|$, and replacing $W$ by $|W|$ preserves $W^2$.
For $0 < a < 1$, $K_{i j} = a^{(i - j)^2}$ is positive semidefinite with
positive entries, so $J(V) := \sum_{i, j} K_{i j} V_i^2 V_j^2$ is convex on
$V \ge 0$. Supporting-plane convexity at $\lambda v$ maximized over
$\lambda > 0$ proves $J(V) \ge J_* (\mathbb{E}_P V)^4$ with
$J_* = (\min_i g_i / P_i)^4 / (\sum_i v_i g_i)^3$
($g_i = v_i \sum_j K_{i j} v_j^2$), tensorizing on $v^{\otimes m}$ to
$J^{(m)}(|W|) \ge J_*^m (\mathbb{E}_{P^{\otimes m}}|W|)^4$. By Hölder duality
against $a^{\|d\|_2^2}$,
$J^{(m)}(|W|) \le B_r(G)^{1/r} Z_s^{s m}$ ($Z_s = \sum_{d \in \mathbb{Z}} a^{d^2/s}$),
giving

$$
c_{12, r} \ge \frac{w}{\theta} \, \frac{\log_2 J_* - s \log_2 Z_s}{2 - s}.
$$

Because $s \log_2 Z_s$ is convex in $s$, checking endpoints of four
overlapping rational witnesses covering $s \in [0, 1]$ (`a = 97/100, 89/100, 83/100, 45/100`)
certifies $c_{12, r} > 806516/10^6 > 25/31$ (`evidence/main.py`). For larger
even $h > 12$, conditioning on the extra digits and restricting to a translate
of the 13-point cube with at least the original mean weight only lowers the
correlation energy, giving $c_{h, r} > 806516/10^6$ for all even $h \ge 12$.

## Proof of Clause (c): Explicit $311/194$ and asymptotic $3503/2159, 237804/118745$

### Part (c1): Zero-import explicit fourth-moment radius $311/194$

Set $M = T/u \le u^{117/194}$ ($1 + 117/194 = 311/194$),
$r < \lceil M^2 / u \rceil \le M^{40/117}$, and outer Weyl shift
$j \le Q = \lfloor M^{40/117} \rfloor$, giving shifted phase $T'\phi(x/M)$
with $T' = u r j / (M \ln 2) \le 2 M^{157/117}$. Up to $T' \le M^{67/50}$, the
standard explicit saddle bound already gives normalized cost $\ll M^{-40/117}$.
For $M^{67/50} < T' \le 2 M^{157/117}$, set $N = T'/M$,
$\tau = \log_N T' \in [39/10, 4]$, and $c = (11 - 2\tau)/84$. Applying the
first explicit saddle transform (giving $\psi(v)$ within $2^{-190}$ of
$-2\sqrt{v}$ on disks of radius $2^{-14}$) and three Weyl shifts of lengths
$\lfloor N^{2 c} \rfloor, \lfloor N^{4 c} \rfloor, \lfloor N^{8 c} \rfloor$
yields innermost phase $X \Phi$ ($X \in [N^{9/10}, N^{3/2}]$) with $\Phi$
within $1\%$ of $-3 v^{-5/2}/4$ through derivative $4$ (unperturbed
Legendre-dual ratio $11/9$). Combining the 2nd-derivative test for
$X \le N^{4/3}$ with a second explicit unit-trapezoid saddle transform plus
two Weyl shifts for $X \ge N^{4/3}$ gives normalized bound $\le N^{-8 c}$,
and undoing the three shifts gives $2^{76}(T')^{11/28} M^{-73/84} \ll M^{-40/117}$,
yielding $|C_r|^2 \le 2^{182} u$ and proving $d_2^{\mathrm{fin}} \ge 311/194$
with allowance $2^{1000}(1 + H)^{15}$ for $H \ge 2^{23}$, which propagates to
$d_3^{\mathrm{fin}} \dots d_6^{\mathrm{fin}}$.

### Part (c2): Asymptotic $d_2 \ge 3503/2159$ and $d_3 \ge 237804/118745$

In the second van der Corput transform (Huxley 1996 Lemma 5.5.3 / Vandehey
2014 *Q. J. Math.* 65, Thm 1.1), cover $\sigma = \log_M u \in [2159/1344, 169/105]$
on dyadic blocks $R \asymp M^{2 - \sigma - \rho}$, $L = u R / M \asymp M^{1 - \rho}$,
saddle weight $M^{\rho/2}$, and $\lambda \asymp M^{-1 + 2\rho}$. For
$\rho \ge 1/32$, Robert–Sargos (2003, *Acta Arith.* 106.1, Thm 1) gives
$\ll_\varepsilon u^\varepsilon M^{51/64}$. For $0 \le \rho \le 1/32$,
Robert–Sargos (2003, Lemma 4, eqs. (2.5), (2.7), (2.11), (2.12)) with
$Q_{\mathrm{RS}} \asymp M^{3/16}, R_{\mathrm{RS}} \asymp M^{7/32}, N_{\mathrm{RS}} \asymp M^{3/10}$
and inner Theorem 1 on each range $M^v$ ($0 \le v \le 7/32$) satisfies all
affine box inequalities at all 8 vertices (`evidence/main.py`), giving
$\ll_\varepsilon u^\varepsilon M^{51/64}$. Combining with Bourgain (2017,
*JAMS* 30, Thm 6: $M^{17/21} u^\varepsilon$) gives
$M^{2159/1344} u^\varepsilon \le u^{1 + \varepsilon}$, hence
$d_2 \ge 1 + 1344/2159 = 3503/2159$, and Bourgain (2017, Thm 4, eq. (3.19))
gives $d_3 \ge 42(d_2 + 1)/55 = 237804/118745$.

## Proof of Clause (d): `2^{16,777,216}` CF cylinder and all-period $S > 2.68179$

1. **(d1):** Exact half-GCD + unit-determinant certification of $\log_2 3$
   verifies all `9,797,952` partial quotients up to denominator bit length
   `16,777,276` with max partial quotient `11,043,979`, forcing
   $z < 2^{23} u^2$ for $2 \le u \le 2^{16,777,216}$.
2. **(d2) & (d3):** Above $H_0 = 2^{24}$ at $S_0 = 2.68179$, `L13505(b)`
   gives $e_q < 79/10^6$. On $[1 - p, w]$, take the 10-step primary window
   `1010110101` (6 weights `(19683, 17496, 15552, 20736, 18432, 16384)`, 64
   distinct symmetric sums), paired with disjoint 5-step secondary
   $[1/64, 9/128]$ (weights `(81, 72, 64)`) and 3-step secondary
   $[11/128, 21/128]$ (weights `(9, 8)`), with all lag separations $> 1/1000$.
   Discrete Fourier supporting-plane certification on $\mathbb{Z}/2^{22}\mathbb{Z}$
   yields primary gains $> 54417/10^5$ ($h = 20$) and $> 59306/10^5$ ($h = 21$),
   plus exact polynomial supporting planes for the 5-step (`> 5592/10^6`,
   `7936/10^6`) and 3-step (`> 1895/10^6`, `2688/10^6`) windows. Combining
   orders `1, 14, 20, 21` with Clause (c1) certifies
   $\lfloor 10^6 y_{\mathrm{lower}} \rfloor = 5170785 > 31/6 + 53/2^{24}$
   (contradicting `L13505(b)`, and `5170795` at $H_0 = 2^{23}$ with `109/68`
   and $S_0 = 2.68170$). The conditional $S = 2.70$ seed (`2.9381`) and
   8-unit scalar barrier follow by the same bootstrap.
