---
name: theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_proof
desc: |
  Complete proof of L13727: 3-variable additive separation and
  qualitative Subspace Theorem giving H1 occupation O_orbit(X^0.588),
  zero-import strip-collision occupation O_orbit(X^0.6772), short-hop
  coalescing (< 1.488) and two-run/15-colored (< 0.794, < 1) critical
  10/7 crossings via Evertse-Ferretti Thm 3.1, zero-import multi-plateau
  Hankel Pade and changing-intercept pure-ramp exclusions, and
  qualitative-Subspace exclusion of all unbounded k-regular valuation
  tapes at slope 10/7.
tags: []
sources: []
created: 2026-12-08T15:15:00Z
updated: 2026-12-08T15:15:00Z
---

# theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_proof

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_index|..]]

***

## Proof of (a): two-sided `H1` occupation `0.588` and elementary `0.6772`

### Part (i): `O_orbit(X^(147/250))` via 3-variable additive separation

Splitting the incoming stretch $t$ into $(t_1, v_1)$ and maximizing
suffix $(t_2, v_2)$ yields incoming carry saving
$s_1 = d - (\alpha v_2 - 1) t_2 - \sigma w f \ge 0$ and outgoing
stretch saving $s_2 = 2 u / 3 - \sigma j \ge 0$. For three successive
binned differences obeying $3^{e_1} q - 2^{k_1} v = c_1$ and
$3^{e_2} v - 2^{k_2} w = c_2$ ($|c_i| \le 2^{k_i - S_i L + o(L)}$,
$q, v, w \ne 0$), set $X := 3^{e_1 + e_2} q$,
$Y := 2^{k_1} 3^{e_2} v$, and $Z' := 2^{k_1 + k_2} w$. Applying the
qualitative finite-place Subspace Theorem at $S = \{2, 3, \infty\}$
([[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005)]])
to coordinate forms at $2, 3$ and unimodular forms
$(X, X - Y, Y - Z')$ at $\infty$ gives 3-place product
$\le |q| 2^{-(S_1 + S_2) L + o(L)}$. Any violation forces a fixed
rational hyperplane $a(X - Y) + b(Y - Z') = 0$; $a b \ne 0$ forces
$2^{k_1 - O(1)} \mid c_1 \implies c_1 = c_2 = 0$, and in either
$c_i = 0$ case 2D separation yields $|q| \ge 2^{(S_1 + S_2) L - o(L)}$.

Conditioning on the incoming ternary history and complete $A$-hop word
(entropy $\le 3 A / 5$) gives additive savings $S_1 = s_1 + A$,
$S_2 = s_2$ and two CRT exponents $J_1 = D [W]_+$ and
$J_2 = 3 A / 5 + D [W - A - 2 u / 3 + \sigma j]_+$ where
$W = 1 + (1/3 - \alpha v_1) t_1 - 2 t_2 / 3 + (\sigma w - 2/3) f$.
Exact rational LP duality on $(I, J_1, J_2, F)$ with slack
$\eta(B - A - u)$ certifies dual rows `(292, 326, 247, 135)/1000`,
$\eta = 69/800 \to 11759/20000 = 0.58795$ ($P = 29/50$) and
`(160, 0, 504, 336)/1000`, $\eta = 235/1000 \to 13183/25000 = 0.52732$
($P = 0$), with every variable coefficient strictly negative and
nonpositive-$J_2$ split `< 147/250`, proving
$\#\{s : x_s \le X\} = O_{\mathrm{orbit}}(X^{147/250})$.

### Part (ii): zero-import strip-collision occupation `O_orbit(X^(1693/2500))`

In a binned affine map $m' = \lambda m + c$
($0 \le c \le \delta \le 2^{-s L + o(L)}$, $m \le M$), either there
are $O(1 + M\delta)$ points (giving exponent $[B - s]_+$, which
combines with $I, F$ at weights $(722, 184, 94)/1000$, $\eta = 151/1000$
to beat $2/3$) or all points lie on a single primitive line
$(q k, p k)$ ($p, q$ odd coprime, $g = (\log_2 q)/L \ge B - N - o(1)$).
Since $q$ is odd, the first $(B - g) L$ parity bits determine $k$,
freeing $\ge [C + u - N]_+$ bits; combining with $N$ at
$b = 3/10, \tau = 7/25$ and mixing with $I$ at weight $233/500$ gives
$< 1693/2500$.

---

## Proof of (b): critical `10/7` crossing bounds via Evertse–Ferretti (2013)

Put $v := 7\alpha / 10 - 1 = 0.109473750504...$ and
$f(z) := \ln(1 + z) + z\ln(1 + 1/z)$.

### Part (i): short-hop coalescing (`< 186/125 = 1.488`)

On a window crossing $[U, R U]$ (span $N$, $\le k$ hops), native
coordinates $3^{q_0} m_0$ and $2^{p_{i - 1}} 3^{q_i} A_i$ satisfy
prefix sum $2^{p_i} 3^{q_i} m_i$. Coalescing consecutive coordinates
by addition preserves every retained prefix sum. Retaining every native
hop $> \xi N / k$ ($h k$ retained blocks) loses at most
$\frac{2\alpha}{5}\frac{m_j \xi}{k}$ in the ternary row while keeping
the real row intact and lowering monotone clock span to $\le 1 - h\xi$.
Applying claims-checked **Evertse–Ferretti (2013, Theorem 3.1)**
([[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|library card]])
yields

$$\mathcal{C} \;\le\; \ln R \max_{0 \le h \le 1}\left\{\mathscr{H}(h) + h\left[\ln 4 + f\!\left(\frac{k_0(1 - \xi h)}{2/5 - v/(R - 1) - (2\alpha/5)\xi(1 - h)}\right)\right]\right\} \;<\; \frac{186}{125}$$

at $R = 671/500, \xi = 1/8$ (and `< 3/2` at $p = 1/28 + 10^{-8}$,
$R = 67/50, \xi = 11/100$; slope-alone `< 4899/1000`; universal
`< 133/5`).

### Part (ii): two-run (`< 0.794`) and `d`-colored monotone (`< 0.336`, `< 1`)

- **Two-run hops $2^{[q_i]} 1^{[h_i]}$:** Evolving $(y - 1)/2$ on
  $2$-runs and $(y + 1)/2$ on $1$-runs makes unit switch carries spend
  zero proportional surplus (total surplus $1 - v / (R - 1) - o(1)$),
  giving $\mathcal{C} \le \ln R [\ln 16 + f(\frac{3/5 + 11\alpha/10}{1 - v/(R - 1)})] < 0.794$
  at $R = 1127/1000$.
- **$d$-colored nondecreasing hops:** Recording the $d$ colors
  ($\ln d$ per coordinate) and bracketing monotone increments on
  $n^{1/8}$-blocks rounded on mesh $n^{-3}$ eliminates clock-rounding
  entropy completely, yielding $\mathcal{C} \le \ln(4 d)\ln(1 + 5 v / 2)$
  (`< 0.336` for $d = 1$, `< 1` for $d \le 15$). On
  $k_i = \lfloor \exp(i / (2\ln(i + 2))) \rfloor$ ($d = 1$),
  $\mathcal{C} \ge 1/2 > 0.336$, excluding this sequence from $\mathbb{Z}_{> 0}$.

---

## Proof of (c): zero-import multi-plateau Hankel Padé and changing-intercept ramps

### Part (i): multi-plateau Hankel Padé

Put $\eta := 3/4$, $q := 2^{10}/3^7$, $t := (4/3)^3$,
$h_i := H_{J + i} - H_J$, $T_i := \sum_{\ell < i} h_\ell$,
$D := \frac{3}{2}\eta^{H_J} q^J$, and $E := \eta^{H_J} t^J$.
Reversing across all plateaus yields one unified series
$c_i = 2 b D^i q^{\binom{i}{2}} \eta^{T_i}(1 - E t^i \eta^{h_i})$
with strictly convex $2$-adic valuations
$\Delta^2 V_i = 10 - 2(h_{i + 1} - h_i) \ge 8$. Forming the
$n \times (n + 1)$ Hankel matrix $A_{i j} = c_{n + i - j}$ and taking
signed maximal cofactors $Q_j$, strict convexity forces the
order-preserving permutation to uniquely minimize valuation in every
minor and bordered determinant, giving exact normalized residual
valuation $1 + 2 n\, v_2(D) + 15 n(n - 1) - 2(n + 1) T_n$ even across
arbitrarily many plateau jumps. Comparing $20 J n + o(J^{3/2})$
against $(7\alpha + 6) J n + (7\alpha / 6) n^3 + o(J^{3/2})$ proves
$\log_2(1 + y_J) \ge [(14 - 7\alpha) g - (7\alpha / 6) g^3 + o(1)] J^{3/2}$.
Exact cylinder inversion modulo $2^{126077}$ on the first 160 hops of
$H_i = \lfloor \sqrt{i} \rfloor$ excludes every positive head
$\le 2^{126075}$ for all $b \in \{1, -1, 5\}$.

### Part (ii): changing-intercept pure-ramp exclusion

Pairing hops $(2 l, 2 l + 1)$ on dyadic epochs $I \le l < 2 I$ yields
a 4-species $q$-series ($q = 2^{40} / 3^{28}$) whose $4 n$-degree Padé
approximant ($n = \lfloor I / 5 \rfloor$) has exact valuation
$1420 n^2 + o(n^2)$ against cleared bit size
$(1190\alpha - 500) n^2 + o(n^2)$, contradicting $2^{1920} > 3^{1190}$.

---

## Proof of (d): exclusion of all unbounded $k$-regular valuation tapes at slope `10/7`

Choose a $\mathbb{Q}$-basis $g_1, \dots, g_d$ of the $k$-kernel of
$(e_j)$ from actual decimations. Each $g_i$ is positive with bounded
Cesàro mean (since $S_j = O(j)$), so by Markov's inequality there are
only $d_N = o(N)$ distinct tuples $(g_1(j), \dots, g_d(j))$ among
$0 \le j < N$. Fix $N$ with $\alpha d_N < \frac{10}{7} N$. For
$t = k^a$, each aligned length-$t$ block is determined by that tuple
at $j$, tiling the length-$N t$ prefix into $N$ ordered blocks from
at most $d_N$ types even when $(e_j)$ is unbounded. Normalizing by
$z = (2^{10}/3^7)^{\lfloor t / 7 \rfloor}$, passing to a diagonal
subsequence with sequence field $K$ and $K(z)$-basis $b_j$, and
pivoting over $T_m \subset T_{m + 1}$ ($\dim T_m / \dim T_{m + 1} > 1 - \varepsilon$)
bounds the 3-place product per box point by
$\alpha d_N t - (1 - \varepsilon) S_{N t} + o(t) < 0$ in fixed
dimension, contradicting diagonal independence via the qualitative
finite-place Subspace Theorem
([[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005)]]).
$\blacksquare$
