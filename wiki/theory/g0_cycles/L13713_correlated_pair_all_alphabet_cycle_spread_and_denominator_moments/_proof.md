---
name: theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof
desc: |
  Proof of L13713: elementary block Holder inequality for signed
  autocorrelations, arbitrary-gcd first-count lower bound y_0, scalar
  restriction from Carbery-Li-Pang-Yung (2026) Thm 6.1, correlated {0, 3, 4, 7}
  integer-projection spread bounds (2.8464 / 2.8419), Gaussian PSD
  arbitrary-kernel obstruction (> 0.806516), explicit 311/194 fourth-moment
  saddle-Weyl bound, Robert-Sargos + Huxley-Vandehey + Bourgain asymptotic
  d_2/d_3 bounds, and all-period 2.68179 bootstrap.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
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

Write $\theta = \log_2 3$, $p = \theta - 1$, $w = \log_2(S_0/2)$, and
$a/u = n/K$ in lowest terms (allowing arbitrary $\gcd(n, K) \ge 1$). Along a
hypothetical sequence of primitive cycles with $S \le S_0 < 4$, $K \to \infty$,
and $q \le K^{1/100000}$, pass to limiting exponents $y = \log_u z$ and
$e_q = \log_u q$. Distinct odd numerators in $[q z, S_0 q z]$ give
$K \le 3 q z$, so $q \le K^{1/100000}$ implies
$y + e_q \le \alpha y$ with $\alpha = 100000/99999$ (and $e_q \le y / 99999$).

### Step 1: Independent arbitrary-$\gcd$ first-count lower bound $y \ge y_0$

Double each odd cycle state $x < 2 z$ so every normalized point lies in
$[2 z, 4 z)$. Over $k = \lceil\log_3(8 q z)\rceil$ steps, the normalized phase
tracks rotation by $\theta$ with cumulative drift error $O(k / z)$. Partitioning
starting phases into $k$ equal bins, uniform irrational-rotation
equidistribution gives at most $w k + o(k)$ visits to the enlarged free-toll
interval and $o(k)$ ambiguous-floor steps per cell. Each toll schedule fixes
the ending numerator modulo $3^k$ inside an interval of length $< 3^k$, and its
odd part determines the ending state. Hence $u \le K \le k\, 2^{w k + o(k)}$,
which together with $k \le \log_3(8 q z) + 1$ and $y + e_q \le \alpha y$ yields
the independent limiting lower bound

$$
y \ge y_0 := \frac{\theta}{\alpha w} = \frac{99999}{100000}\,\frac{\log 3}{\log(S_0 / 2)}.
$$

### Step 2: Admissible scalar moment radii $d_6 \ge 3, d_{10} \ge 4$ from CLPY (2026)

For $k \in \{3, 4\}$, consider the $C^{k + 1}$ curve
$\Gamma(x) = (x, x^2, \dots, x^{k - 1}, 2^x) \in \mathbb{R}^k$ on a compact
interval extending $[0, 1]$. Expanding along the last column gives the
Wronskian $\det(\Gamma', \dots, \Gamma^{(k)}) = (\prod_{r = 1}^{k - 1} r!)(\ln 2)^k 2^x$,
bounded away from zero uniformly in $x$. Set $N = 2^{\lceil\log_2 u\rceil}$,
$\delta = N^{-1}$, $R = N^k$. Assigning each $j/u$ ($0 \le j < u$) to its
nearest $\delta$-grid point places $\Gamma(j/u)$ in the interior of its
derivative-frame box with a uniform margin $c_k / R$ for large $u$. Multiplying
by a dilated band-limited Schwartz bump $\phi(X / R)$ and applying the
well-curved $\ell^2$ decoupling inequality of Carbery–Li–Pang–Yung (2026,
*J. Geom. Anal.* 36, art. 48, Thm 6.1, eq. (33)) at the critical exponent
$p = 2 h = k(k + 1)$ ($h = 6$ for $k = 3$; $h = 10$ for $k = 4$) yields, after
averaging the $k - 1$ auxiliary coordinates over their exact periods
$u, u^2, \dots, u^{k - 1} \mid u^k$,

$$
\int_{-u^k}^{u^k}\int_{\mathbb{T}^{k - 1}} |F(\alpha, t)|^{2 h}\, d\alpha\, dt
\ll_{k, \varepsilon} u^{k - h + \varepsilon},
\qquad F(\alpha, t) := \frac{1}{u}\sum_{j = 0}^{u - 1}
e\!\left(\sum_{r = 1}^{k - 1} \alpha_r j^r + t 2^{j/u}\right).
$$

For each fixed $t$, the Fourier support of $F(\alpha, t)^h$ as a function of
$\alpha \in \mathbb{T}^{k - 1}$ consists of integer power sums of $h$ ranks,
numbering at most $\prod_{r = 1}^{k - 1}(1 + h u^r) \ll_h u^D$ with
$D = k(k - 1)/2$. Cauchy–Schwarz and Parseval give
$|F(0, t)|^{2 h} \ll_h u^D \int_{\mathbb{T}^{k - 1}} |F(\alpha, t)|^{2 h}\, d\alpha$.
Since $D + k - h = \frac{k(k - 1)}{2} + k - \frac{k(k + 1)}{2} = 0$, integrating
over $t \in [-u^k, u^k]$ gives $\int_{-u^k}^{u^k} |P(t)|^{2 h}\, dt \ll_{k, \varepsilon} u^\varepsilon$,
establishing the admissible radii $d_6 \ge 3$ and $d_{10} \ge 4$.

### Step 3: Correlated $\{0, 3, 4, 7\}$ integer-projection transfer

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
$\min(d_h, y - 1) \le r_h y$ ($r_h = c_h + 1/99999$, with admissible
$d_6 \ge 3, d_{10} \ge 4$), where

$$
c_h = \frac{4}{3 B \theta} \int_0^1 \left\{\frac{1}{4}\log_2 B_2(G_B(x)) + \sum_{\text{symbols in block}} \log_2\frac{n_f}{b^2}\right\} dx.
$$

Clamping the carry transition $c \mapsto (2^m c + \delta)/3^t$ at radius
$R = 11$ (a rigorous majorant because the completion weight is a Fourier
coefficient of a nonnegative fourth-power product, maximized at $0$) with
symmetric pair laws $v = 267140/10^6$ ($h = 6$) and $311539/10^6$ ($h = 10$)
on $\{0, 3, 4, 7\}$ certifies at $B = 2048$ (`evidence/main.py --all-heavy`):

- At $S_0 = 2.8464$: $\lfloor 10^9 r_6 \rfloor = 667253620$ and
  $\lfloor 10^9 r_{10} \rfloor = 777576802$, satisfying
  $(1 - r_6) y_0 > 1.0358 > 1$ (forcing $y - 1 > r_6 y \implies y \ge 3 / r_6$),
  $r_{10} + r_6 / 3 < 1$ (forcing $y - 1 > r_{10} y \implies y \ge 4 / r_{10}$),
  and $4 / r_{10} > 5.1163051$, contradicting
  [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]
  and proving (a1);
- At $S_0 = 2.8419$: $\lfloor 10^9 r_6 \rfloor = 664273579$ and
  $\lfloor 10^9 r_{10} \rfloor = 774178316$, satisfying
  $(1 - r_6) y_0 > 1.0498 > 1$, $r_{10} + r_6 / 3 < 1$, and
  $4 / r_{10} > 31/6$, contradicting
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
  and proving (a2).

## Proof of Clause (b): Zero-import arbitrary-kernel obstruction at $h \ge 12$

Put $s = 1 - 1/r \in [0, 1)$ and $P_i = 2^{-12}\binom{12}{i}$ ($0 \le i \le 12$).
Testing the uniform row law bounds any universal mass guarantee on uncompressed
digit vectors by $\mathbb{E}_{P^{\otimes m}}|W|$, and replacing $W$ by $|W|$
preserves $W^2$. For $0 < a < 1$, $K_{i j} = a^{(i - j)^2}$ is positive
semidefinite with positive entries, so $J(V) := \sum_{i, j} K_{i j} V_i^2 V_j^2$
is convex on $V \ge 0$. Supporting-plane convexity at $\lambda v$ maximized over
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
$r \le \lceil M^2 / u \rceil - 1 < M^2 / u \le M^{40/117}$, and outer Weyl
shift $j \le Q = \lfloor M^{40/117} \rfloor$, giving shifted phase
$T'\phi(x/M)$ with $T' = u r j / (M \ln 2) \le 2 M^{157/117}$.

- For $T' \le M^{5/4}$, the explicit normalized saddle bound is
  $2^{20}(M^{-3/8} + (T')^{-1/2})$. While $(T')^{-1/2}$ exceeds $M^{-40/117}$
  at $r = j = 1$, averaging $(T')^{-1/2} = (u r j / (M \ln 2))^{-1/2}$ over
  $1 \le j \le Q$ costs at most $4 M^{-1/2} \ll M^{-40/117}$ since
  $u / M \ge M^{77/117}$.
- For $M^{5/4} < T' \le M^{67/50}$, the two explicit bounds
  $(T')^{11/30} M^{-5/6}$ and $(T')^{61/120} M^{-25/24}$ both have exponents
  strictly below $-40/117$ at $T' = M^{67/50}$.
- For $M^{67/50} < T' \le 2 M^{157/117}$, set $N = T'/M$,
  $\tau = \log_N T' \in [39/10, 4]$, and $c = (11 - 2\tau)/84$. Applying the
  first explicit saddle transform (giving $\psi(v)$ within $2^{-190}$ of
  $-2\sqrt{v}$ on disks of radius $2^{-14}$) and three Weyl shifts of lengths
  $\lfloor N^{2 c} \rfloor, \lfloor N^{4 c} \rfloor, \lfloor N^{8 c} \rfloor$
  yields innermost phase $X \Phi$ ($X \in [N^{9/10}, N^{3/2}]$) with $\Phi$
  within $1\%$ of $-3 v^{-5/2}/4$ through derivative $4$ (unperturbed
  Legendre-dual ratio $11/9$, giving $2^{-24} < |\Phi''| < 2^{27}$,
  $|\Phi^{(i)}| < 2^{50}$, $2^{-65} < |(\Phi^*)^{(4)}| < 2^{36}$). For
  $X \le N^{4/3}$, the 2nd-derivative test gives normalized bound
  $\le 2^{65}(X^{2/7} N^{-5/7} + X^{-1/2})$. For $X \ge N^{4/3}$, a second
  explicit unit-trapezoid saddle transform ($Z = X / N$, $\lambda = X / Z^4 \le 1$,
  prefactor $2^{125}$) plus two Weyl shifts of lengths
  $\lfloor\lambda^{-1/7}\rfloor, \lfloor\lambda^{-2/7}\rfloor$ ($|V|/Z \le 2^{200}(\lambda^{1/14} + Z^{-1/4}\lambda^{-1/14})$)
  gives innermost normalized bound $\le 2^{330} N^{-8 c}$. Undoing the three
  shifts (factor $2^9$ per Weyl step on intervals of length $\le 8 N$) gives
  $2^{60} N^{-c}$, making the first saddle at most
  $2^{76}(T')^{11/28} M^{-73/84} \le 2^{77} M^{-40/117}$ (fitting inside the
  uniform $2^{169}$ outer allowance). Undoing the outer shift yields
  $|C_r| \le 2^{91} M^{97/117}$ and $|C_r|^2 \le 2^{182} u$, proving
  $d_2^{\mathrm{fin}} \ge 311/194$ with allowance $2^{1000}(1 + H)^{15}$ for
  $H \ge 2^{23}$. The explicit Weyl/van der Corput propagation recurrence
  (`evidence/main.py`) yields $d_3^{\mathrm{fin}} \ge 19735/10088$,
  $d_4^{\mathrm{fin}} \ge 248231/110968$, $d_5^{\mathrm{fin}} \ge 3010855/1220648$,
  and $d_6^{\mathrm{fin}} \ge 25958577/9765184$.

### Part (c2): Asymptotic $d_2 \ge 3503/2159$ and $d_3 \ge 237804/118745$

Set $A = u / \ln 2$, $M = T / u$, and cover
$\sigma = \log_M u \in [2159/1344, 169/105]$. Conjugating the correlation
gives phase $f_r(x) = A[(x + r)\ln(x + r) - x\ln x]$ on dyadic patches
$x \asymp M$ ($R < r \le 2 R$, $R \asymp M^{2 - \sigma - \rho}$,
$L = u R / M \asymp M^{1 - \rho}$), satisfying
$|f_r''| \asymp u R / M^2$, $|f_r'''| \ll u R / M^3$,
$|f_r''''| \ll u R / M^4$, with constant-sign second derivative. Applying the
stationary-phase transform (Huxley 1996 Lemma 5.5.3 / Vandehey 2014
*Q. J. Math.* 65, Thm 1.1) produces stationary point $x_n = r/(e^{n/A} - 1)$,
monotone saddle amplitude $\sqrt{x_n(x_n + r)/(A r)} = O(\sqrt{M / L}) = O(M^{\rho/2})$,
error $O(\sqrt{M / L} + \log(2 + L))$, and the **common $C^3$ dual phase**

$$
f_r(x_n) - n x_n = A r \ln r + r F(n),
\qquad F(n) := -A \ln\!\bigl(1 - e^{-n/A}\bigr),
$$

independent of $r$, with $|F'''(n)| \asymp A / L^3$. Partial summation reduces
each transformed sum to prefix sums of $e((r/R)(-R F(n)))$ of length $O(L)$
with third-derivative scale $\lambda \asymp R u / L^3 \asymp M^{-1 + 2\rho}$:

- For $\rho \ge 1/32$, Robert–Sargos (2003, *Acta Arith.* 106.1, Thm 1,
  eq. (1.9)) directly bounds the **first absolute mean**
  $R^{-1}\sum_{R < r \le 2 R} |C_r| \ll_\varepsilon u^\varepsilon M^{51/64}$.
- For $0 \le \rho \le 1/32$, Robert–Sargos (2003, Lemma 4, eqs. (2.5), (2.7),
  (2.11), (2.12)) with $Q_{\mathrm{RS}} \asymp M^{3/16}$,
  $R_{\mathrm{RS}} \asymp M^{7/32}$, $N_{\mathrm{RS}} \asymp M^{3/10}$ and
  inner Theorem 1 on each range $M^v$ ($0 \le v \le 7/32$) satisfies all
  affine box inequalities across all 8 vertices (`evidence/main.py`), again
  giving first absolute mean $\ll_\varepsilon u^\varepsilon M^{51/64}$.

Multiplying this first absolute mean by Bourgain's pointwise maximum
$\max_{r < J} |C_r| \ll_\varepsilon u^\varepsilon M^{17/21}$ (Bourgain 2017,
*JAMS* 30, Thm 6; the isolated $r = 1$ shift contributes $\le u$ in the
averaged square and is harmless after dividing by $J$) gives
$J^{-1}\sum_{r < J} |C_r|^2 \ll_\varepsilon u^\varepsilon M^{51/64 + 17/21} = u^\varepsilon M^{2159/1344} \le u^{1 + \varepsilon}$,
yielding $d_2 \ge 1 + 1344/2159 = 3503/2159$. Finally, applying Bourgain (2017,
Thm 4, eq. (3.19)) across the original and dual bands satisfying
$17/42 \le \log M / \log T \le 1/2$ supplies the normalized pointwise line
$13 x / 84 - 1/2$ ($x = \log_u t$), whose pullout condition
$x - d_2 + 2(13 x / 84 - 1/2) \le 0$ proves
$d_3 \ge 42(d_2 + 1)/55 = 237804/118745$.

## Proof of Clause (d): `2^{16,777,216}` CF cylinder and all-period $S > 2.68179$

1. **(d1) CF cylinder:** Exact half-GCD + unit-determinant certification of
   $\log_2 3$ (`evidence/main.py --all-heavy`) verifies all `9,797,952` partial
   quotients up to denominator bit length `16,777,276` with max partial
   quotient `11,043,979`, forcing $z < (11043981 / (3\ln 2)) u^2 < 2^{23} u^2$
   for $2 \le u \le 2^{16,777,216}$.
2. **(d2) Finite-period closure ($u \le 2^{16,777,216}$) and large-period
   bootstrap ($H = \log_2 u \ge 2^{24}$):**
   - If $u = 1$, then $n/K \ge 2$ gives $\prod_{x \in C}(1 + 1/(3 x)) = 2^n / 3^K \ge (4/3)^K \implies z \le 1$;
     then $q^{65535} \le S_0 z < 3$ forces $q = 1, z = 1$ (the fixed point,
     excluded by $K \ge 2$).
   - For $2 \le u \le 2^{16,777,216}$,
     [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
     proves unconditionally that $S \le 3.83525 \implies q > K^{1/65536}$
     (moreover on $2^{23} \le \log_2 u \le 2^{24}$, combining $z < 2^{23} u^2$
     with the first-count inequality at $S_0 = 3.18$ directly closes that
     dyadic shell, verified in `evidence/main.py`).
   - For $H = \log_2 u \ge 2^{24}$ at $S_0 = 2.68179$, $q \le K^{1/65536}$,
     $K \le 3 q z$, and
     [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
     ($z < (2^{53}/3) u^{31/6}$) give $q^{65535} \le 3 z < 2^{53} u^{31/6}$,
     hence
     $$
     e_q = \log_u q \le \frac{31/6 + 53/H}{65535} < \frac{79}{10^6}.
     $$
     On $[1 - p, w]$, take the 10-step primary window `1010110101` (6 weights
     `(19683, 17496, 15552, 20736, 18432, 16384)`, 64 distinct symmetric sums),
     paired with disjoint 5-step secondary $[1/64, 9/128]$ (weights
     `(81, 72, 64)`) and 3-step secondary $[11/128, 21/128]$ (weights `(9, 8)`),
     with all lag separations $> 1/1000$ (live-checked in `evidence/main.py`).
     Discrete Fourier supporting-plane certification on $\mathbb{Z}/2^{22}\mathbb{Z}$
     yields primary gains $> 54417/10^5$ ($h = 20$) and $> 59306/10^5$
     ($h = 21$), plus exact polynomial supporting planes for the 5-step
     (`> 5592/10^6`, `7936/10^6`) and 3-step (`> 1895/10^6`, `2688/10^6`)
     windows. Combining orders `1, 14, 20, 21` with Clause (c1) certifies
     $\lfloor 10^6 y_{\mathrm{lower}} \rfloor = 5170785$, so
     $y_{\mathrm{lower}} \ge 5170785 / 10^6 > 31/6 + 53 / 2^{24}$
     (contradicting `L13505(b)`, and `5170795 / 10^6 > 31/6 + 53 / 2^{23}` at
     $H_0 = 2^{23}$ with `109/68` and $S_0 = 2.68170$, all live-checked in
     `evidence/main.py`).
3. **(d3) Conditional $S = 2.70$ benchmark and zero-import 8-unit scalar barrier:**
   Using the 8-step primary (`(2187, 1944, 1728, 2304, 2048)`) and 3-step
   secondary on $[2/100, 74/1000] \cup [945/10000, 1689/10000]$ (density
   $1284/10000$) at orders `1, 6, 18, 19`, a twelfth-moment seed
   $d_6^{\mathrm{fin}} \ge 29381/10000$ at $H_0 = 2^{24}$ (`29389/10000` at
   $H_0 = 2^{23}$) with allowance $2^{1000}(1 + H)^{15}$ pushes
   $\lfloor 10^6 y_{\mathrm{lower}} \rfloor$ to `5166685` (`5166722` at $2^{23}$),
   exceeding `L13505(b)`'s ceiling $31/6 + 53/H$ (while `L13714(c1)` closes
   $u \le 2^{24}$). Conversely, at $S = 2.70$ and $y = 51/10$, testing the
   explicit 8-unit trial law with pair masses
   $(v, 500 - v, 500 - v, v)/1000$ ($v = 250 + 7\max(h - 3, 0)$) on
   $\{0, 3, 4, 7\}$ and fair singletons shows that all scalar inequalities for
   $1 \le h \le 20$ (including their common-cutoff Hölder envelope against the
   `109/68` recurrence) retain margin $> 1662/100000$ before finite penalties
   (live-checked in `evidence/main.py`).
