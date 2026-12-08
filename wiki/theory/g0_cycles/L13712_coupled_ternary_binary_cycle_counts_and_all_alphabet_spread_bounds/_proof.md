---
name: theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof
desc: |
  Proof of L13712: paired two-path dyadic and ternary fractional transfer
  operators with Corvaja-Zannier (2005) pinning and Wu-Wang (2014) / L13505(b)
  cycle conversion, return-tile Kac frequencies for binary spread-256, depth-8
  unrestricted binary and raw CRT spectral rows, direct forward ternary caps,
  and four zero-import structural obstructions.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T15:11:51Z
---

# theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|..]]

***

## Proof of Clause (a): Paired two-path forward shortcut transfer

On a cycle with odd minimum $z$ and odd maximum $\le R z$, every shortcut
state (odd or even) is $\ge z$ (halving an even state $< z$ would reach an
odd state $< z$), every odd state is $\le R z$, and every even state is
$\le (3 R z + 1)/2$. Starting from odd $x \in (Y/2, Y]$, $z > Y/(2 R)$ makes
$\prod_{i < t,\, y_i\text{ odd}}(1 + \frac{1}{3 y_i}) = 1 + O_R(t / Y)$ for
$t = O(\log Y)$, so for any fixed $R' > R$ there exists $v \in [1, 3)$ with
dynamics $v \mapsto \operatorname{fold}_3(2 v)$ such that permitted odd-count
levels $j_t$ at shortcut time $t$ obey

$$
v 2^t \le 3^{j_t} \le \tfrac{3}{2} R' v 2^t,
\qquad 3^{j_t} \le R' v 2^t \quad (\text{whenever bit } i_t = 1).
$$

### Zero-import paired two-path dyadic transfer

A shortcut word starting with bit $i \in \{0, 1\}$ satisfies
$r = A_i + 2 \cdot 3^{-i} r_{\mathrm{next}}$ ($A_0 = 0, A_1 = -1/3$).
Tracking two starting levels $(u, v)$ (next levels $k = u + i, k' = v + j$)
and their normalized dyadic difference $x = r_v - 3^{v - u} r_u$ gives the
exact recurrence

$$
x_{\mathrm{next}} = 3^j \, \frac{x + 3^{v - u} A_i - A_j}{2}.
$$

At resolution $Q = 2^D$, split $x \bmod Q$ into lifts $x + c Q \bmod 2 Q$
($c \in \{0, 1\}$), keep legal edge pairs with even numerator, and let $M_c$
sum the next-state vector at $((k, k'), x_{\mathrm{next}} \bmod Q)$. Letting
$V_n(u, v, x)$ be the $\ell^h$ norm ($h \ge 1$) of the length-$n$ pair
correlation over shifts reducing to $x \bmod Q$, Minkowski in $\ell^h$ bounds
each fiber norm by $M_c V_{n - 1}$, and summing the two disjoint lift fibers
yields $V_n \le T(V_{n - 1}) := ((M_0 V_{n - 1})^h + (M_1 V_{n - 1})^h)^{1/h}$
for every real $h \ge 1$.

### Separation and pinning via Corvaja–Zannier (2005)

Unrolling a shortcut piece $[a, b)$ with recorded odd count gives integer
carry $C = \sum_{a \le t < b,\, i_t = 1} 2^{t - a} 3^{j_b - j_{t + 1}} \ll_R (b - a) 2^{b - a}$,
contributing $-2^a 3^{-j_b} C \bmod 2^n$ to the starting residue. Between
alternate free pieces of length $\ell$, both $2$-adic and $3$-adic modulus
gaps are $\gg_R 2^{2\ell} \gg_R \ell 2^\ell$, so
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/_index|Corvaja–Zannier (2005)]]
(with places $2$ and $3$ swapped) and fractional-moment pinning
($\kappa = (1 - 1/h)/2$) apply whenever $\log(2^n / Y) > \kappa n l + \delta n$.
If positive phase-cell vectors $w(v)$ satisfy
$\sum_{c = 0}^1 (M_c w(\operatorname{fold}_3(2 v)))^h \le U(v) w(v)^h$ across
all refined successor-cut cells, telescoping along the irrational rotation
gives $F_R(Y) \ll Y^s$ for every

$$
s > d_* := \frac{1}{(h + 1) l L} \int_1^3 \log U(v) \, \frac{dv}{v}.
$$

Exact overflow-guarded integer-matrix + integer $B$-th-root lookup
certification yields:

- $R' = 78901/1000, D = 15, h = 15/2, H_0 = 76$: $\lfloor 10^8 d_* \rfloor = 78180071 < 78180100$;
- $R' = 8871/1000, D = 17, h = 59/16, H_0 = 72$: $\lfloor 10^8 d_* \rfloor = 58632085 < 58632100$;
- $R' = 67001/1000, D = 14, h = 59/8, H_0 = 72$: $\lfloor 10^8 d_* \rfloor = 77404629 < 77404700$;
- $R' = 8501/1000, D = 16, h = 59/16, H_0 = 68$: $\lfloor 10^8 d_* \rfloor = 58004379 < 58004400$.

By [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]],
$z \le u / (3 l (a - u\theta)) \ll_\varepsilon u^{\mu + \varepsilon}$ (or
$O(u^{31/6})$ under
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]). Every
state on a cycle with $H/2 < K \le H$ is $O_{R, \varepsilon}(H^{\mu + \varepsilon})$
while each cycle supplies $> H/2$ distinct odd states, giving
$N_R(H) \ll_\varepsilon H^{\mu s - 1 + \varepsilon}$ (`2.9999324434851` at
$R = 78.9$ and `1.9997971225371` at $R = 8.87$; and $o(H^3), o(H^2)$ at
$R = 67, 8.5$ under `L13505(b)`).

## Proof of Clause (b): Binary spread-256 dual-wall crossing

In backward odd time, $v 3^t \le 2^{E_t} \le R' v 3^t$
($R' = 256000001/10^6$). Setting $z = \operatorname{fold}_2(v 3^t)$, level
indices $0 \le a < \lfloor \log_2(R' z) \rfloor$, baseline advance
$s = \lfloor \log_2(3 z) \rfloor$, next indices $t = a + e - s$,
$u = b + e' - s$ ($e, e' \in \{1, 2\}$), and normalized shift
$X = 2^{-b}(r' - 2^{b - a} r)$ yields from $2^e r = 1 + 3 r_{\mathrm{next}}$
the exact ternary paired recurrence

$$
3 X_{\mathrm{next}} = 2^s X + 2^{-t} - 2^{-u}.
$$

At $Q = 3^9$, splitting $X \bmod Q$ into lifts $X + c Q \bmod 3 Q$ and
applying Minkowski in $\ell^h$ gives the paired ternary transfer. Partitioning
first returns of $z \mapsto \operatorname{fold}_2(3 z)$ to
$I = [6/5, 303/250)$ produces five exact return tiles of lengths
$(53, 147, 147, 147, 94)$. Exact integer certification at $h = 21/8$ certifies
return-tile operator bounds $2^n g / 2^{20}$ with
$g = (459470, 99037, 99482, 99031, 234482)$, giving
$\lfloor 10^8 d_* \rfloor = 44649731 < 44649800$ via Kac tile frequencies
$\sum_{\text{tiles}} (\ln(b/a)/l)\ln(2^n g / 2^{20}) / ((1 + 1/h) L)$ and
ordinary backward ternary pinning via Corvaja–Zannier (2005), proving (b1).
For (b2), pushing forward $k$ steps is injective on binary words and produces
an endpoint $\le 2 R \cdot 3^k$ with $2 k$ backward steps in the strip,
exceeding the required stopping length $\lceil (1 + \delta)\ln Y / ((1 - \kappa) L) \rceil$.

## Proof of Clauses (c), (d), and (e): Unrestricted binary, raw CRT, and forward caps

1. **Clause (c) (unrestricted binary cycles below $H^{1.90}$):** At
   $h = 11/4$ ($\kappa = 7/22$) and tilts $t_1 = 29/25, t_2 = 9/7$
   ($t_2 \ge t_1 2^{s \kappa}$), exact depth-8 integer certification certifies
   $\Lambda_1 = \frac{23717}{10000}(\frac{9987253}{10^7})^{4/11}$ and
   $\Lambda_2 = \frac{26752}{10000}(\frac{9993409}{10^7})^{4/11}$, giving
   charges `0.460249230021...` and `0.460424423944... < s = 920849/2000000`.
   Backward stopping, partial summation against Wu–Wang (2014) (or `L13505(b)`),
   and period balancing yield $F_q^{\mathrm{bin}}(Y) \ll q Y^s$,
   $\sum_{K \le H} N_{K, Q}^{\mathrm{bin}} \ll_\varepsilon Q^2 H^{s A + \varepsilon} = Q^2 H^{1.89524771751495 + \varepsilon}$
   (and $Q^2 H^{920849/480000}$ under `L13505(b)`), and
   $D_{\mathrm{bin}}(H) \ll_\varepsilon H^{s A / (1 + s A + s) + \varepsilon} = H^{37904954350299/67113444350299 + \varepsilon}$.
2. **Clause (d) (sub-$1/2$ raw canonical CRT and $3^{k/36}$-spread crossing):**
   For (d1), real-order log-convexity of $U_h$ in log-tilt combined with four
   certified binary spectral rows ($10^4 \Lambda$: past low $(14/5, 1, d = 8) \to 20181$;
   past high $(14/5, 17/15, 6) \to 23145$; future low $(8/3, 36/53, 8) \to 14749$;
   future high $(8/3, 10/13, 6) \to 16227$) and log-linear interpolation at
   $r = 1470717/10^6$ ($1/r \in (36/53, 10/13)$) gives $J < 0$ and
   $P/L = 0.4984465042714... < 0.498447 < 1/2$, while the failure branch stays
   $< 0.49752$. For (d2), pushing forward $k$ steps to $y \le Y = 2 \cdot 3^k R_k$
   ($R_k = 3^{k/36}$) satisfies $2(1 - \kappa \ln 4 / L) > 1 + 1/36$, so
   Clause (c)'s backward stop finishes within $2 k$ steps with stop weight
   $\gg Y^{-s} R_k^{-\log_2(29/25)} e^{-s\delta n}$, giving exponent
   $s + (s + \log_2(29/25))/36 = 0.479161980704... < 0.479162 < 12/25$.
3. **Clause (e) (direct forward shortcut ternary caps):** Exact depth-6
   spectral certificates for cap 3 ($h = 15/4$, $r = 24/49, 29/48$,
   $10^8\Lambda = 135352599, 173523575$), cap 4 ($h = 3$,
   $r = 391/1000, 483/1000$, $10^6\Lambda = 1256319, 1610002$), cap 5 ($h = 2$,
   $r = 73/200, 43/100$, $10^6\Lambda = 1424675, 1727510$), and unrestricted
   alphabet ($h = 2$, $r = 7/20, 4121/10000$, normalized $(1 - r) r^{e - 1}$
   32-term doubling plus tail bound, $10^8\Lambda = 58315259, 57824000$)
   satisfy both pressure inequalities and the bad-piece freezing inequality
   $-s(1 - \kappa) L - \frac{99}{200} L + \max_{t \in \{r_1, \sqrt{2} r_2\}}(\ln Z_E(t) - p \ln t) < 0$
   for caps $4, 5, \infty$.

## Proof of Clause (f): Four zero-import structural obstructions

1. **(f1) Multi-list Young floors:** Applying Young's convolution inequality
   with $p_m = m/(m - 1)$ and $\|c\|_{p_m} \le \|c\|_1^{1 - 2/m} \|c\|_2^{2/m}$
   to $m \ge 2$ equal homogeneous lists of dimension $d$ yields diagonal/Jensen
   minimax $\inf_{R > 1} \max(d R (m - 1)/m, d R - R + 1) = d(m - 1)/(m - d)$,
   which is strictly increasing in $m \ge 2$ (and similarly
   $(l/L)(m - 1)/(m - \ln\varphi / l)$ on raw CRT).
2. **(f2) Failure of scalar fractional strip continuation at $h = 3/2$:** On
   $\mathbb{Z}/3$, direct enumeration of $f = (4, 1, 1)$ and $g = (0, 3, 3)$
   gives self-correlations $(18, 9, 9)$ for both, while their cross-correlation
   is $(6, 15, 15)$ with $6\sqrt{6} + 30\sqrt{15} = 130.886... > 130.367... = 18\sqrt{18} + 54$.
   Lifting $F(1 + 3 t) = f(t), F(2 + 3 t) = g(t), F(3 t) = 0$ on
   $\mathbb{Z}/9$ therefore violates $B_{3/2}(F) \le (2^{3/2} + 2) B_{3/2}(f)$.
3. **(f3) Depth-independent binary two-tilt floor:** Mixing the low-branch
   Jensen bound at Bernoulli type $a = 539/1000$ and high-branch diagonal
   bound at $b = (p - v a)/(1 - v)$ ($v = s_0 / (1 - (p - a) s_0 l / L)$)
   shows strictly positive excess at $s_0 = 901191/2000000 = 0.4505955$ at
   every depth.
4. **(f4) Cap-3 homogeneous floor:** Optimizing $\sum_{e = 1}^3 r^{e - 1}$ at
   mean valuation $\theta = p + 1$ solves $(2 - p) r^2 + (1 - p) r - p = 0$,
   giving $d_3 = (\ln(1 + r + r^2) - p \ln r)/L$ and
   $d_3 / (2 - d_3) = 0.783005081433... > 4/\mu = 0.781815538767...$.
