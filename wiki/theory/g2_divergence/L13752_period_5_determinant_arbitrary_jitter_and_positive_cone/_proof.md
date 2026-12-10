---
name: theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_proof
desc: |
  Complete zero-import proof of L13752: three-function coprime-to-6
  cyclotomic divisor C_(n,r), period-5 two-sided exclusion with formal
  ternary history (kappa_5 > 1/5) and period-6 barrier, 15,963-bit floor 49
  and 4-cut quadratic forms, rung invariance and mod-11 half-rung
  counterexample, shifted 6-col Pade obstruction, arbitrary-jitter c_B d^(3/2)
  bound and aperiodic pd exclusion, periodic affine theorem, exact
  positive-cone threshold, and golden phase-0 bounds.
tags: []
sources: []
created: 2026-12-10T01:25:00Z
updated: 2026-12-10T01:25:00Z
---

# theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_proof

[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|..]]

***

This proof is wholly self-contained and zero-import (`depends_on: []`,
`sources: []`). Throughout, bit `1` acts on integer numerators with positive odd
denominator $q$ by $X \mapsto (3 X + q)/2$ and bit `0` by $X \mapsto X/2$;
source height is $H = \max(|u|, |q|)$ with starting stage $t = 4$, $u = X_4$.
Set $b := 27/16$, $r_b := 16/27 = b^{-1}$, $c := 3/2$, $h := 8/3$,
$\alpha := \log_2 b = 0.754887502163468...$,
$\beta := \log_2 27 = 4 + \alpha = 4.754887502163468...$, and
$A := 1 + \beta/4 = 2.188721875540867...$. From $2^3 \cdot 16^4 = 524{,}288 < 531{,}441 = 27^4$
and $27^{25} < 2^{19} \cdot 16^{25}$ we obtain the exact rational enclosure
$3/4 < \alpha < 19/25$.

### Stage law on $W_e = 10(110)^e 1^e 0$

Let $e \ge 1$ and $Y_t := X_t + 7 q$. Applying the opening `10` sends $X_t$ to
$R_0 = (3 X_t + q)/4$, so $R_0 + 5 q = \frac{3}{4}(X_t + 7 q) = \frac{3}{4} Y_t$.
Each `110` sends $R \mapsto (9 R + 5 q)/8$, so $R + 5 q \mapsto \frac{9}{8}(R + 5 q)$;
after $k$ ladder rungs ($0 \le k \le e$),

$$
R_k + 5 q = \frac{3}{4}\left(\frac{9}{8}\right)^k Y_t.
$$

At the end of the ladder, $O_0 := R_e$ satisfies
$O_0 + q = R_e + 5 q - 4 q = \frac{3}{4}(9/8)^e Y_t - 4 q$. Each `1` sends
$O \mapsto (3 O + q)/2$, hence $O + q \mapsto \frac{3}{2}(O + q)$; after $j$
odd steps ($0 \le j \le e$),

$$
O_j + q = c^j\left[\frac{3}{4}\left(\frac{9}{8}\right)^e Y_t - 4 q\right].
$$

The closing `0` gives $X_{t+1} = O_e / 2 = \frac{3}{8}(27/16)^e Y_t - (2 c^e + \frac{1}{2}) q$.
Adding $7 q$ yields the centered stage law (1):

$$
Y_{t+1} = h^{-1} b^{e_t} Y_t + \left(\frac{13}{2} - 2 c^{e_t}\right) q. \tag{1}
$$

In unshifted coordinates, clearing $2^{4 e + 3}$ gives
$2^{4 e + 3} X_{t+1} = 3^{3 e + 1} X_t + I_e q$ with
$I_e = 7 \cdot 3^{3 e + 1} - 2^{3 e + 4} 3^e - 2^{4 e + 2}$. Reducing mod $2$
and mod $3$ gives $I_e \equiv 1 \pmod 2$ and $I_e \equiv -1 \pmod 3$, so
$\gcd(I_e, 6) = 1$ for every $e \ge 1$. Moreover,
$I_e / 3^{3 e + 1} = 7 - \frac{16}{3}(8/9)^e - \frac{4}{3}(16/27)^e$ increases
strictly with $e \ge 1$ from $I_1 / 81 = 119/81 > 1$ toward $7$, so
$1 < I_e / 3^{3 e + 1} < 7$ (and $I_e > 0$) for every $e \ge 1$. The stage slope
$h^{-1} b^e = \frac{3}{8}(27/16)^e$ exceeds $3$ for all $e \ge 4$ (at $e = 4$,
$1{,}594{,}323 / 524{,}288 > 3$).

Every stage opening of any concatenation $\prod W_{e_t}$ ($e_t \ge 1$) is
unconditionally depth-$1$ present-dominated: its opening depth is $1$
(score $B_0 = 3$), later `110` rungs have depth $2$ starting at offset
$\ge 2$ (score $\le 6 - 4 = 2 < 3$), and every future spike $1^{e_r}$ begins
at offset $L_r + 2 + 3 e_r$ (where $L_r$ is the length of preceding stages),
giving score $3 e_r - 2(L_r + 2 + 3 e_r) = -2 L_r - 3 e_r - 4 < 0 < 3$.

---

## Proof of (a)

### Part (a1): Three-function coprime-to-6 cyclotomic divisor

Let $r \ge 1$ be a multiple of the period $p$ of $\epsilon_t$ in
$e_t = t + \epsilon_t \ge 1$, let $s \ge 1$, $t_i = D + r i$, and
$T = \det[Y_{t_i + s j}]_{0 \le i, j < n}$. Work in the unique factorization
domain $R := \mathbb{Z}[1/6]$, and put $x_i := b^{r i}$, $w_i := c^{r i}$. We
claim that for every integer $k \ge 0$ there exist polynomials
$P_k, Q_k, U_k \in R[x]$ (with $P_k$ a monomial) such that, simultaneously for
all $0 \le i < n$,

$$
Y_{t_i + k} = P_k(x_i) Y_{t_i} + Q_k(x_i) q + U_k(x_i) w_i q. \tag{2}
$$

For $k = 0$, $(P_0, Q_0, U_0) = (1, 0, 0)$. For the inductive step from $k$ to
$k + 1$, periodicity $\epsilon_{D + r i + k} = \epsilon_{D + k}$ gives
$b^{e_{t_i + k}} = b^{D + k + \epsilon_{D + k}} x_i$ and
$c^{e_{t_i + k}} = c^{D + k + \epsilon_{D + k}} w_i$, so (1) multiplies
$P_k, Q_k, U_k$ by $h^{-1} b^{D + k + \epsilon_{D + k}} x \in R[x]$ and adds
$\frac{13}{2} \in R$ to $Q_{k+1}$ and $-2 c^{D + k + \epsilon_{D + k}} \in R$
to $U_{k+1}$. This proves (2) for all $k \ge 0$ and hence for all columns
$k = s j$ ($0 \le j < n$).

Expand $T$ by multilinearity in the $n$ rows using the three summands of (2).
Each of the $3^n$ terms assigns a color $\chi(i) \in \{1, 2, 3\}$ to every row
$i \in \{0, \dots, n - 1\}$ and factors out its scalar row factor
($Y_{t_i}$, $q$, or $w_i q$). For rows sharing color $\chi$, the row entries
are evaluations of the same polynomial vector
$(P_{s j}(x), \dots)$, $(Q_{s j}(x), \dots)$, or $(U_{s j}(x), \dots)$ in
$R[x]^n$. Viewing the node variables $X_0, \dots, X_{n-1}$ as indeterminates
over $R$, setting $X_i = X_k$ whenever $\chi(i) = \chi(k)$ produces two
identical rows and makes the polynomial determinant vanish; since the distinct
linear forms $X_k - X_i$ ($i < k$) are pairwise nonassociate primes in the UFD
$R[X_0, \dots, X_{n-1}]$, their product $\prod_{\chi(i) = \chi(k),\, i < k} (X_k - X_i)$
divides the polynomial determinant in $R[X_0, \dots, X_{n-1}]$ (including empty
or singleton color classes). Evaluating at $X_i = x_i = b^{r i}$ shows that
$\prod_{\chi(i) = \chi(k),\, i < k} (x_k - x_i)$ divides each expanded term in
$R$.

Set $g := 27^r$ and $h' := 16^r$. Up to units of $R$, the numerator of
$x_k - x_i$ ($i < k$) is $g^{k - i} - (h')^{k - i} = \prod_{d \mid (k - i)} \Phi_d(g, h')$,
where $\Phi_d(u, v) \in \mathbb{Z}[u, v]$ is the homogeneous $d$-th cyclotomic
polynomial. For each $d \ge 1$, partition $\{0, \dots, n - 1\}$ into its $d$
residue classes modulo $d$ of sizes $l_0, \dots, l_{d - 1}$. In a class of size
$l$, splitting $l$ indices into three colors minimizes same-color pairs when
the three color sizes differ by at most $1$, giving exactly
$\sum_{a \ge 1} (l - 3 a)_+$ same-color pairs (check directly for
$l = 3 q, 3 q + 1, 3 q + 2$:
$3 \binom{q}{2} = \sum_{a = 1}^{q - 1} (3 q - 3 a)$,
$2 \binom{q}{2} + \binom{q + 1}{2} = \sum_{a = 1}^q (3 q + 1 - 3 a)$,
$\binom{q}{2} + 2 \binom{q + 1}{2} = \sum_{a = 1}^q (3 q + 2 - 3 a)$). Write
$n = q_0 d + r_0$ ($0 \le r_0 < d$), so $r_0$ classes have size $q_0 + 1$ and
$d - r_0$ classes have size $q_0$. For each $a \ge 1$, either $3 a \le q_0$ (so
every class contributes positively and the sum is
$r_0(q_0 + 1 - 3 a) + (d - r_0)(q_0 - 3 a) = n - 3 a d$) or $3 a \ge q_0 + 1$
(so every class contributes $0$ and $(n - 3 a d)_+ = 0$). Hence
$\sum_{\nu = 0}^{d - 1} \sum_{a \ge 1} (l_\nu - 3 a)_+ = \sum_{a \ge 1} (n - 3 a d)_+$
is an exact identity. Therefore every expanded term is divisible in $R$ by

$$
\prod_{d \ge 1} \Phi_d(g, h')^{\sum_{a \ge 1} (n - 3 a d)_+}
= \prod_{m = 1}^{\lfloor (n - 1)/3 \rfloor} \left(\prod_{d \mid m} \Phi_d(g, h')\right)^{n - 3 m}
= \prod_{m = 1}^{\lfloor (n - 1)/3 \rfloor} (27^{r m} - 16^{r m})^{n - 3 m}
=: C_{n, r}. \tag{3}
$$

Regrouping before invoking arithmetic removes any coprimality hypothesis
between evaluated cyclotomic factors. Because $27^{r m} - 16^{r m}$ is odd and
congruent to $-1 \pmod 3$, we have $\gcd(C_{n, r}, 6) = 1$, so divisibility
$C_{n, r} \mid T$ in $R = \mathbb{Z}[1/6]$ implies ordinary integer
divisibility $C_{n, r} \mid T$ on every integral lift. Finally,
$\sum_{m = 1}^{\lfloor (n - 1)/3 \rfloor} m(n - 3 m) = \frac{n^3}{54} + O(n^2)$
and $\sum_{m \ge 1} (n - 3 m)_+ \log_2(1 - (16/27)^{r m}) = O_r(n)$, giving
$\log_2 C_{n, r} = \frac{\beta r}{54} n^3 + O_r(n^2)$.

### Part (a2): Period-5 exclusion, formal ternary history, and period-6 barrier

Assume $e_t = t + \epsilon_{t \bmod p} \ge 1$ for all $t \ge t_0$, with
$p \mid r$, $s \ge 1$, $R_0 := r + s$, and $D$ chosen past the finite transient
where $e_t < 4$.

**Two-sided $2$-adic and $3$-adic row elimination.** Fix future horizon $h_2$
and past horizon $h_3$ (for physical horizons require $D \ge 4 + h_3$). Iterating
(1) backward $h_2$ stages gives, at any index $t$,

$$
Y_t = \sum_{k = 1}^{h_2} q h^k r_b^{\sum_{a = 0}^{k - 1} e_{t + a}} (2 c^{e_{t + k - 1}} - 13/2) + h^{h_2} r_b^{\sum_{a = 0}^{h_2 - 1} e_{t + a}} Y_{t + h_2},
$$

and iterating (1) forward from $h_3$ stages earlier gives

$$
Y_t = \sum_{k = 0}^{h_3 - 1} q h^{-k} b^{\sum_{a = 1}^k e_{t - a}} (13/2 - 2 c^{e_{t - k - 1}}) + h^{-h_3} b^{\sum_{a = 1}^{h_3} e_{t - a}} Y_{t - h_3}.
$$

Down each column $j$ (where $t_i + s j = D + s j + r i$ keeps the phase mod $p$
constant), each summand is a geometric progression in $i$ with base
$\lambda_a^r$, ordered by increasing valuation: at $2$, the bases are
$c r_b^k, r_b^k$ ($k \ge 1$) of valuations $4 k - 1, 4 k$; at $3$, they are
$b^k, c b^k$ ($k \ge 0$) of valuations $3 k, 3 k + 1$. For each prime
$\ell \in \{2, 3\}$ and each row $i$, set $m := \min(i, 2 h_\ell)$ and replace
row $i$ by applying the shifted monic operator
$E^{i - m} \prod_{a < m} (E - \lambda_a^r)$ to row $0$ (where $E$ shifts
$i \mapsto i + 1$). This is a unit lower-triangular row operation over
$\mathbb{Z}_\ell$ and leaves $T$ unchanged.

Let $t := D + s j + r(i - m)$. At order $k$, the $2$-adic valuation of an
inverse-series pair at $t$ is $4 k t + 2 k^2 + O(n)$ and the $3$-adic valuation
of a forward-series pair is $3 k t - \frac{3}{2} k^2 + O(n)$ (summing
$e_{t + l}$ or $e_{t - l}$; bounded jitter and the endpoint $c$-factor change
this by $O(n)$). Each removed root $\lambda_a^r$ contributes its valuation
$r v_\ell(\lambda_a)$ to every surviving higher-order mode (whose valuations
strictly increase), summing to $r m^2 + O(n)$ at $2$ and $\frac{3}{4} r m^2 + O(n)$
at $3$, while the smallest surviving order is $m/2 + O(1)$. For the remainder
term after $h_\ell$ stages, the coefficient of $E^a$ in
$\prod_{b < m} (E - \lambda_b^r)$ has valuation at least the sum of the
smallest $m - a$ root valuations, while the shifted remainder endpoint
$t + r a$ gains $4 h_2 r a$ at $2$ or $3 h_3 r a$ at $3$ in its slope exponent,
exceeding the $a$ omitted root valuations up to $O(n)$. For physical horizons
$t \ge h_3$, the ternary quadratic $3 k t - \frac{3}{2} k^2$ is increasing in
$k \le h_3$, so the entry lower bounds up to $O(n)$ are

$$
v_2 \ge 2 m t + \left(r + \frac{1}{2}\right) m^2, \qquad
v_3 \ge \frac{3}{2} m t + \left(\frac{3 r}{4} - \frac{3}{8}\right) m^2. \tag{5}
$$

Increasing $m$ up to $\min(i, 2 h_\ell)$ improves both leading bounds, so the
optimal physical common horizons at leading order are $h_2/n = 1/2$ and
$h_3/n = \min(x, 1/2)$ with $D = x n + O(1)$. Because $m$ is nondecreasing in
$i$, rearrangement pairs $i$ with $j = n - 1 - i$ in the minimum assignment.
At full horizons ($x \ge 1/2$), summing $v_2 + (\log_2 3) v_3$ over $0 \le i < n$
gives $(A(x + R_0/3) + \frac{1}{6} - \frac{\beta}{24}) n^3 - O(n^2)$ bits. For
$x < 1/2$, set $z := 2 x$; for $u = i/n > z$, clipping $m = z n$ instead of
$u n$ incurs a ternary valuation loss of
$\frac{3 s}{2}(u - z)(1 - u) + (\frac{3 r}{4} - \frac{3}{8})(u - z)^2$ in units
of $n^2$, whose integral over $u \in [z, 1]$ multiplied by $\log_2 3 = \beta/3$
is $\frac{\beta(2 R_0 - 1)}{24}(1 - 2 x)^3$.

**Real sign and Archimedean upper bound.** Let
$P_t := \prod_{a = 4}^{t - 1} h^{-1} b^{e_a}$ (and for $e_a < 4$ finitely many
transient stages only change the constant factor). Past the finite transient
where $e_t < 4$, every stage slope exceeds $3$ and $1 < I_{e_t}/3^{3 e_t + 1} < 7$,
so $Y_t = P_t \delta + E_t q$ with $\delta = u + \theta q$, $\theta > 1$, and
$|E_t| \le 7 \sum_{j \ge 0} 3^{-j} + 7 < 18$ (in fact $\le 18$; extending a
finite prefix periodically defines $\theta$). Periodicity gives
$P_{D + r i + s j} = (P_{D + r i}/P_D) P_{D + s j} (b^{r s j})^i$. Dividing
row $i$ by $P_{D + r i}/P_D$ and column $j$ by $P_{D + s j}$ transforms the
matrix into $\delta V + \mathcal{E}$ where $V_{i j} = (x'_j)^i$,
$x'_j = b^{r s j}$, and the maximum error row sum is
$\|\mathcal{E}\|_\infty \le \frac{18|q|}{P_D} \sum_{j = 0}^{n - 1} 3^{-s j} < \frac{18|q|}{P_D(1 - 3^{-s})}$
(and $\le 18 n |q|/P_D$ even without using $3^{-s j}$). By Lagrange
interpolation, writing $g_0 := b^{r s} > 1$,

$$
\|V^{-1}\|_\infty
\le \sum_{j = 0}^{n - 1} \prod_{k \neq j} \frac{1 + g_0^k}{|g_0^j - g_0^k|}
\le \prod_{k \ge 1} (1 - g_0^{-k})^{-2} \prod_{k \ge 0} (1 + g_0^{-k}) \sum_{j = 0}^{n - 1} g_0^{-j(j+1)/2}
= O_{r, s}(1),
$$

bounded uniformly in $n$. Thus whenever $\frac{18|q|}{P_D(1 - 3^{-s})} \|V^{-1}\|_\infty < |\delta|$
(which holds uniformly for positive $(u, q)$ once $D$ is larger than a fixed
constant depending on $r, s$ and the jitter), the segment from $\delta V$ to
$\delta V + \mathcal{E}$ stays nonsingular and $T > 0$. By rearrangement, the
largest product in the Leibniz expansion of $T$ pairs $i$ with $j = i$, giving
$\log_2 |T| \le n \log_2 H + \frac{\alpha}{2}(x^2 + R_0 x + R_0^2/3) n^3 + O(n^2)$.

Combining $v_2(T)$, $v_3(T)$, $C_{n, r}$, and the Archimedean upper bound yields
$\log_2 H \ge K(r, s, x) n^2 - O(n)$ with

$$
K(r, s, x) = A\left(x + \frac{R_0}{3}\right) + \frac{1}{6} - \frac{\beta}{24} + \frac{\beta r}{54} - \frac{\alpha}{2}\left(x^2 + R_0 x + \frac{R_0^2}{3}\right) - \frac{\beta(2 R_0 - 1)}{24}(1 - 2 x)_+^3. \tag{6}
$$

At $r = 5, s = 1, x = 1/2$, direct rational simplification gives
$K(5, 1, 1/2) = \frac{145}{27} - \frac{1501}{216}\alpha = \frac{1160 - 1501\alpha}{216}$.
Substituting $\alpha < 19/25$ gives
$K(5, 1, 1/2) > \frac{1160 \cdot 25 - 1501 \cdot 19}{216 \cdot 25} = \frac{481}{5400} > 0$.
On $x \in [0, 1/2]$ at $r = 5, s = 1$, setting $y := 1 - 2 x \in [0, 1]$ gives
$\frac{d}{dx} K(5, 1, x) = A - \frac{7}{2}\alpha + \frac{\alpha}{2} y + \frac{11\beta}{4} y^2$,
which is strictly decreasing in $x$ ($K$ is strictly concave), positive at
$x = 0$ ($y = 1$), and negative at $x = 1/2$ ($y = 0$, since $A < \frac{7}{2}\alpha$).
Its unique root is $y_* = (\sqrt{\alpha^2 + 4 B C} - \alpha)/B$ with
$B = 11\beta$, $C = \frac{7}{2}\alpha - A$, giving $x_* = (1 - y_*)/2 = 0.413833457483886...$
and $K(5, 1, x_*) = 0.149711444515221...$.

**Formal ternary history and row-wise horizons.** Extend $e_t = t + \epsilon_{t \bmod p}$
to all integers $t < 4$ and solve (1) backward over $\mathbb{Q}$ from the
actual $Y_4$:

$$
Y_t = h b^{-e_t} Y_{t+1} - \frac{13}{2} h b^{-e_t} q + 2 h (c/b)^{e_t} q.
$$

At prime $3$, the three multipliers have valuations $-1 - 3 e_t$, $-1 - 3 e_t$,
and $-1 - 2 e_t$. Once $e_t \le -1$, all three valuations are $\ge 1 > 0$, so
only finitely many indices $t < 4$ can lower $v_3(Y_t)$. Consequently
$v_3(Y_t) \ge -C_\epsilon$ uniformly over all $t \in \mathbb{Z}$, incurring at
most a bounded $O(1)$ loss per transformed entry (no physical states before
$t = 4$ are asserted).

For each row $i$, choose an even $m \le i$ and set $h_3 := m/2$, eliminating
all $m$ forward modes so only the remainder survives. Because the remainder-only
bound uses the slope valuation $h_3 + 3 \sum_{a = 1}^{h_3} e_{t - a}$ directly
(without comparing interior mode orders against $h_3$), formula (5) holds even
when $t < h_3$, since shifting $t \mapsto t + r a$ still increases the slope
valuation by $3 h_3 r a$, covering the $a$ omitted root valuations. Maximizing
the ternary quadratic in (5) over $m \in [0, i]$ at the reverse-paired column
$j = n - 1 - i$ yields the exact continuous optimum

$$
m_i = \min\!\left(i,\, \frac{2 r i + 2(D + s(n - 1 - i))}{1 + 2 r}\right),
$$

rounded down to the nearest even integer. When $r \ge s$, $m_i$ is nondecreasing
in $i$, so reverse pairing $j = n - 1 - i$ is genuinely the global minimum
assignment across the entire matrix; for $r < s$, evaluating at the reverse
pairing still bounds any minimum assignment from above (and $m_*(u) > 0$ on
$[0, 1]$ since its endpoint values are proportional to $x + s > 0$ and
$x + r > 0$). Completing the square relative to $m = i$ yields a nonnegative
ternary gain $\frac{3[(1 + 2 s) u - 2(x + s)]_+^2}{8(1 + 2 r)} n^2$ at $u = i/n$,
whose integral over $[0, 1]$ multiplied by $\beta/3$ equals
$\frac{\beta(1 - 2 x)_+^3}{24(1 + 2 r)(1 + 2 s)}$. Thus

$$
K_{\mathrm{v}}(r, s, x) = A\left(x + \frac{R_0}{3}\right) + \frac{1}{6} - \frac{\beta}{24} + \frac{\beta r}{54} - \frac{\alpha}{2}\left(x^2 + R_0 x + \frac{R_0^2}{3}\right) + \frac{\beta(1 - 2 x)_+^3}{24(1 + 2 r)(1 + 2 s)}. \tag{6v}
$$

At $r = 5, s = 1$, the derivative of the unclipped quadratic is
$A - \alpha(x + 3) \le A - 3\alpha < 0$ for all $x \ge 0$, and the last term is
nonincreasing in $x$. Thus the exact maximum is attained at $x = 0$ (fixed
$D = O(1)$ past the transient and the uniform real-sign threshold):

$$
\kappa_5 := K_{\mathrm{v}}(5, 1, 0) = \frac{2599 - 3236\alpha}{594}
= 0.262936099324942... > \frac{2599 \cdot 25 - 3236 \cdot 19}{594 \cdot 25}
= \frac{3491}{14850} > \frac{1}{5}. \tag{7v}
$$

Since $\log_2 H \ge \kappa_5 n^2 - O(n) \to \infty$, no fixed positive
odd-denominator rational follows any period-$5$ perturbation of $e_t$.

**Period-$6$ barrier and column-gap optimality.** For $r \ge 5, s \ge 1$ with
$R_0 = r + s \ge 7$, the derivative of the unclipped quadratic in $x \ge 0$ is
$A - \alpha(x + R_0/2) \le A - \frac{7}{2}\alpha < 0$, and
$24(1 + 2 r)(1 + 2 s) \ge 24 \cdot 13 \cdot 3 = 936 > 792$ (attained at
$r = 6, s = 1$, where $24 \cdot 13 \cdot 3 = 936$; at $r = 5, s = 2$,
$24 \cdot 11 \cdot 5 = 1320 > 936$). Replacing $r$ by $R_0 - 1$ in $\beta r / 54$
and bounding the extra credit conservatively by $\beta/792$ gives at $x = 0$ a
quadratic in $R_0$ that is decreasing for $R_0 \ge 7$ and at $R_0 = 7$ equals
$\frac{1013}{198} - \frac{2975}{396}\alpha < \frac{1013}{198} - \frac{2975}{396} \cdot \frac{3}{4} = -\frac{821}{1584} < 0$.
Directly at $(r, s, x) = (6, 1, 0)$,
$K_{\mathrm{v}}(6, 1, 0) = -\frac{586\alpha - 399}{78} = -0.555949695740930... < 0$.
Finally, on a regular row grid with $r \ge 5$, inserting a column gap before
fraction $v \in [0, 1]$ raises all subsequent column offsets; per affected
column, the average marginal $2$- and $3$-adic credit is at most $A(1 - v) n$
(since $m_i \le i$ in both (6) and (6v)), while the marginal real price is at
least $\alpha(x + (r + 1)(1 + v)/2) n \ge 3\alpha n > A n$, and $C_{n, r}$ is
independent of column offsets. Hence column gaps strictly worsen the displayed
guaranteed exponent.

### Part (a3): Finite positive certificates and four-cut quadratic linear forms

For the $15{,}963$-bit prefix of $e_t = t + \mathbf{1}_{5 \mid t}$ ($n = 12,
D = 16, r = 5, s = 1, h_2 = h_3 = 7$, stages $4..88$), exact integer Bareiss
elimination and explicit unit lower-triangular row operations give $T > 0$,
$C_{12, 5} = (27^5 - 16^5)^9 (27^{10} - 16^{10})^6 (27^{15} - 16^{15})^3 \mid T$,
$v_2(T) = 6662 \ge 6662$, $v_3(T) = 3255 \ge 3245$, and maximum-assignment
Archimedean price $\le 11{,}927$ bits before $H^{12}$. Since $(16/27)^5 < 1/12$
and $(11/12)^6 > 1/2$, $27^{150}/8 < C_{12, 5} < 27^{150}$; combined with
$2^{84} < 3^{53}$ and $3^{41} < 2^{65}$, exact integer comparison gives
$\lfloor \log_2(2^{6662} 3^{3245} C_{12, 5} / 2^{11927})/12 \rfloor = \lfloor 590/12 \rfloor = 49$.
(Applying the formal-history bound at $D = 7, n = 12$ yields $v_3 \ge 2311 \le 2366$
and certified positive height floor $92$.)

For the direct linear certificate on $e_4 = 4, e_5 = e_6 = 6$, set
$Z := X_6 - X_5 = Y_6 - Y_5$. One inverse step of (1) gives
$2^{3 e_t + 4} \mid Y_t$, so $2^{22} \mid Y_5, Y_6$; one forward step gives
$Y_t \equiv \frac{13}{2} q \pmod{3^{e_{t-1}}}$, so $3^4 \mid Y_6 - Y_5$. Both
original-source affine coefficients of $X_6 - X_5$ are positive (the stage-$5$
slope exceeds $3$ and intercepts are positive), and at $u = q = 1$,
$X_5 < 32$, $X_6 - X_5 < 9(32 + 7) = 351$ (using $h^{-1} b^4 < 4, h^{-1} b^6 < 9$
and $0 < I_e / 3^{3 e + 1} < 7$), so $M/G = 2^{22} 3^4 / G > 2^{19}$.

For four-cut quadratic positive linear forms, anchor at stage $d = 7$ (using
the three preceding stages $4, 5, 6$ for the $3$-adic residue and the full
determinant future for the $2$-adic residue) to obtain the local CRT congruence
$v \equiv \rho q \pmod M$ with $M = 2^L 3^B$ and $\gcd(\rho, M) = 1$. Rotating
by $90^\circ$ identifies this lattice with the coefficient lattice
$\Lambda = \{(a, b_0) : a \rho + b_0 \equiv 0 \pmod M\}$ of determinant $M$.
Take a shortest nonzero vector $u_1$ of $\Lambda$ (which is primitive in
$\Lambda$, with $\|u_1\| \le (2/\sqrt{3})^{1/2} \sqrt{M}$).

- *Case A ($u_1$ has coordinates of the same sign, or one coordinate is $0$):*
  Since $\gcd(\rho, M) = 1$, the axes have minimum nonzero length $M$, so both
  coordinates are nonzero; orienting $u_1$ positively gives a positive pair
  $(a, b_0)$ with $a + b_0 = O(\sqrt{M})$. Already stages $n \dots 2 n$ in the
  future contribute $\log_2 \sqrt{M} \gg \kappa_5 n^2$.
- *Case B ($u_1$ has opposite signs):* Its $90^\circ$ rotation gives a strictly
  positive primitive pair $(v, q)$ satisfying the local cylinder. Because $v, q$
  are coprime and $v \equiv \rho q \pmod M$ with $\gcd(\rho, M) = 1$, both
  $2 \nmid q$ and $3 \nmid q$ follow automatically. Applying the determinant
  proof of (6) or (6v) starting from stage $7$ (which changes the past cost by
  $O(1)$) gives $\lambda_1 = \|u_1\| \ge 2^{K n^2 - O(n)}$. A Gauss-reduced
  basis $\{u_1, u_2\}$ satisfies $\|u_2\| \le \frac{2}{\sqrt{3}} M/\lambda_1$,
  so nearest-integer rounding of a positive diagonal target of scale
  $O(\|u_2\|)$ produces strictly positive $(a, b_0) \in \Lambda$ with
  $a + b_0 \ll M / \lambda_1$.

In either case, writing $I := \operatorname{lcm}(I_4, I_5, I_6)$ and choosing
positive integer weights $w_4, w_5, w_6$ with $S = w_4 + w_5 + w_6$ coprime to
$6$, the integer form
$Z = I S a X_7 + b_0 \sum_{j = 4}^6 \frac{I w_j}{I_j}(2^{l_j} X_{j+1} - 3^{3 e_j + 1} X_j) = I S (a X_7 + b_0 q)$
is supported on all four cuts $X_4, X_5, X_6, X_7$, has strictly positive
original-source coefficients, is divisible by $M$, and pays only an $O(1)$
encoding price factor, giving $\log_2(M/G) \ge K n^2 - O(n)$ for both
$K = K(5, 1, 1/2)$ and $K = \kappa_5$.

### Part (a4): Rung invariance, mod-11 half-rung counterexample, and shifted 6-column Padé obstruction

The rung identities $R_k + 5 q = \frac{3}{4}(9/8)^k Y_t$ and
$O_j + q = c^j[\frac{3}{4}(9/8)^{e_t} Y_t - 4 q]$ were proved above. For any
sampled rung index $k(i, j) = \alpha_i + \beta_j$ that splits as a row-only
plus column-only integer (in particular the full ladder $k = e_{D + r i + s j} = r i + (D + s j + \epsilon_{D + s j})$),
the centered rung matrix differs from $[Y_{D + r i + s j}]$ by multiplying row
$i$ by $(9/8)^{\alpha_i}$ and column $j$ by $\frac{3}{4}(9/8)^{\beta_j}$.
These are $\{2, 3\}$-units, so the Archimedean, $2$-adic, $3$-adic, and
$C_{n, r}$ bounds cancel identically.

**Mod-$11$ half-rung counterexample.** On $e_t = t + \mathbf{1}_{5 \mid t}$
with $D = 4, n = 4, r = 5, s = 1$ through stage $22$, take $q = 1$ (or
$q = 5^{5(T+1)} \equiv 1 \pmod{11}$ in $\mathbb{Z}[1/5]$, choosing the
numerator in $[q, 2 q]$ coprime to $5$ by CRT) and $Y_4 \equiv 1 \pmod{11}$,
compatible with the binary prefix congruence since $\gcd(2, 11) = 1$. Modulo
$11$, $b = 27/16 \equiv 1$, $h^{-1} = 3/8 \equiv -1$, $c = 3/2 \equiv 7$,
$13/2 \equiv 1$, $9/8 \equiv 8$, and $3/4 \equiv 9$, so (1) reduces to
$Y_{t+1} \equiv -Y_t + 1 - 2 \cdot 7^{e_t} \pmod{11}$. Direct computation gives
the stage matrix rows $(1, 5, 10, 5), (10, 8, 1, 8), (3, 3, 1, 3), (8, 10, 10, 10)$
of determinant $0 \pmod{11}$ (consistent with $11 \mid 27^5 - 16^5 \mid C_{4, 5}$).
Multiplying entry $(i, j)$ by $8^{\lfloor e_{4 + 5 i + j}/2 \rfloor}$ yields
rows $(9, 8, 5, 8), (7, 3, 10, 2), (6, 4, 5, 4), (1, 10, 10, 3)$ of determinant
$9 \pmod{11}$; multiplying by $(3/4)^4 \equiv 9^4 \equiv 5 \pmod{11}$ gives
$\det \equiv 9 \cdot 5 \equiv 1 \pmod{11}$ for the centered half-rung matrix.
Thus $C_{4, 5}$ does not divide the half-rung determinant.

**Shifted $6$-column Padé obstruction.** For any three consecutive column
shifts $j \in \{0, 1, 2\}$, pair column $Y_{t_i + j + 1}$ with
$h^{-1} b^{e_{t_i + j}} Y_{t_i + j}$ ($0 \le i < 6$). Subtracting the paired
columns leaves three columns whose entries are
$(13/2 - 2 c^{e_{t_i + j}}) q = \frac{13}{2} q - 2 c^{D + j + \epsilon_{D + j}} q \cdot c^{r i}$,
all lying in the $2$-dimensional subspace spanned by $\mathbf{1}$ and
$(c^{r i})_{0 \le i < 6}$. Hence the $6$-column matrix has rank at most $5$,
and its $6 \times 6$ determinant vanishes identically on every lift.

---

## Proof of (b)

### Part (b1): Arbitrary bounded-jitter local bound and global aperiodic pd exclusion

Fix $B \ge 0$ and assume $0 \le \epsilon_t \le B$ for $t \in [d, d + m + k)$,
where $m = 3 \lfloor a_B \sqrt{d}/3 \rfloor$ and $k := m/3$. Expand $Y_{d + i}$
($0 \le i \le m$) by $k$ inverse steps of (1). Factoring out common powers of
$r_b$ and $c$ involving $d$, the $2 k$ rational linear equations in the $m + 1$
unknowns $w_0, \dots, w_m \in \mathbb{Z}$ that annihilate the first $k$ inverse
pairs ($l = 1, \dots, k$) have entries

$$
r_b^{l i + \sum_{v = 0}^{l - 1} \epsilon_{d + i + v}}, \qquad
r_b^{l i + \sum_{v = 0}^{l - 1} \epsilon_{d + i + v}} c^{i + \epsilon_{d + i + l - 1}}.
$$

Multiplying row $l$ by $3^{3(l m + l B)} 2^{m + B}$ clears all denominators
and produces an integer system with entries of absolute value at most
$N = 2^{O_B(m^2)}$. Because $2 k = \frac{2}{3} m < m + 1$, the pigeonhole
Siegel condition $(J + 1)^{m + 1} > (2(m + 1) N J + 1)^{2 k}$ holds for some
integer $J$ with $\log_2 J \le \frac{2 k}{m + 1 - 2 k} \log_2(2(m + 1) N) + O(1) \le C_B m^2$
(since $2 k / (m + 1 - 2 k) < 2$), supplying a nonzero integer kernel vector
$(w_0, \dots, w_m)$ with $\log_2 \max_i |w_i| \le C_B m^2$.

In $Z := \sum_{i = 0}^m w_i Y_{d + i}$, all $k$ inverse pairs vanish and every
remaining endpoint term $h^k r_b^{\sum_{v = 0}^{k - 1} e_{d + i + v}} Y_{d + i + k}$
has $2$-adic valuation at least $4 k d$ (since $e_t \ge d$ and $Y_{d + i + k} \in \mathbb{Z}$),
giving $2^{4 k d} \mid Z$. Orient the last nonzero weight $w_{m'} > 0$
($m' \le m$). On each positive generating ray $(X_d, q) = (1, 0)$ and $(0, 1)$,
$Y_d > 0$ and $X_t \ge 0$ for $t \ge d$, so $Y_t \ge 7 q$ and (1) gives
$Y_{t + 1}/Y_t \ge h^{-1} b^{e_t} - \frac{2}{7} c^{e_t} = b^{e_t}(\frac{3}{8} - \frac{2}{7}(8/9)^{e_t}) \ge b^d/10$
for all $d \ge 4$. Choosing $a_B > 0$ small enough that $C_B m^2 \le \frac{\alpha}{4} d$,
the last nonzero term $w_{m'} Y_{d + m'}$ strictly dominates the sum of the
earlier absolute values on both rays, proving $Z > 0$ on the entire positive
cone $(X_d, q) \in \mathbb{Z}_{>0}^2$. Finally, the real upper bound from (1)
gives $\log_2 |Z| \le \log_2 \max(X_d, q) + \alpha m d + O_B(m^2 + d)$.
Comparing $4 k d = \frac{4}{3} m d \le \log_2 Z$ yields

$$
\log_2 \max(X_d, q) \ge \left(\frac{4}{3} - \alpha\right) m d - O_B(m^2 + d)
\ge c_B d^{3/2}. \tag{8}
$$

Concretely, on stages $6, 7, 8$ of $e_t = t + \mathbf{1}_{5 \mid t}$ (depths
$6, 7, 8$), the filter $(128, -360, 243)$ has polynomial
$128 - 360 z + 243 z^2 = (16 - 27 z)(8 - 9 z)$ with roots $16/27$ and $8/9$,
strictly positive evaluation $Z > 0$, and $2^{27} \mid Z$ (since every first
inverse remainder has valuation $\ge 4 e_t + 3 \ge 27$).

**Wide-window and finite-alphabet generalization.** Suppose more generally that
all stage depths on a window of length $m + k$ ($k = m/3$) lie in
$[d - C\sqrt{d}, d + C\sqrt{d}]$, and set $m := 3 \lfloor \gamma \sqrt{d}/3 \rfloor$.
After factoring out $r_b^{l d}$ and $c^d$, each residual $r_b$-exponent in
row $l \le m/3$ has magnitude at most $C \sqrt{d} \cdot l \le (C\gamma/3) d$.
Clearing with $27^{E_{\max}}$ (shifted nonnegative), the cleared matrix entries
have $\log_2 N \le \frac{2}{3} \beta C \gamma d + O_C(\sqrt{d})$; with Siegel
exponent $< 2$, we obtain $\log_2 \max |w_i| \le \frac{4}{3} \beta C \gamma d + O_C(\sqrt{d})$.
Taking $\gamma < \frac{3\alpha}{16\beta C}$ keeps $\log_2 \max |w_i| < \frac{\alpha}{4} d$
for all large $d$, preserving last-term dominance on both rays; at $C = 1$,
$\frac{3\alpha}{16\beta} = 0.029768...$ with the shifted-two-sided bound (and
for nonnegative offsets $[d, d + \lfloor \sqrt{d} \rfloor]$, the one-sided
maximum exponent is half as large, giving $\frac{3\alpha}{8\beta} = 0.059537...$,
so $\gamma \le 0.059$ suffices and $m + m/3 \le 0.08\sqrt{d} \ll 2\sqrt{d}$).
The precision is $4 k(d - C\sqrt{d}) = \frac{4}{3} m d - O_C(d)$ and the real
price is $\alpha m d + O_C(d)$, yielding the same $\ge c_C d^{3/2}$ lower bound.
For any finite alphabet of $(s_t, A_t, B_t, d_t)$ of form (9) with a fixed
common denominator clearing the shifts, products of the extra rational factors
contribute only $O(m) = O(\sqrt{d})$ to entry heights and valuations; adding
the explicit hypotheses that $Z_d > 0$ on both positive rays $(X_d, q) = (1, 0), (0, 1)$
(equivalently $d_d > 0$ for $Z_t = X_t + d_t q$) and that both rays grow by at
least a fixed multiple of $b^{d - C\sqrt{d}}$ per step preserves positivity and
proves (8) for the finite alphabet.

**Explicit global aperiodic depth-$1$ pd family.** Start with any finite prefix
of $W_e$-stages whose depth sum satisfies $S_0 \ge 100$ (so
$d_0 = \lfloor S_0^{4/5} \rfloor \ge 39 \ge 4$). Iteratively, given current
depth sum $S$, set $d := \lfloor S^{4/5} \rfloor$ and emit
$\lceil 2\sqrt{d} \rceil$ stages $W_{e_t}$ with arbitrary depths
$e_t \in [d, d + \lfloor \sqrt{d} \rfloor]$. Then
$S_{\mathrm{next}} \ge S + \lceil 2\sqrt{d} \rceil d \asymp S^{6/5} \to \infty$,
each window length $\lceil 2\sqrt{d} \rceil$ exceeds $m + m/3$ at $\gamma = 0.059$,
and the log affine price from the start of the tape to the window opening is
$O(S) = O(d^{5/4}) = o(d^{3/2})$. By (8), no fixed positive odd-denominator
rational follows any tape in this aperiodic family, while every stage opening
remains unconditionally depth-$1$ present-dominated.

### Part (b2): General periodic affine theorem, repeated-word / two-cut bounds, and exact positive-cone threshold

**General periodic affine excursion theorem.** Consider genuine positive parity
blocks on the numerator layer obeying, for $Z_t = X_t + d_\sigma q$
($\sigma = t \bmod p$),

$$
Z_{t+1} = s_\sigma b^{t + \epsilon_\sigma} Z_t + (A_\sigma + B_\sigma c^{t + \epsilon_\sigma}) q, \tag{9}
$$

with $s_\sigma > 0$ a unit of $\mathbb{Z}[1/6]$, $A_\sigma, B_\sigma, d_\sigma \in \mathbb{Z}[1/6]$
cleared by a fixed positive integer, and uniformly positive leading real
coefficient $Z_t = P_t \delta + O(q)$ with $\delta \ge c_0(X_4 + q)$ ($c_0 > 0$).
(On genuine positive parity blocks with an odd step in the first block, this
positivity condition holds automatically because unshifted intercepts are
nonnegative, the first intercept is positive, normalized intercepts converge by
(9), and $c < b$.) Choose $D$ past the finite transient where
$s_\sigma b^{t + \epsilon_\sigma} \le 3$. Down each phase column, $s_\sigma$,
$A_\sigma$, and $B_\sigma$ are constant, so $s_\sigma$ cancels identically in
$P_{D + r i + s j} / ((P_{D + r i}/P_D) P_{D + s j}) = (b^{r s j})^i$,
formula (2) keeps three polynomial vectors over $\mathbb{Z}[1/6]$ giving
$C_{n, r} \mid T$ (after clearing the fixed shift denominator at $O(n)$ bit
cost), the inverse and forward bases stay identical with $O(k + 1)$ valuation
error from the phase factors, and backward solution of (9) has $v_3 \to +\infty$
once $t + \epsilon_\sigma$ is sufficiently negative. Hence the full period-$5$
exclusion ($\kappa_5 > 1/5$) and period-$1..4$ exclusions hold. Appending
$z_\sigma \ge 0$ zeros after $W_e$ multiplies $X_{t+1}$ by $2^{-z_\sigma}$ and
yields $s_\sigma = 2^{-z_\sigma}/h$, $A_\sigma = 7 - 2^{-z_\sigma}/2$,
$B_\sigma = -2^{1 - z_\sigma}$ with $d_\sigma = 7$, a non-$W_e$ depth-$1$ pd
family (added zeros only push future spikes farther away).

**Repeated-word and two-cut bounds.** After a prefix $2^T X = a u + C q$, if a
word $V$ has native return $2^\ell X' = b_0 X + I q$ with $b_0 = 3^k > 2^\ell$
and $I \ge 0$, then $F := (b_0 - 2^\ell) X + I q$ transforms by
$F' = (b_0/2^\ell) F$ on each copy of $V$, so $K$ copies force
$2^{K \ell} \mid F$ (with $F > 0$ for positive $(u, q)$) and original-source
price $G = (b_0 - 2^\ell)(a + C)/2^T + I$, giving $H \ge 2^{K \ell}/G$. For
$V = 110$, $F = X + 5 q$, and every start of `110` in $\{10, 110\}^{\mathbb{N}}$
is depth-$2$ pd ($B_0 = 6 \ge B_j$ for all $j \ge 1$). For two distinct cuts
$s, t$ with identical $L$-bit futures and identical past words of weight $K$,
parity injectivity gives $2^L \mid (X_t - X_s)$ and the past affine maps give
$3^K \mid (X_t - X_s)$. On any non-periodic (in particular divergent)
fixed-denominator rational orbit, $X_t \neq X_s$ (since equality forces a
cycle), so $2^L 3^K \le |X_t - X_s| \le (|P_t - P_s| + |Q_t - Q_s|) H$.

**Exact positive-cone threshold on arbitrary cuts.** Let $t_1 < \dots < t_m = T$
be physical cuts with integer word rows $(3^{K_i}, C_i, t_i)$,
$v_i := 2^{T - t_i}(3^{K_i}, C_i)$, and $L_0 := \sum_i \mathbb{Z} v_i$. An
evaluated integer row $w = (a, z) \in L_0$ has affine price
$G = (|a| + |z|)/2^T$. For a cylinder of length $N \ge T + A$ with binary
residue $r_N$, certifying $M = 2^A 3^B \mid (a u + z q)/2^T$ on every numerator
follower $(u, q)$ with $u \equiv r_N q \pmod{2^N}$ is equivalent to

$$
w = (a, z) \in L := L_0 \cap \{a, z \equiv 0 \pmod{3^B}\}
  \cap \{a r_N + z \equiv 0 \pmod{2^{T + A}}\} \tag{10a}
$$

(testing $(u, q) = (r_N, 1)$ and $(r_N + 2^N, 1)$ gives necessity, and writing
$u = r_N q + 2^N k$ gives sufficiency; if $T \le N < T + A$, adjoin
$2^{T + A} \mid 2^N a$). Change coordinates to $(s, x) := (a + z, a)$ (unimodular)
and put $L$ into Hermite normal form $\mathbb{Z}(g, v) + \mathbb{Z}(0, h)$ with
$g, h > 0$, $0 \le v < h$, $g h = \det L$. A nonzero vector $(s, x) \in L$ is
uniformly positive on $(u, q) > 0$ (after orienting $s > 0$) iff $s = g k$
($k \ge 1$) and $0 \le x \le g k$, where $x \equiv v k \pmod h$. Such an $x$
exists iff the least nonnegative residue $(v k \bmod h)$ is $\le g k$,
equivalently iff some integer $m$ satisfies $v k - h m \in [0, g k]$, i.e.
$m/k \in [(v - g)/h, v/h]$, equivalently iff the number of integers
$m \in [(v - g) k / h, v k / h]$, which is
$1 + \lfloor (g - v) k / h \rfloor + \lfloor v k / h \rfloor$, is $\ge 1$.
Hence the exact minimal uniformly positive price and maximal gain are

$$
k_* = \min\{k \ge 1 : (v k \bmod h) \le g k\}, \qquad
G_+ = \frac{g k_*}{2^T}, \qquad
\mathcal{R}_+ = \frac{2^{T + A} 3^B}{g k_*}, \tag{10}
$$

certified independently by
$\sum_{k = 1}^{K} (1 + \lfloor (g - v) k / h \rfloor + \lfloor v k / h \rfloor)$
vanishing at $K = k_* - 1$ and being $\ge 1$ at $K = k_*$.

**Rank-$2$ equivalence.** Fix two rank-$2$ initial cuts of a nontrivial
infinite tape (so $L_0$ has finite index $I_0$ in $\mathbb{Z}^2$ after clearing
denominators) and let $D_N := \{(a, z) \in \mathbb{Z}^2 : a r_N + z \equiv 0 \pmod{2^N}\}$
($\det D_N = 2^N$) and $g_N := \min\{a + b : (a, b) \neq (0, 0), a, b \ge 0, a r_N + b \equiv 0 \pmod{2^N}\}$.
Up to the fixed factor $I_0$ and clearing $2^T$, unbounded positive gain on
these cuts is equivalent to $\sup_N 2^N / g_N = \infty$. If a fixed positive
odd-denominator follower $u/q$ exists, every positive pair $(a, b) \in D_N$
satisfies $2^N \mid a u + b q \le (a + b) \max(u, q)$, so $2^N / g_N \le \max(u, q)$
is bounded. Conversely, suppose the tape has no fixed positive odd-denominator
rational follower. For each $N$, take a shortest nonzero vector $u_1$ of $D_N$
($\|u_1\| \le (2/\sqrt{3})^{1/2} 2^{N/2}$). If $u_1$ has both coordinates of
one sign (or one zero), orienting it into $\mathbb{Z}_{\ge 0}^2$ gives
$g_N \le \sqrt{2} \|u_1\| \ll 2^{N/2}$, so $2^N / g_N \gg 2^{N/2}$. If $u_1$
has mixed signs, its $90^\circ$ rotation gives a strictly positive pair
$(u_N, q_N)$ with $u_N \equiv r_N q_N \pmod{2^N}$ and $\|(u_N, q_N)\| = \lambda_1(D_N)$.
We claim $\lambda_1(D_N) \to \infty$ along all mixed-sign $N$: if
$\lambda_1(D_N) \le B$ on an infinite subsequence, then for $N > \log_2 B$ we
have $k := v_2(q_N) \le \log_2 B < N$; from $u_N \equiv r_N q_N \pmod{2^N}$ it
follows (both when $v_2(r_N) = 0$ and when $v_2(r_N) \ge 1$) that $2^k \mid u_N$,
so $(u'_N, q'_N) := (u_N / 2^k, q_N / 2^k)$ is a positive pair in $[1, B]^2$
with $q'_N$ **odd** satisfying $u'_N \equiv r_N q'_N \pmod{2^{N - k}}$ with
$N - k \to \infty$. By pigeonhole some fixed odd-denominator positive rational
$u'/q'$ repeats infinitely often and therefore follows the entire tape, a
contradiction. Hence $\lambda_1(D_N) \to \infty$, and Gauss reduction rounds to
a positive vector in $D_N$ of norm $O(2^N / \lambda_1(D_N))$, giving
$2^N / g_N \gg \lambda_1(D_N) \to \infty$.

### Part (b3): Golden phase-zero exact small minima and moving-anchor signed bound

For $\eta = (\sqrt{5} - 1)/2$ and $t \in \mathbb{Z}$, $g(t) := \lfloor t\eta \rfloor = (\lfloor \sqrt{5 t^2} \rfloor - t)//2$
because $5 t^2$ is never a square for $t \neq 0$, so
$\lfloor (\sqrt{5} t - t)/2 \rfloor = (\lfloor \sqrt{5 t^2} \rfloor - t)//2$
(noting $\lfloor \sqrt{5 t^2} \rfloor \equiv t$ or $t + 1 \pmod 2$). From
$F_k \eta - F_{k - 1} = (-1)^{k - 1} \eta^k$ ($F_1 = F_2 = 1$),
$\epsilon_{j + F_k} - \epsilon_j = U(j + 1) - U(j)$ with
$U(j) = g(j + F_k) - g(j) - F_{k - 1} \in \{0, \pm 1\}$ changing only when
$j\eta$ falls within $\eta^k$ of an integer. For $0 < t < F_k$ and nearest
integer $a$ to $t\eta$, the algebraic norm identity
$|(t\eta - a)(t(-1 - \eta) - a)| = |a^2 + a t - t^2| \ge 1$ and
$|t(-1 - \eta) - a| = |-t\sqrt{5} - (a - t\eta)| \le \sqrt{5} t + 1/2$ yield
$\|t\eta\| \ge 1/(\sqrt{5} t + 1/2)$, bounding the number of defects per stride
$F_k$ by $O(1)$. Direct floor evaluation on $5 \le j < 5 + 3 F_k$ gives the
exact mismatch sets $\{7, 8\}, \{12, 13\}, \{20, 21\}$ for $F_k = 5, 8, 13$.

**Exact small Euclidean minima.** For a local CRT lattice
$\{(v, q) : v \equiv \rho q \pmod M\}$ of determinant $M = 3^B 2^L$, any
primitive lattice vector $v_1$ with $\|v_1\|^2 < M$ is strictly shortest up to
sign (since any independent vector $v_2$ satisfies $\|v_1\| \|v_2\| \ge |\det(v_1, v_2)| \ge M$,
forcing $\|v_2\| > \|v_1\|$). Direct verification of the congruence, primitivity
(coprime $(w, m)$ coordinates in the lattice basis), and $\|v_1\|^2 < M$
certifies all four exact shortest vectors:

- $(d, J) = (4, 1)$ ($L = 23, B = 0$): $(-112, 16)$, norm$^2 = 12{,}800 < 2^{23}$;
- $(d, J) = (4, 2)$ ($L = 46, B = 0$, $(w, m) = (32, 11)$): $(8{,}239{,}456, 1{,}219{,}680)$, norm$^2 < 2^{46}$;
- $(d, J) = (4, 3)$ ($L = 77, B = 0$, $(w, m) = (2{,}918{,}015, 1{,}003{,}888)$): $(-19{,}393{,}463{,}883, 221{,}324{,}816{,}029)$, norm$^2 < 2^{77}$;
- $(d, J) = (5, 1)$ ($L = 23, B = 16$, $(w, m) = (61, 36)$): $(-5{,}115{,}905, 5{,}299{,}639)$, norm$^2 < 2^{23} 3^{16}$.

**Moving-anchor signed lower bound.** Let $(v, q) \neq (0, 0)$ satisfy the
local CRT congruences at anchor $d$ with at least two future $W_e$-stages of
depths $e = e_d, e' = e_{d+1}$ ($e, e' \ge 3$). One inverse step of (1) gives
$2^{3 e + 4} \mid Y_d = v + 7 q$.

- If $Y_d \neq 0$, then Cauchy–Schwarz gives
  $2^{3 e + 4} \le |v + 7 q| \le \sqrt{50} \|(v, q)\|$, so
  $\|(v, q)\| \ge 2^{3 e + 4}/\sqrt{50}$.
- If $Y_d = 0$, then (1) gives
  $Y_{d+1} = (13/2 - 2(3/2)^e) q = \frac{13 \cdot 2^{e - 2} - 3^e}{2^{e - 1}} q$.
  For $e \ge 3$, $13 \cdot 2^{e - 2} - 3^e$ is odd and nonzero, while the next
  stage forces $2^{3 e' + 4} \mid Y_{d+1}$. Hence $2^{e - 1 + 3 e' + 4} \mid q$
  with $q \neq 0$ (if $q = 0$ then $v = -7 q = 0$, impossible), giving
  $\|(v, q)\| \ge |q| \ge 2^{e + 3 e' + 3}$.

For bounded jitter $e_t = t + O_B(1)$, both cases give
$\log_2 \lambda_1 \ge 3 d - O_B(1)$ uniformly on the full signed CRT lattice
(in particular at golden phase $\phi = 0$ with $d = 4 + \lfloor (\log_2 J)^{1/3} \rfloor$).

### Negative controls and varying-denominator lifts

On the five native cycles $(-5, 3)$, $(-17, 11)$, $(23/5, 5)$, $(187/5, 27)$,
and $(3811/29, 65)$ (signed carry $q \in \{-1, -1, 5, 5, 29\}$), sampling full
native periods gives identical rows so the stage determinant, rung determinant,
shifted $6$-column determinant, return difference, and repeated-word form all
vanish; the native CRT lattices ($2$ past laps, $3$ future laps) have exact
$\lambda_1^2 = u^2 + q^2 \in \{26, 290, 554, 34{,}994, 14{,}524{,}562\}$;
transplanting the first-pair filter $(128, -360, 243)$ gives
$11(u + 7 q) \in \{-22, 110, 638, 2{,}442, 44{,}154\}$, none divisible by
$2^{27}$; and chronological stride-$5$ physical minors mod $11$ equal
$0, 0, 0, 7, 1$ (refuting $C_{4, 5}$ divisibility without the polynomial-bank
hypothesis). Conversely, on any finite $T$-bit word, choosing $q = 5^{T + 1}$
and $u = q + ((q r - q) \bmod 2^T) + 2^T \mathbf{1}_{5 \mid \dots} \in [q, 2 q]$
yields reduced $\mathbb{Z}[1/5]$ lifts at bounded real value $u/q \in [1, 2]$
that realize the exact prefix while satisfying every divisibility and height
inequality through numerator/denominator growth. $\blacksquare$
