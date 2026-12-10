---
name: theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_proof
desc: |
  Zero-import proof of L13771: width-dependent plateau Siegel filter giving
  log_2 H >> d^2/(w + 1) across c in {1, -1, 5} (sharp X_0 >= 8 q on c = -1);
  Gauss-reduced positive-cone certificates for all 1,344 period-6/7/8 prefixes
  (min 777 at N = 1560, max 827); lifted degree-1 Farkas negative certificate
  for K_v <= -0.55594969... and Pade/envelope obstructions; plus sharp [1/4, 1)
  true-trough correction, depth-7 floor, and 3-carry zero-det controls.
tags: []
sources: []
created: 2026-12-10T07:18:00Z
updated: 2026-12-10T07:18:00Z
---

# theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_proof

[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|..]]

***

Every proof below is wholly zero-import (self-contained exact algebra,
pigeonhole elimination, lattice reduction, and telescoping identities). It
builds on the excursion-word setup of
[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742]],
the single-phase stride objective and local Siegel framework of
[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752]],
and the bounded-depth Hankel/periodic-stretch benchmarks of
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753]].

## Proof of (a): Width-dependent bounded-depth plateau theorem

Fix $c \in \{1, -1, 5\}$, positive odd $q$, and stage depths
$e_i \in [d, d + w]$ ($0 \le i < 4 k$) with $w = o(d)$,
$k := \lfloor d / [64(w + 1)] \rfloor$, and $m := 3 k$. Put $b := 27/16$,
$r := 16/27$, $C := 3/2$, $h_0 := 8/3$, $\alpha_0 := \log_2 b = 0.7548875021634685...$,
and center $Y_i := X_i + 7 c q$.

**Step 1 (Centered stage law and $k$-step inversion).** On $W_e = 10(110)^e 1^e 0$,
the head `10` sends $X$ to $R = (3 X + c q)/4$ satisfying
$R + 5 c q = \frac{3}{4}(X + 7 c q) = \frac{3}{4} Y$. Each `110` multiplies
$R + 5 c q$ by $9/8$; after $e$ copies, $R_e + 5 c q = \frac{3}{4}(9/8)^e Y$,
so $R_e + c q = \frac{3}{4}(9/8)^e Y - 4 c q$. Each of the $e$ trailing `1`s
multiplies $(X + c q)$ by $3/2$, reaching
$O_e + c q = (3/2)^e [\frac{3}{4}(9/8)^e Y - 4 c q] = \frac{3}{4} b^e Y - 4 C^e c q$.
Finally, the trailing `0` halves $O_e$, giving

$$
Y_{i + 1} = X_{i + 1} + 7 c q = \frac{O_e}{2} + 7 c q
= h_0^{-1} b^{e_i} Y_i + \left(\frac{13}{2} - 2 C^{e_i}\right) c q.
$$

Inverting this recurrence $k$ times starting from each cut $i \in \{0, \dots, m\}$
expresses $Y_i$ as a terminal term plus $2 k$ forcing terms:

$$
Y_i = h_0^k r^{\sum_{a = 0}^{k - 1} e_{i + a}} Y_{i + k} +
  c q \sum_{l = 1}^k h_0^l r^{l d} \left(2 C^d r^{U_{i, l}} C^{v_{i + l - 1}} - \frac{13}{2} r^{U_{i, l}}\right),
$$

where $v_j := e_j - d \in [0, w]$ and $U_{i, l} := \sum_{a = 0}^{l - 1} v_{i + a} \in [0, l w]$.

**Step 2 (Siegel box annihilation of all $2 k$ forcing rows).** Removing the
$i$-independent scalars $c q h_0^l r^{l d} \cdot (2 C^d)$ and
$-c q h_0^l r^{l d} \cdot (13/2)$ leaves $2 k$ forcing rows over
$0 \le i \le m = 3 k$, with entries $r^{U_{i, l}}$ and
$r^{U_{i, l}} C^{v_{i + l - 1}}$ at level $1 \le l \le k$. Multiplying both
level-$l$ rows by $27^{l w} 2^w$ clears all denominators and yields nonnegative
integers bounded by $N := 27^{k w} 3^w$ (including $w = 0$, where $N = 1$).
Set $A := 2(m + 1) N + 1 \ge 3$ and $J := A^2$. As $z$ ranges over the
$(J + 1)^{3 k + 1}$ integer vectors in $[0, J]^{3 k + 1}$, the image of the
$2 k$ scaled integer forcing rows lies in a box of at most
$[2(m + 1) N J + 1]^{2 k} = (A^3 - A^2 + 1)^{2 k} < (A^3)^{2 k} = J^{3 k} < (J + 1)^{3 k + 1}$
points. By the pigeonhole principle, subtracting two colliding vectors yields
a nonzero integer vector $z \in [-J, J]^{3 k + 1}$ annihilating all $2 k$
forcing rows.

**Step 3 ($2$-adic divisibility, growth, last-term dominance, and height floor).**
By construction, $Z := \sum_{i = 0}^m z_i Y_i$ equals
$\sum_{i = 0}^m z_i h_0^k r^{\sum_{a = 0}^{k - 1} e_{i + a}} Y_{i + k}$. Since
$h_0 = 8/3$ and $r = 16/27$, every summand has $2$-adic valuation at least
$3 k + 4 \sum_{a = 0}^{k - 1} e_{i + a} \ge 4 k d + 3 k > 4 k d$ with odd
denominators, and $Z \in \mathbb{Z}$, so $2^{4 k d} \mid Z$.

Now verify positivity and one-step growth bounds for large $d$:

- For $c \in \{1, 5\}$, $X_i > 0 \implies Y_i > 7 c q$, so
  $(13/2 - 2 C^{e_i}) c q > -\frac{2}{7} C^{e_i} Y_i$ and
  $Y_{i + 1}/Y_i \ge b^{e_i}(\frac{3}{8} - \frac{2}{7}(8/9)^{e_i}) \ge b^d / 12$
  (already for $d \ge 1$) and $Y_{i + 1}/Y_i \le \frac{3}{8} b^{d + w} + \frac{13}{14} < 16 b^{d + w}$.
  Moreover, for $c > 0$, the exact same ratio bounds hold on each positive
  generating ray $(X_0, q) = (1, 0)$ and $(0, 1)$ (on the second ray the
  starting state is formal with $Y_0 = 7 c > 0$).
- For $c = -1$ with $X_0 \ge 8 q$, we have $Y_0 = X_0 - 7 q \ge q > 0$, and
  for $d \ge 3$ the forcing term $(2 C^{e_i} - 13/2) q > 0$ is strictly
  positive; induction gives $Y_i \ge q$ and
  $b^d/12 < \frac{3}{8} b^d \le Y_{i + 1}/Y_i \le (\frac{3}{8} + 2(8/9)^d) b^{d + w} < 16 b^{d + w}$.
  (Sharpness: at $X_0 = 6 q, c = -1, d = 20$, $Y_0 = -q < 0$ drives $Y_1 < 0$.)

With $k = \lfloor d / [64(w + 1)] \rfloor$ and $w = o(d)$, the coefficient
budget obeys

$$
\log_2 J \;\le\; 2 k w \log_2 27 + 2 w \log_2 3 + O(\log(d + 2))
\;\le\; \frac{2 \log_2 27}{64} d + o(d) < 0.1486 d + o(d) < \frac{d}{2}
$$

for all sufficiently large $d$, whereas
$\log_2(b^d / 12) = 0.7548875... d - \log_2 12 > d/2$. Orient the last nonzero
coordinate $z_{i_*} > 0$. Then the total preceding absolute contribution is at
most $J Y_{i_*} / (b^d / 12 - 1) < Y_{i_*}$, forcing $Z > 0$ strictly (so
$Z \ge 2^{4 k d}$). On the other hand, $|Y_0| \le 36 H$ (covering $c \le 5$),
giving $Z \le (m + 1) J \cdot 36 H (16 b^{d + w})^m$. Taking base-$2$
logarithms with $m = 3 k$, $w = o(d)$, and $d = o(k d)$ yields

$$
\log_2 H \;\ge\; 4 k d - 3 k \alpha_0(d + w) - 12 k - \log_2 J - O(\log d)
= (4 - 3\alpha_0 - o(1)) k d \;\gg\; \frac{d^2}{w + 1}.
$$

If a tape contains infinitely many such windows whose prior source log-price is
$o(d^2 / (w + 1))$, then any fixed positive odd-denominator rational follower
has local window height bounded by its initial height times the prior affine
price, contradicting $\log_2 H \gg d^2 / (w + 1)$ for large $d$.

## Proof of (b): Exhaustive period-$6, 7, 8$ positive-cone certificates

For any prescribed bit string $B = (b_0, \dots, b_{N - 1}) \in \{0, 1\}^N$ and
carry $c \in \{1, -1, 5\}$, the affine shortcut recurrence
$2^j X_j = P_j u + c C_j q$ ($P_j$ odd) uniquely pins the parity cylinder
$u \equiv s q \pmod{2^N}$ where $s := c r_N \bmod 2^N$ and $r_N \bmod 2^N$ is
the carry-$1$ cylinder residue computed sequentially by setting
$(P, C, D, r) = (1, 0, 1, 0)$ and, at each bit $b$, adding $D$ to $r$ iff
$((P r + C)/D) \bmod 2 \neq b$, then updating $(P, C) \leftarrow (3 P, 3 C + D)$
if $b = 1$, and doubling $D$.

Given $M = 2^N$ and $s \in [0, M)$, perform Gauss lattice reduction on the
determinant-$\pm M$ basis $(0, M), (1, -s)$ of the congruence lattice
$\{(a, b) \in \mathbb{Z}^2 : a s + b \equiv 0 \pmod M\}$ to obtain a short
reduced basis $u_0, v_0$ with $|\det(u_0, v_0)| = M$. Setting
$R := \max(|u_{0,0}| + |v_{0,0}|, |u_{0,1}| + |v_{0,1}|)$ and rounding the
exact real basis coordinates of the diagonal target $(R, R)$ to nearest
integers $(i, j)$ gives $(a, b) = i u_0 + j v_0$ within $R/2$ of $(R, R)$ in
each coordinate, so $a > 0$, $b > 0$, and $a s + b \equiv 0 \pmod M$. For any
positive odd-denominator rational follower $(u, q)$ of the prefix,
$a u + b q \equiv (a s + b) q \equiv 0 \pmod M$ and $a u + b q > 0$, forcing
$(a + b)\max(u, q) \ge a u + b q \ge M$, i.e. $\max(u, q) \ge M / (a + b)$.

Running this exact integer certification over all $64 + 128 + 256 = 448$ binary
masks $\epsilon \in \{0, 1\}^p$ ($p \in \{6, 7, 8\}$) and all three carries
$c \in \{1, -1, 5\}$ on $W_{e_4} \cdots W_{e_{27}}$ ($e_t = t + \epsilon_{t \bmod p}$)
in [evidence/main.py](evidence/main.py) directly checks $a > 0, b > 0$,
$a s + b \equiv 0 \pmod{2^N}$, and bit-by-bit parity replay at $q = 7$ on all
`1,344` instances, confirming $\lfloor \log_2 \lfloor M / (a + b) \rfloor \rfloor \in [777, 827]$
with minimum `777` attained at the all-zero mask ($N = 1560$ bits) on every
period $p \in \{6, 7, 8\}$.

## Proof of (c): Lifted degree-$1$ Farkas negative certificate & Padé / envelope obstructions

### Part (c1): Exact lifted degree-$1$ Farkas negative certificate

From `L13752(a2)`, the formal-history single-phase stride objective is

$$
K_v(r, s, x) = C_0\left(x + \frac{R}{3}\right) + \frac{1}{6} - \frac{\beta}{24} +
  \frac{\beta r}{54} - \frac{\alpha_0}{2}\left(x^2 + R x + \frac{R^2}{3}\right) + \beta z,
$$

where $R = r + s$, $\beta = 4 + \alpha_0$, $C_0 = 1 + \beta/4 = 2 + \alpha_0/4$,
and $z = (1 - 2 x)_+^3 / [24(1 + 2 r)(1 + 2 s)]$. At $(r, s, x) = (6, 1, 0)$,
$R = 7$ and $z = 1/(24 \cdot 13 \cdot 3) = 1/936$, giving
$K_v(6, 1, 0) = (399 - 586\alpha_0)/78 = -0.5559496957409303... < 0$ (already
certified affinely by $399 - 586\alpha_0 = -81/2 - 586(\alpha_0 - 3/4) < 0$
since $27^4 = 531441 > 524288 = 2^3 \cdot 16^4 \implies \alpha_0 > 3/4$).

Substitute $R = 7 + u$ and $r = 6 + u - (s - 1)$ into $K_v(6, 1, 0) - K_v(r, s, x)$.
Expanding in the lifted monomials $x, x^2, x u, u, s - 1, u^2, 1/936 - z$ gives
the exact polynomial identity

$$
K_v(6, 1, 0) - K_v(r, s, x)
= \left(\frac{7\alpha_0}{2} - C_0\right) x +
  \frac{\alpha_0}{2}(x^2 + x u) +
  \left(\frac{7\alpha_0}{3} - \frac{C_0}{3} - \frac{\beta}{54}\right) u +
  \frac{\beta}{54}(s - 1) +
  \frac{\alpha_0}{6} u^2 +
  \beta\left(\frac{1}{936} - z\right)
$$

(verified symbolically to exact zero difference in `SymPy` in
[evidence/main.py](evidence/main.py)). Because
$27^{25} < 2^{19} \cdot 16^{25}$ certifies $\alpha_0 < 19/25$ alongside
$\alpha_0 > 3/4$:

- $\frac{7\alpha_0}{2} - C_0 = \frac{13}{4}\alpha_0 - 2 > \frac{39}{16} - 2 = \frac{7}{16} > 0$,
- $\frac{7\alpha_0}{3} - \frac{C_0}{3} - \frac{\beta}{54} = \frac{120\alpha_0 - 40}{54} = \frac{20(3\alpha_0 - 1)}{27} > \frac{25}{27} > 0$.

All other coefficients ($\alpha_0/2, \beta/54, \alpha_0/6, \beta$) are
manifestly positive. On $r \ge 6, s \ge 1, x \ge 0$, every variable
$x, x^2, x u, u, s - 1, u^2$, and $1/936 - z$ is nonnegative. Thus the identity
is a degree-$1$ Farkas certificate in the lifted bilinear variables proving
$K_v(r, s, x) \le K_v(6, 1, 0) < 0$ everywhere on the period-$\ge 6$ domain,
precluding any bilinear lift or sequential degree-$1$ Farkas LP compression
from proving $K_v > 0$.

### Part (c2)–(c3): Stage-intercept, Padé, growth-envelope, and Hankel obstructions

1. *Oversized stage intercept & Padé mismatch:* Dividing
   $I_e = 7 \cdot 3^{3 e + 1} - 2^{3 e + 4} 3^e - 2^{4 e + 2}$ by $3^{3 e + 1}$
   gives $7 - \frac{16}{3}(8/9)^e - \frac{4}{3}(16/27)^e$, which is strictly
   increasing in $e$ and equals $5069/2187 > 2.31 > 1$ already at $e = 2$
   (and $I_2 = 5069 > 2187 > 2048 = 2^{11}$). Since $(27/16)^e > 2^{3}/3 = 8/3$
   for all $e \ge 2$, we have $3^{3 e + 1} = 3 \cdot 27^e > 8 \cdot 16^e = 2^{4 e + 3}$,
   proving $I_e > 3^{3 e + 1} > 2^{4 e + 3}$ for every $e \ge 2$. Along any
   hypothetical divergent periodic ramp $e_t = t + O(1)$ with fixed $q$, once
   $X_t > 8 |c| q$ the stage ratio stays within positive constant multiples of
   $b^{e_t}$, summing $e_t = t + O(1)$ to
   $\log_2 X_t = \frac{\alpha_0}{2} t^2 + O(t)$. Any common divisor
   $g = \gcd(X_t, X_{t + 1})$ divides $2^{4 e + 3} X_{t + 1} - 3^{3 e + 1} X_t = c q I_e = 2^{O(t)}$,
   so even the reduced cofactors $X_t/g, X_{t + 1}/g$ retain quadratic
   log-height $\frac{\alpha_0}{2} t^2 + O(t)$ while the native Padé exponents
   $4 e + 3, 3 e + 1$ are linear, violating the linear-headroom hypotheses of
   both prime-free and Chebyshev–Kummer Padé families.
2. *Growth-envelope & Hankel obstructions:* For any $\mu > 1$ and $C \ge 1$,
   pick $H_0 \ge 1/(\mu - 1)$; then $1 + j / H_0 \le (1 + 1/H_0)^j \le \mu^j \le C \mu^j$
   for all $j \ge 0$, so the unbounded linear sequence $H_i = H_0 + i$ obeys
   $H_{i + j} \le C \mu^j H_i$ identically. On a bounded odd-run orbit of cap
   $D_0$, each complete run increases $\log_2(x + 5)$ by at most
   $D_0 \log_2(3/2)$ on all three maps $c \in \{1, -1, 5\}$, which is
   compatible with linear height growth and therefore unexcluded by any scalar
   upper envelope $\mu > 1$. Nor does such a height envelope alter any factor
   in `L13753(a2)`'s fixed-suffix Hankel contraction ratio
   $P^{2 M - a}/q_0^{2 M}$ (threshold $2\ell/(k\log_2 3) - 1 = 0.892789...$ for
   $9/8$), `L13753(a3)`'s Dubickas window, or `L13753(b2)`'s depth-$2$
   periodic-stretch ceiling.

## Proof of (d): Sharp $[1/4, 1)$ true-trough correction and depth-$7$ floor

### Part (d1): Telescoping recurrence and depth-$2$ sharpness across all three maps

Let $x_b + d = 2^{r_b} a_b$ and $x_j + d = 2^{r_j} a_j$ ($r_b, r_j \ge 2$,
$a_b, a_j$ odd positive, $x + d > 0$) be successive true troughs on
$T_d$ ($d \in \{1, -1, 5\}$). The initial $u_b = r_b - 1$ gap-$1$ odd rises
send $x_b$ to the peak $z_0$ satisfying $z_0 + d = 2 \cdot 3^{u_b} a_b$. The
intervening Syracuse contractions $z_{i - 1} \mapsto z_i$ have gaps
$e_1, \dots, e_v \ge 2$ ($v \ge 1$) ending at $z_v = x_j$, obeying
$2^{e_i} z_i = 3 z_{i - 1} + d$, equivalently

$$
2^{e_i}(z_i + d) = 3(z_{i - 1} + d) + d(2^{e_i} - 2).
$$

Setting $S_i := \sum_{h = 1}^i e_h$ ($S_0 := 0, S := S_v$), multiplying by
$3^{v - i} 2^{S_{i - 1}}$, and telescoping over $i = 1, \dots, v$ yields

$$
2^S (x_j + d) = 3^v (z_0 + d) + d \sum_{i = 1}^v 3^{v - i} 2^{S_{i - 1}}(2^{e_i} - 2).
$$

Substituting $x_j + d = 2^{r_j} a_j$ and $z_0 + d = 2 \cdot 3^{u_b} a_b$ and
dividing by $2$ gives $c_* := 2^L a_j - 3^M a_b = \frac{d}{2}\sum_{i = 1}^v 3^{v - i} 2^{S_{i - 1}}(2^{e_i} - 2)$
with $L = S + r_j - 1$ and $M = u_b + v$. Define the normalized correction
$K_i := c_{*, i} / (d \cdot 2^{S_i})$ starting from $K_0 = 0$; the telescoping
sum gives the exact step recurrence

$$
K_i = \frac{1 - 2^{1 - e_i}}{2} + \frac{3}{2^{e_i}} K_{i - 1} \qquad (e_i \ge 2).
$$

For every $e \ge 2$ and every $K \in [0, 1)$, we have
$K' \ge (1 - 2^{-1})/2 + 0 = 1/4$ and
$K' < (1 - 2^{1 - e})/2 + 3 / 2^e = \frac{1}{2} + \frac{2}{2^e} \le 1$, proving
$1/4 \le K_v < 1$ on all three maps. Taking every $e_i = 2$ gives
$K_i = \frac{1}{4} + \frac{3}{4} K_{i - 1}$, with exact closed form
$K_v = 1 - (3/4)^v$ (attaining $1/4$ at $v = 1$ and approaching $1$ as
$v \to \infty$). To realize these sequences physically with depth-$2$ rises on
all three maps, prescribe the shortcut parity word
`(1,) + (1, 0)*v + (1, 1, 0, 1)` (encoding odd gaps $1, 2, \dots, 2, 1$ with
final odd parity): by Terras's bijection, adding arbitrarily large multiples of
the cylinder modulus produces arbitrarily large positive integers on each map
$d \in \{1, -1, 5\}$ having $r_b = r_j = 2$ and exact gap
$c_* = d(4^v - 3^v)$, proving both endpoints $1/4$ and $1$ are sharp.

### Part (d2): Exact global depth-$7$ separation floor and zero-determinant controls

For $x_b + d = 2^{r_b} a_b$ ($r_b \ge 2$), the initial shortcut odd-run length
starting at $x_b$ consists of $r_b - 1$ gap-$1$ odd steps ending at the peak
$z_0$ followed by the odd step out of $z_0$, hence has shortcut odd-run length
$(r_b - 1) + 1 = r_b$ identically. Each subsequent contracting step ($e \ge 2$)
maps $z \mapsto (3 z + d)/2^e \le (3 z + 5)/4 \le z$ whenever $z \ge 5$, so
once every state exceeds $5$ on a divergent tail,
$x_j + d = z_v + d \le z_0 + d = 2 \cdot 3^{r_b - 1} a_b = (3/2)^{r_b - 1}(x_b + d)$.
For $r_b \le 7$, $(3/2)^{r_b - 1} \le (3/2)^6 = 729/64 = 11.390625 < 16$
(whereas $r_b = 8$ gives $(3/2)^7 = 2187/128 = 17.0859375 > 16$), proving that
depth $7$ is the exact global floor below which the $16$-fold fast-endpoint
guard $x_j + d \ge 16(x_b + d)$ cannot fire on the tail of a divergent orbit.

Finally, direct evaluation verifies the three consecutive-run zero-determinant
controls (where consecutive ratios $2^S(y + d)/(3^v(\text{peak} + d))$ are
equal):

- $3x + 1$: $195 \to 55 \to 47$ (both ratios $64/63$, determinant $7 \cdot 7 \cdot 3 - 49 \cdot 3 = 0$);
- $3x + 5$: $975 \to 275 \to 235$ (fivefold scaling of the $+1$ witness, both ratios $64/63$);
- $3x - 1$: $5 \to 5 \to 5$ (repeated complete run in the cycle $5 \to 7 \to 10 \to 5$, equal consecutive ratios).
