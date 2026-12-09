---
name: theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_proof
desc: |
  Complete proof of L13722: zero-import sub-0.32 counting record via
  shared-ratio peeling, beta-integral Pade forms, Newman Tauberian
  theta(x) ~ x, and 38-box cover; L = 6 folded-superdigit tapered
  record via Schlickewei (1977); sharp taper limit and >= 2775/10000
  architecture barrier; exact physical additive energy E_k(l) =
  (2^k + 2)^l and projection floor > 11/40; zero-import Hankel
  determinant power-law centered exceedance > B_D + eps n^(-C_*); and
  six-step grouped uncountability bracket [36/145, 496309/10^6].
tags: []
sources: []
created: 2026-12-08T14:46:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_proof

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|..]]

***

## Standing notation

Set $\lambda := 9/8$, $r := 8/9$, $f := \log\lambda$,
$w := \log(64/9)$, $\ell := \log_8 9$,
$P(x) := \prod_{j \ge 0}(1 - x^{2^j})$ ($P(r) = 0.004427485744\dots$),
$B_D := (9 - P(r))/144 = 0.062469253571\dots$, and
$U(w_0, \dots, w_{b-1}) := \sum_{i < b} w_i 8^i 9^{b - 1 - i}$.

---

## Proof of (a): zero-import sub-`0.32` counting record

### Step 1: shared-ratio reduction across a $3 m$-wide bad interval

A length-$D$ macro word $s \in \{0, 1\}^D$ puts the integer entrance
$h = (x + 5)/2$ in the residue class $-9^{-D} U(s) \pmod{8^D}$; these
$2^D$ classes are distinct by first-digit peeling mod $8$. Let $\mu_D$
be the uniform probability measure on the normalized phases in
$\mathbb{R}/\mathbb{Z}$. Its Fourier magnitude is a product of $D$
factors $|\cos(\pi y)|$, one per digit, and for any interval $I$ of
length $O(1/H)$ the Fejér kernel gives
$\mu_D(I) \ll H^{-1}\sum_{|z| \le H}|\widehat{\mu}_D(z)|$.

Take a large multiple $m$ of $8000$, $k := 1057 m / 1000$,
$D := k + 5 m$, and $H := 8^k$. Partition $[0, D)$ into a left block
$[0, m)$, a right block $[D - k, D)$, and candidate middle blocks
$[D - t, D - t + m)$ for $t \in [t_0, t_1] = [k + m, k + 4 m]$. Call
$t$ *bad* if there exist $w \in [-7, 7]^m \setminus \{0\}$ and
$0 < |v| \le 8^{t - k}$ with

$$9^{D - t + m} v \equiv Y := U(w) \pmod{8^t}. \tag{1}$$

Peeling gives $|Y| \le 7 \cdot 9^m$, $v_2(Y) < 3 m$, and
$v_3(Y) < 2 m$. If every $t \in [t_0, t_1]$ is bad, then consecutive
witnesses obey $8^t \mid (9 v_t Y_{t+1} - v_{t+1} Y_t)$ with
$|9 v_t Y_{t+1} - v_{t+1} Y_t| \le 119 \cdot 8^{t - k} 9^m < 8^t$
(since $9^{1000} < 8^{1057}$), so all ratios $9^{D - t + m} v_t / Y_t$
coincide across $[t_0, t_1]$.

At $t_0 = k + m$ ($D - t_0 + m = 5 m$), put
$h := \lfloor v_3(Y_0) / 2 \rfloor \in [0, m)$ and reduce
$v_0 / (Y_0 / 9^h) = A / B$ ($B > 0$, $\gcd(A, B) = 1$, $B$ odd,
$v_3(B) \le 1$). At $t_1 = k + 4 m$ ($D - t_1 + m = 2 m$), put
$l := \lfloor v_2(Y_1) / 3 \rfloor \in [0, m)$ and
$z_1 := (9^{2 m} v_1 - Y_1) / 8^{t_1} \in \mathbb{Z}$. Equating the
ratios $9^{5 m - h} A / B = 9^{2 m} v_1 / Y_1 = 1 + 8^{t_1} z_1 / Y_1$
yields

$$9^{5 m - h} A - 8^{k + 4 m - l - 1} C_1 = B, \tag{2}$$

where $C_1 := 8 z_1 B / (Y_1 / 8^l) \in \mathbb{Z}$ (exact because
$v_2(Y_1 / 8^l) \le 2$ divides $8$ and the odd part of $Y_1 / 8^l$
divides $z_1 B$). Peeling the $h$ trailing zero digits of $w_0$ and
the $l$ leading zero digits of $w_1$, together with
$B \mid 3\,\mathrm{oddpart}(Y_1) \le 3 |Y_1 / 8^l|$, gives

$$|A| \le 8^m, \qquad B \le 21 \cdot 9^{m - \max(h, l)}, \qquad |C_1| \le 24 |z_1| \ll 9^{2 m} / 8^k. \tag{3}$$

From (2) and (3), $9^{5 m - h} |A| \le 8^{k + 4 m - l - 1} |C_1| + B$
additionally forces the sharpened bound

$$|A| \ll 8^{4 m - l} 9^{-(3 m - h)}. \tag{4}$$

### Step 2: beta-integral Padé forms and $\vartheta(x) \sim x$

For positive integers $r_0, s_0, T_0$ ($r_0 < T_0$), put
$n_0 := T_0 + s_0 - r_0$, $d_0 := T_0 - r_0 - 1$,
$K_0 := (T_0 + s_0)! / (r_0! s_0! d_0!)$, and

$$P(z) := K_0 \int_0^1 (t - z)^{r_0} t^{s_0} (1 - t)^{d_0} \, dt, \qquad (1 - z)^{T_0} Q(z) := K_0 \int_z^1 (t - z)^{r_0} t^{s_0} (1 - t)^{d_0} \, dt.$$

Exact beta integration gives integer coefficients
$P_i = (-1)^i \binom{r_0 + s_0 - i}{s_0} \binom{T_0 + s_0}{i}$ and
$Q_i = \binom{r_0 + s_0 - i}{r_0} \binom{T_0 - r_0 - 1 + i}{i}$, and
$P - (1 - z)^{T_0} Q$ vanishes to exact order $r_0 + s_0 + 1$ at
$z = 0$ (by substituting $t = z u$ in the integral on $[0, z]$). The
cross determinant of the $(r_0, s_0)$ and $(r_0 + 1, s_0 + 1)$ pairs
has degree $\le r_0 + s_0 + 1$ and exact order $r_0 + s_0 + 1$, hence
is nonzero at $z = 1/9$, giving two linearly independent integer
vectors $(V, E)$ where $V = 9^{r_0} P(1/9)$, $W = 9^{s_0} Q(1/9)$, and
$E = 9^{n_0} V - 8^{T_0} W$.

Every prime $p \in (\max(r_0, s_0, T_0 - r_0) + 2, (T_0 + s_0)/2]$
divides $(T_0 + s_0)!$ to order at least $2$ and $r_0! s_0! d_0!$ to
order $0$, while monomial integration loses at most one factor
($T_0 + s_0 + 2 < p^2$), so $p$ divides every coefficient of both
pairs (substituting $t = z + (1 - z) y$ for $Q$). A self-contained
Newman Tauberian argument (Chebyshev $\vartheta(x) = O(x)$ from
$\binom{2j}{j}$, nonvanishing of $\zeta(1 + i t)$ via
$|\zeta(\sigma)^3 \zeta(\sigma + i t)^4 \zeta(\sigma + 2 i t)| \ge 1$
and $\zeta(s) = s/(s - 1) - s\int_1^\infty \{x\} x^{-s-1} dx$, and
contour residue integration of $e^{U z}(1 + z^2 / R^2)/z$ on the
Laplace transform of $e^{-t}\vartheta(e^t) - 1$) yields
$\vartheta(x) \sim x$ with zero external imports. Dividing both pairs
by this prime product saves $(G + o(1)) m$ natural-log units where
$G = (T + s)/2 - \max(r, s, d)$ in normalized coordinates divided by
$m$.

### Step 3: 38-box elimination and Hermite counting

Partition $[0, 1]^2$ into $38$ dyadic rectangles
$[h_-, h_+] \times [l_-, l_+]$ (each with endpoints in
$\frac{1}{64}\mathbb{Z}$, covering all $64 \times 64 = 4096$ cells)
and choose rational normalized Padé degree $r = I/100$ on each box
$(64 h_-, 64 h_+, 64 l_-, 64 l_+, I)$:
`(0,4,0,8,268)`, `(4,8,0,8,272)`, `(0,8,8,16,262)`, `(8,10,0,8,276)`,
`(10,12,0,4,282)`, `(10,12,4,8,276)`, `(8,12,8,16,264)`,
`(12,13,0,8,278)`, `(13,14,0,8,280)`, `(12,14,8,16,268)`,
`(14,16,0,8,280)`, `(14,16,8,16,270)`, `(0,16,16,24,260)`,
`(0,16,24,32,252)`, `(16,18,0,16,274)`, `(18,20,0,16,276)`,
`(20,24,0,16,278)`, `(16,24,16,24,266)`, `(16,24,24,32,258)`,
`(24,28,0,16,280)`, `(24,28,16,24,272)`, `(24,28,24,32,260)`,
`(28,32,0,32,268)`, `(0,32,32,48,248)`, `(0,32,48,64,232)`,
`(32,36,0,32,270)`, `(36,40,0,32,272)`, `(40,48,0,32,278)`,
`(48,56,0,32,284)`, `(56,64,0,32,288)`, `(32,40,32,40,260)`,
`(32,40,40,48,252)`, `(40,44,32,48,260)`, `(44,48,32,48,262)`,
`(32,48,48,64,242)`, `(48,56,32,48,268)`, `(48,56,48,64,248)`,
`(56,64,32,64,256)`.

For $(h/m, l/m) \in [h_-, h_+] \times [l_-, l_+]$, lower the exponents
in (2) to $n_0 = (5 - h_+) m$ and
$T_0 = (1057/1000 + 4 - l_+) m - 1$, absorbing the surplus powers into
$A' := 9^{h_+ m - h} A$ and $C_1' := 8^{l_+ m - l} C_1$ so that
$9^{n_0} A' - 8^{T_0} C_1' = B$. From (3)–(4), the normalized
natural-log heights of $A'$ and $B$ (divided by $m$) are bounded above
up to $o(1)$ by

$$\alpha := \min\bigl\{\log 8 + (h_+ - h_-)\log 9,\ (4 - l_-)\log 8 - (3 - h_+)\log 9\bigr\}, \qquad \beta := \bigl(1 - \max(h_-, l_-)\bigr)\log 9.$$

In normalized degrees $n = 5 - h_+$, $T = 1057/1000 + 4 - l_+$, $r$,
$s = n - T + r$, $d = T - r$, $U = T + s$, and
$C_0 := U\log U - r\log r - s\log s - d\log d - T\log 8$, Stirling's
formula and bounding the remainder integral on $[0, 1/9]$ (via
$u = 9 t$) and the $[1/9, 1]$ integral for $V$ by their interior
maxima show that $\frac{1}{m}\log(|E|/8^{T_0}) \le e + o(1)$ and
$\frac{1}{m}\log(|V|/8^{T_0}) \le v + o(1)$, where

$$e := C_0 + \max_{0 < u < 1}\bigl\{r\log(1 - u) + s\log u + d\log(9 - u)\bigr\}, \qquad v := C_0 + \max_{1/9 < y < 1}\bigl\{r\log(9 y - 1) + s\log y + d\log(1 - y)\bigr\},$$

attained at the unique interior roots of $U u^2 - B_0 u + 9 s = 0$ and
$9 U y^2 - B_0 y + s = 0$ with $B_0 := 10 s + 9 r + d$. Exact rational
enclosure in `evidence/main.py` certifies $\max(e + \alpha, v + \beta) < G$
and $G > 0$ on all $38$ boxes covering all $4{,}096$ cells. Because
$B / 9^{n_0} = o(1)$ and $A' \ne 0$, both reduced pairs satisfy
$|B V - A' E| < 8^{T_0}$ while $8^{T_0} \mid (B V - A' E)$ by (2),
forcing $B V - A' E = 0$ for two linearly independent vectors,
contradiction.

Hence a good middle block exists. For $p = 3$, interpolating $y^{3/2}$
by the degree-$7$ Hermite polynomial agreeing simply at $0, 1$ and
doubly at $\cos^2(j\pi/8)$ ($j = 1, 2, 3$) gives a majorant on $[0, 1]$
(positive $8$th derivative, remainder of sign $y(y - 1)$) with modes in
$[-7, 7]$ and constant coefficient
$b_3 = (1 + 2\sum_{j=1}^3 \cos^3(j\pi/8))/8$,
$-\log_2(b_3)/3 > 412003 / 10^6$. Testing against the periodic tent
$(1 - 2 H \|t\|)_+$ leaves only the constant word on the good middle
block, on the right block (distinct on the $1/H$ grid by first-digit
peeling), and on the left block ($|9^m v - Y| < 8^D$ forces
$9^m v = Y$, excluded by last-digit peeling). Three-factor Hölder
yields counting exponent
$(5 + k/m - 0.412003(2 + k/m))/15 < 31984 / 100000$.

---

## Proof of (b): six-digit tapered record and architecture barrier

### Part (i): $L = 6$ folded-superdigit tapered record (`0.277809`)

For $p \in \{40/13, 20/7\}$ ($2/p_1 + 1/p_2 = 1$), the Fourier
coefficients of $|\cos(\pi y)|^p$ are $I_p a_{|j|}$ where
$I_p = \int_0^1 |\cos(\pi y)|^p\,dy$, $a_0 = 1$, and
$a_{j+1} = a_j (p - 2 j)/(p + 2 j + 2)$ (by integrating the derivative
of $\cos^{p+1} t\,e^{i(2 j + 1) t}$ on $[-\pi/2, \pi/2]$). Expanding
$(1 - \sin^2(\pi y))^{p/2}$ through degree $256$ bounds $I_p$ from
above with exact rational arithmetic, and truncating the Fourier series
at degree $d = 48$ and adding the exact telescoping tail mass
$I_p |a_{49}| (98 + p)/p$ to the constant mode $c_0$ produces a
certified nonnegative degree-$48$ Fourier majorant of $|\cos(\pi y)|^p$.

Multiply this majorant across six frequencies $8^i 9^{5 - i}$
($0 \le i < 6$), combining duplicate integer frequencies before folding
modulo $8^6$. Exact channel-norm bounds ($\sum |c| \le 6/5$, every
mod-$9$ channel norm $\le 1/2$, checked in `evidence/main.py`) ensure
by induction that every intermediate signed integer stays within
`int64` range ($\le 2^{62} < 2^{63} - 1$), with rigorous quantization
and convolution rounding error absorbed into the largest folded bin.
In each nonempty residue class modulo $8^6$, sampling one
representative proportionally to coefficient magnitude with signed
weight equal to the folded class mass $S_b$ preserves the product
majorant in expectation and retains distinct first-superdigit residues
modulo $8^6$.

Use unit scale $s = 6 N$ ($N$ large), a $1$-unit guard, two middle
blocks of $m = 5{,}574{,}065$ units ($35$ equal chunks, cyclic windows
of $8$, inner exponent $q_1 = 35/8$), $k = 4{,}543{,}563$ (so
$H = 8^{k s}$), and four tapered terminal chunks of unit lengths
$(n_1, n_2, n_3, n_4) = (1355125, 1431882, 1512986, 1598684)$ with
unequal projection weights $(w_1, w_2, w_3, w_4) = (35, 33, 32, 30)/130$
and $D = 1 + 2 m + \sum n_j$.

- **Middle-block separation:** A collision on a projected middle block
  starting at $a$ of length $b$ ($t = D s - a$) gives
  $A := 9^{a + b} z \equiv \sum_i Y_i \pmod{8^t}$ with
  $0 < |z| \le 8^t / H$ ($z \ne 0$ by first-superdigit peeling) and at
  most two omitted intervals, each of length $b_i$ after $l_i$
  positions with $Y_i = 8^{l_i} 9^{b - l_i - b_i} U_i$,
  $|U_i| \ll 9^{b_i}$, and $v_2(U_i) < 3 b_i$. Apply published
  **Schlickewei (1977, *Arch. Math.* 29, 267–270)** (journal-only;
  subsumed by claims-checked
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse-Schlickewei (2002)]])
  to the nonzero coordinates $(A, Y_i)$ using coordinate forms at
  $\{\infty, 3\}$ and replacing the $A$-form by $A - \sum_i Y_i$ at
  $2$ (determinant $1$ at each place). The product is
  $\ll 9^{\sum b_i} / H$, exponentially small in $s$ by
  $(27 m / 35)\log 9 < k \log 8$, with height $\exp(O(s))$. Any
  recurring rational hyperplane cannot involve $A$ (since
  $|A| / \max |Y_i| \gg 9^s \to \infty$), and two remaining $Y_i$
  cannot have fixed ratio because their $2$-adic valuations are
  separated by $3$ times the intervening kept chunk length.
- **Terminal-chunk separation:** On terminal chunk $j$ preceded by $u$
  omitted digits and followed by $v$ omitted digits (so $u, v$ are
  multiples of $s$), reducing the address-difference congruence modulo
  $8^{b - v}$ eliminates the trailing omitted block identically and
  yields $A := 9^{a + u} z \equiv Y \pmod{8^{b - v}}$ with
  $|Y| \ll 9^u$. If $Y = 0$, then $8^{b - v} \mid z$ contradicts
  $|z| \le 8^b / H < 8^{b - v}$ (as $8^v < H$). For $Y \ne 0$, the same
  two-coordinate Schlickewei system at $\{\infty, 2, 3\}$ has product
  $\ll 9^u 8^v / H$, exponentially small by $u \log_8 9 + v < k s$ on
  all four chunks (checked via $1026 u_{\mathrm{unit}} + 971 v_{\mathrm{unit}} < 971 k$
  and $9^{971} < 8^{1026}$), while $|A / Y| \gg 9^a \to \infty$ rules
  out every fixed rational line.

Both separation bounds are uniform over sampling realizations, so each
projection separates with bounded multiplicity. Applying inner and
outer Hölder and exact rational evaluation of all five folded $L = 6$
norms in `evidence/main.py` certifies

$$\frac{D + \frac{2 m}{6 p_1}\log_2 \|S(p_1)\|_{35/8} + \sum_{j=1}^4 \frac{n_j}{6 p_2}\log_2 \|S(p_2)\|_{1/w_j}}{3(D - k)} < \frac{277809}{10^6},$$

giving $N(X) \ll X^{277809 / 10^6}$.

### Part (ii): sharp taper limit and `> 2775/10000` architecture barrier

Assume $q > 1$ and $k > 0$. If $n \le k$, then
$n / k \le 1 < (\ell^q - 1)/(\ell^q - \ell)$ immediately (since
$\ell > 1$ and $q > 1$). Suppose $n > k$. A terminal projection
keeping an interval ending at $e \in [0, n]$ of length $g$ obeys
$\ell(e - g) + (n - e) \le k$, i.e.
$g \ge (n - k + (\ell - 1) e)/\ell$. Because $n - k > 0$, the density
$(n - k + (\ell - 1) x)^{-1}$ is positive and strictly decreasing on
$[0, n]$, assigning every projection mass at least
$\int_{e - g}^e (n - k + (\ell - 1) x)^{-1}\,dx \ge \frac{\ln\ell}{\ell - 1}$.
Averaging over uniform kept weight $1/q$ and comparing to
$\int_0^n (n - k + (\ell - 1) x)^{-1}\,dx = \frac{1}{\ell - 1}\ln\frac{\ell n - k}{n - k}$
gives $(\ell n - k)/(n - k) \ge \ell^q$, i.e.
$n / k \le (\ell^q - 1)/(\ell^q - \ell)$.

For the architecture barrier, test any finite nonnegative trigonometric
majorant $S$ against a dual test kernel
$K(x) = \sum_{|j| \le d} w_{|j|} e^{2\pi i j x}$ satisfying $K \ge 0$,
$w_0 = 1$, $d \le 4$, and nonnegative Fourier weights $w_j \ge 0$
(explicitly, the $24$ kernels $1 + 2(i/40)\cos(2\pi x)$ for
$0 \le i \le 20$ and the degree-$2, 3, 4$ Fejér kernels
$w_j = 1 - j/(d + 1)$). Backward peeling modulo $9$ ($2 d \le 8 < 9$)
makes the $L$-fold Fourier product $\prod_{i < L} K(8^i 9^{L - 1 - i} x)$
collision-free, so its dual $\ell^{1/t}$-norm factors exactly.
Conditioning backwards on the $9$ cosets $x + j/9$ yields, for every
$1 \le p_0 \le p$ ($s = 1/p$, kept weight $\lambda_0 = 1 - t$),

$$g := (L p)^{-1}\log_2 \|S\|_{1/\lambda_0} \;\ge\; \frac{1}{p_0}\log_2 \inf_x \frac{1}{9}\sum_{j=0}^8 K(x + j/9) f(x + j/9)^{p_0} - s h_K(1 - \lambda_0),$$

where $h_K(t) = t\log_2(1 + 2\sum_{j=1}^d |w_j|^{1/t})$ (with
$|w_j| = w_j \ge 0$ on our $24$ test kernels), alongside the trivial
bound $g \ge -3 s(1 - \lambda_0)$ from $S(0) \ge 1$. For $p_0 \le 16$,
the $9$-lift infimum is bounded below by its constant mode minus the
exact signed mode-$9$ alias and the grouped mode-$\ge 18$ tail
$(2\sum_{j=0}^d w_j - 1)(|a_l| + |a_{l+1}|(2 l + 2 + p_0)/(18 p_0))$
at $l = 18 - d$. Setting $\sigma = 111/400 = 2775/10000$,
$V = 1 - 3\sigma$, $\beta = 1647/2000$, and $\ell_0 = 5283/5000 < \ell$
($9^{5000} > 8^{5283}$), exact rational dyadic subdivision in
`evidence/main.py` certifies:

- $V + g + \beta\ell_0 s t > 0$ on all $(s, t) \in [0, 1]^2$, so all
  ordinary blocks contribute residual $> -\beta k(1 - w)$ (where $w$ is
  the terminal outer weight);
- $3\sigma k + \sum_j n_j (V + g_j) > \beta k (1 - w)$ across all
  $w \in [0, 1]$ and all chunk counts $d \ge 1$ ($d = 1$ trivial,
  $d = 2 \dots 6$ via Lagrangian multipliers $z$ on $\sum w_j = 1$ at
  the unique tight geometric vertex with $\ell_0$, $d \ge 7$ via the
  $7$-chunk length cap and constant kernel).

Summing ordinary and terminal residuals yields
$D + \sum b_r g_r > 3\sigma(D - k)$, proving the barrier.

---

## Proof of (c): exact physical additive energy and projection floor

First-digit peeling modulo $8$ shows that distinct signed difference
words in $\{-1, 0, 1\}^l$ map to distinct residues modulo $8^l$. A
difference word with $z$ zeros occurs in $2^z$ ordered pairs, so

$$E_k(l) \;=\; \sum_{z=0}^l \binom{l}{z} 2^{l - z} (2^z)^k \;=\; (2^k + 2)^l$$

both modulo $8^l$ and over $\mathbb{Z}$. For the two-group variational
floor, Gibbs's inequality $\log_2(2^k + 2) \ge p k + (1 - p) + H_2(p)$
evaluated at $p = p_c$ (solving $(2 - c)(1 + H_2(p_c)) = 2 p_c$) gives
$p_c k + (1 - p_c) + H_2(p_c) = \frac{p_c}{2 - c}((2 - c) k + c)$,
proving $\sigma(c) = p_c / (3(2 - c))$. At $c = 1$,
$40^{40} > 2^{26} 33^{33} 7^7$ forces $p_1 > 33/40$ and hence
$\sigma(1) > 11/40$. For the complete-frequency lower bound,
conditioning on $h \bmod 8^{D - 1}$ averages the first cosine factor
over $8$ translates by $j/8$; concavity between grid points minimizes
the average at $\frac{1}{8}\sum_{j=0}^7 \sin(\pi j/8) = \cot(\pi/16)/8 > 5/8$,
and induction over $D$ gives
$\mathbb{E}_{h \bmod 8^D} |\widehat{\mu}(q h)| \ge (\cot(\pi/16)/8)^D$.

---

## Proof of (d): power-law centered exceedance and uncountability bracket

### Part (i): zero-import power-law centered exceedance

Suppose $\|\theta \lambda^i\| \le B_D + \varepsilon i^{-C_*}$ for all
$i \ge i_0$ (large enough that $|e_i| < 1/16$). Putting
$m_i = \operatorname{round}(\theta \lambda^i)$,
$e_i = \theta \lambda^i - m_i$, $s_i = \mathbf{1}_{e_i < 0}$,
$h_i = 8 m_i - s_i$, $a_i = 1 - 2 s_i$, and
$F_i(x) = a_i \sum_{j \ge 0} a_{i+j} x^j$ gives
$8 h_{i+1} = 9 h_i + s_i$,
$8\theta\lambda^i - h_i = \frac{1}{9}\sum_{j \ge 0} s_{i+j} r^j \in [0, 1]$,
and $|e_i| = (9 - F_i(r))/144$. Equal length-$L$ factors at $i < j$
force $8^L \mid (h_j - h_i)$ with $h_j \ne h_i$ (equality would make
the trajectory periodic, contradicting $h_t \to +\infty$), hence

$$A L \le j + C_\theta, \qquad A := \frac{\log 8}{f} = 17.654847\dots > 16. \tag{5}$$

In particular, the sign tail is aperiodic (never eventually constant
or eventually alternating).

**Thue–Morse pairing lemma.** For the Thue–Morse inflation
$\mu(b) = (b, -b)$ and any sign word $S$, every even suffix obeys
$F_{2 i}^{\mu(S)}(x) = (1 - x) F_i^S(x^2)$, while every odd suffix
groups subsequent pairs into $\pm(x^{2m+1} - x^{2m+2})$ and satisfies
$F_{2 i + 1}^{\mu(S)}(x) \ge 1 - \sum_{m \ge 0}(x^{2m+1} - x^{2m+2}) = 1/(1 + x) > P(x)$
for $x \in (0, 1)$. By induction, every suffix of the Thue–Morse sign
word $t$ satisfies $F_h^{\mathrm{TM}}(x) \ge P(x)$. Now suppose an
aperiodic tail $(a_i)_{i \ge v}$ satisfies
$F_i^a(x) \ge (1 - \delta) P(x)$ for all $i \ge v$ with
$0 \le \delta < x^6$. No normalized suffix of $a$ can first fall
lexicographically below $t = +--+-++-\dots$ at an index $h \le 6$: if
$a_j = t_j$ for $j < h$ and $a_h = -1 < +1 = t_h$, then
$P(x) - F_0^a(x) = x^h(F_h^{\mathrm{TM}}(x) + F_h^a(x)) \ge x^h(2 - \delta) P(x) > x^6 P(x) > \delta P(x)$,
contradiction. Hence the normalized prefixes `+---`, `+--+--`, and
`+--+-+-` are forbidden (first downward mismatches at $h = 3, 5, 6$).
Let $l \ge 1$ be the length of the initial constant run at $v$
($a_v = \dots = a_{v + l - 1} \ne a_{v + l}$). Because the tail is
not eventually alternating, there is a least index $p \ge v + l$ with
$a_p = a_{p + 1}$. Minimality of $p$ forces $a_{p - 1} \ne a_p$, so
the suffix from $p - 1$ begins with normalized `+--`. Since `+---`,
`+--+--`, and `+--+-+-` are forbidden, the next equal adjacent pair
$(p', p' + 1)$ after $(p, p + 1)$ must occur at $p' = p + 2$
(`+--++`) or $p' = p + 4$ (`+--+-++`), with $a_{p' - 1} \ne a_{p'}$.
By induction, every equal adjacent pair $(q, q + 1)$ with
$q \ge v + l$ satisfies $q \equiv p \pmod 2$. Choosing
$v' \in \{v + l, v + l + 1\}$ with $v' \equiv p + 1 \pmod 2$, no pair
$(a_{v' + 2 j}, a_{v' + 2 j + 1})$ ($j \ge 0$) can be equal, so the
tail from $v'$ onward equals $\mu(b)$ for a sign word $b$ satisfying
$F_j^b(x^2) = F_{v' + 2 j}^a(x)/(1 - x) \ge (1 - \delta) P(x^2)$ for
all $j \ge 0$.

Iterating this pairing at block scale $m = 2^i$ (start $v$), the
initial constant run of $l$ equal $m$-blocks gives a length-$(l - 1) m$
match at starts $v$ and $v + m$, so (5) gives
$A(l - 1) m \le v + m + C_\theta$ and hence
$v' \le v + (l + 1) m \le (1 + 1/A) v + O_\theta(m)$. Take an
arbitrarily large dyadic $M = 2^k$ and put
$N := \lfloor c \exp(2 w M) \rfloor$. Starting at $\lceil N^{2/3} \rceil$,
the relative error $144 \varepsilon i^{-C_*} / P(r)$ is
$O(\exp(-2 f M)) \ll r^{3 M / 2}$, executing $k - 1$ pairings to land
at an aligned $(M/2)$-block start $\le N^{2/3} M^{O(1)} = o(N)$.
Advancing along that $(M/2)$-grid to the first block start in
$[N, N + M/2)$, the relative error on $i \ge N$ obeys
$\frac{144}{300}(c / (2 N))^{C_*} < r^{3 M} = (r^{M/2})^6$, executing
the $k$-th pairing and yielding an aligned $M$-block start
$n \in [N, 2 N]$ (all subsequent $M$-blocks from $n$ onward are
$\pm\mathrm{TM}_k$, valid through arbitrarily long windows including
$H_{2 d - 2}$).

Setting $H_j := 2 h_{n + j M} + 1$, $Q := 8^M$, $L := 9^M$, and
$\alpha := L / Q$ gives

$$Q H_{j+1} = L H_j + D_M b_j \quad (b_j \in \{-1, 1\}), \qquad D_M := \prod_{i < k}(9^{2^i} - 8^{2^i}) \ge d_0 9^M,$$

with $D_M$ odd ($d_0 = P(r)/9$) and
$H_j = 16\theta\lambda^{n + j M} + E_j$ ($|E_j| \le 1$). For
$\Delta_d := \det(H_{i+j})_{0 \le i, j < d}$, right-to-left integer
column operations ($C_j \leftarrow Q C_j - L C_{j - 1}$) and
$\gcd(Q, D_M) = 1$ give $D_M^{d - 1} \mid \Delta_d$, while
bottom-to-top row operations $R_i \leftarrow R_i - \alpha R_{i - 1}$
($i = d - 1, \dots, 1$) factor out $(D_M / Q)^{d - 1}$ directly,
leaving one top row of norm $\le \sqrt{d}(1 + 16\theta\lambda^n \alpha^{d - 1})$
and $d - 1$ sign rows of norm $\sqrt{d}$. Hadamard's inequality yields

$$\frac{|\Delta_d|}{D_M^{d - 1}} \;\le\; Q^{1 - d} d^{d/2}\bigl(1 + 16\theta\lambda^n \alpha^{d - 1}\bigr).$$

Using the exact cancellation $w + 2 f - \log 9 = 0$ and
$c = 1 / (400 \lambda^2)$, the normalized logarithm on
$n \le d \le T := 100 n$ is at most
$f + \frac{1}{2}\log(200 c) + o(1) = -\frac{1}{2}\log 2 + o(1) < 0$,
forcing $\Delta_d = 0$ for all $n \le d \le T$.

Let $1 \le d < n$ be maximal with $\Delta_d \ne 0$, and let $G(S)$ be
the unique monic degree-$d$ shift polynomial annihilating $H$ on shifts
$0, \dots, d - 1$. If $v \le T - 1$ were the first index with
$(G(S) H)_v \ne 0$, applying $G(S)$ to columns $d, \dots, v$ of
$\Delta_{v + 1}$ from right to left would zero the top-right block and
make the bottom-right block anti-triangular with $(G(S) H)_v$ on its
anti-diagonal, contradicting $\Delta_{v + 1} = 0$. Hence $G(S)$
annihilates $H$ through $T - 1$ and $b$ through $T - 2$. Extracting a
nonzero integer relation $R(z) \in \mathbb{Z}[z]$ of degree $\le d$
from cofactors of a maximal independent minor of the $\pm 1$ window
matrix $(b_{i + j})_{0 \le i \le T - 2,\ 0 \le j \le d}$ yields
$\|R\|_1 \le (d + 1) d^{d/2}$, so $\log\|R\|_1 \le (w + o(1)) M n < \log Q^{T - 1}$.

**Annihilator division.** If $R(\alpha) = 0$, then since
$\gcd(Q, L) = 1$, Gauss's lemma writes $R(z) = (Q z - L) R_1(z)$ with
$R_1 \in \mathbb{Z}[z] \setminus \{0\}$. By the reverse triangle
inequality on coefficients, $(L - Q)\|R_1\|_1 \le \|R\|_1$, so
$\|R_1\|_1 \le \|R\|_1 < Q^{T - 1}$. Putting $u_j := (R_1(S) b)_j \in \mathbb{Z}$,
the identity $(R(S) b)_j = Q u_{j + 1} - L u_j = 0$ holds for all
$0 \le j \le T - 2$, giving $Q^{T - 1} u_{T - 1} = L^{T - 1} u_0$ and
hence $Q^{T - 1} \mid u_0$ (as $\gcd(Q, L) = 1$). Since
$|u_0| \le \|R_1\|_1 < Q^{T - 1}$, we obtain $u_0 = 0$ and therefore
$(R_1(S) b)_j = 0$ for all $0 \le j \le T - 1$. Repeating this division
at most $d$ times removes all $(Q z - L)$ factors (stopping at a
nonzero $R$ because $b_j \in \{-1, 1\}$ is not identically zero),
leaving $R \in \mathbb{Z}[z]$ of degree $\le d$ with $R(\alpha) \ne 0$,
$\|R\|_1 \le (d + 1) d^{d/2}$, and $(R(S) b)_j = 0$ for all
$0 \le j \le T - 2$.

Now $K_j := (R(S) H)_j \in \mathbb{Z}$ obeys $Q K_{j+1} = L K_j$ for
$0 \le j \le T - 2$ with
$\log(1 + |K_0|) \le (w + f + o(1)) M n < \log Q^{T - 1}$, forcing
$Q^{T - 1} \mid K_0$ and hence $K_0 = 0$, so $K_{T - 1} = 0$. Yet
$|R(\alpha)| \ge Q^{-d} > Q^{-n}$ makes the main term of $K_{T - 1}$
have log magnitude $\ge (100 f - \log 8 + o(1)) M n$, strictly larger
than the error log magnitude $\le (w + o(1)) M n$ because
$9^{101} > 512 \cdot 8^{100}$, contradiction. Finally
$9^{35} < 8^{33} \cdot 64^2$ certifies $C_* < 1/11$.

### Part (ii): symbolic counterexample and exponential converse

Set $K := 4096$ and $D_0 := 160$, and define the explicit computable
$4{,}096$-bit word $W$ by iterating the 32-bit xorshift generator from
seed $x_0 = 231217$:
$x \leftarrow x \oplus ((x \ll 13) \bmod 2^{32})$,
$x \leftarrow x \oplus (x \gg 17)$,
$x \leftarrow x \oplus ((x \ll 5) \bmod 2^{32})$,
emitting bit $x \bmod 2$ at each step for $K$ steps. Form
$T := 0^K W \mu(W) \mu^2(W) \cdots$ (interpreting bits as signs
$\pm 1$). For $K 2^j \le n < 2 K 2^j$, the suffix from $n$ refines into
aligned $2^j$-blocks of $\mu^j$, so induction on the even/odd suffix
identities of Part (i) gives
$F_n(r) \ge P(r) - r^{2^j}/(1 - r^{2^j}) \ge P(r) - r^{n/8192}/(1 - r^{n/8192})$.
Exact finite verification in `evidence/main.py` certifies that all
$3 K = 12{,}288$ length-$160$ windows starting in $[K, 4 K)$ of
$W \mu(W) \mu^2(W)$ are pairwise distinct ($20 D_0 = 3200 \le K$) and
every length-$160$ window starting in $[K, 2 K)$ contains one of
`000`, `111`, `010101`, `101010` (all forbidden in $\mu^2$). Matches
with first start in $[K, 2 K)$ and second start $\ge 4 K$ therefore
have length $< 160$; for both starts $\ge 2 K$, opposite-parity
matches above $4 K$ alternate and have length $\le 5$, while
equal-parity matches halve to length $\ge \lceil l/2 \rceil$ at halved
starts. Induction gives $l \le j / 20$ for first start $\ge K$ and
$l \le j / 20 + 2 K$ overall. Each finite prefix admits positive
integer realizations by solving $9^l h_0 + U(s) \equiv 0 \pmod{8^l}$.

Conversely, suppose a tape obeys $A l \le j + C_0$ (with fixed
$C_0 \ge 0$) and $F_n(r) \ge P(r)(1 - O(r^{\beta n}))$ eventually for
some $\beta > 6 / (A - 2)$. At any aligned $m$-block start $v$, two of
the first three $m$-blocks coincide (only two block types), forcing
$A m \le v + 2 m + C_0$, i.e. $v + C_0 \ge (A - 2) m$. For large $m$,
the relative error at $v$ is $O(r^{\beta v}) < r^{6 m}$, so pairing
continues indefinitely with next aligned $2 m$-block start $v'$ obeying
$(v' + C_0)/(2 m) \le \frac{1 + 1/A}{2}(v + C_0)/m + 1 + \frac{1}{2 A}$.
Hence $\limsup (v + C_0)/m \le (2 A + 1)/(A - 1) < 3 < A - 2$,
contradiction.

### Part (iii): uncountability bracket `[36/145, 496309/10^6]`

**Lower bound $36/145$.** Suppose $\theta \in E(c)$ with
$0 < c \le 36/145$ (strict inequality $\|\theta\lambda^n\| < c$; for
closed $E(36/145)$ the two-point split at $\theta = 36 \pm 36/145$
yields at most $2$ points per integer and remains countable, while for
every $c < 36/145$ the uniqueness is strict). Write
$m_n = \operatorname{round}(\theta\lambda^n)$,
$t_n = \theta\lambda^n - m_n \in (-c, c)$, and
$d_n = 8 m_{n+1} - 9 m_n = 9 t_n - 8 t_{n+1} \in \mathbb{Z}$. Since
$|d_n| < 17 c \le 612/145 < 5$, we have $d_n \in [-4, 4]$. If two
orbits sharing $m_n$ split at step $n + 1$, their defects differ by a
positive multiple of $8$, forcing $d_L = -4$, $d_H = +4$, and
$m'_{H} = m'_{L} + 1$. Then
$t'_L = (4 + 9 t_n)/8 > (4 - 9 c)/8$ and $t'_H < -(4 - 9 c)/8$, whence

$$d'_L = 9 t'_L - 8 t''_L > \frac{36 - 145 c}{8} \ge 0, \qquad d'_H < 0.$$

Thus $d'_L \ge 1$ and $d'_H \le -1$, giving $2 \le d'_L - d'_H \le 8$,
contradicting $d'_L - d'_H \equiv 9(m'_H - m'_L) \equiv 1 \pmod 8$.
Hence $m_0$ determines $(m_n)_{n \ge 0}$ and
$\theta = \lim_{n \to \infty} r^n m_n$ uniquely (at most countably many
points, separated by $\ge 1 - 2 c$), proving the uncountability radius
is $\ge 36/145$. (Notice $c \le 36/145$ allows the single boundary split
at $\theta = 36 \pm 36/145$ when closed $\le c$ is used; in that
boundary case $t_n = \pm 36/145$ gives $d'_L \ge 0, d'_H \le 0$ and
$d'_L - d'_H = 1$ only at $(d'_L, d'_H) = (1, 0)$ or $(0, -1)$, which
fixes $t'' = \pm 36/145$ and determines each branch uniquely at the
next step, leaving $E(36/145)$ countable.)

**Upper bound $496309/10^6$ and $\dim_H > 5/6$.** Group six
consecutive times with $B := (9/8)^6$, period $P := 8^5$, and
$e := 3691/10^6$ ($1/2 - e = 496309/10^6$). Merging the overlapping
forbidden open bands $r^i(j + 1/2 \pm e)$ ($0 \le i < 6$) across two
periods $[0, 2 P]$ in `evidence/main.py` certifies mean deleted density
$\le d := 44112/10^6$, mean merged-band count $\le \mu := 815047/10^5$,
and exact upper discrepancies $E, J$ such that every interval of length
$v$ has deleted length $\le d v + E$ and meets at most $\mu v + J$
wholly contained bands. Set $u := 8915/10000$, $K := 495/10$,
$A := 10^6$, and $s := \log_B(B u) = 0.837483894236\dots > 5/6$ (as
$B u^6 > 1$).

Start from a closed positive interval of length $A$, and suppose an
open cover of the closed survivor set uses intervals of length $\le 1$
and total $s$-content $< 10^{-7}$. At stage $n \ge 0$, delete the
stage-$n$ forbidden bands (rescaled by $B^{-n}$) together with all
cover intervals of lengths in $(B^{-n - 1}, B^{-n}]$ (count
$\le 10^{-7} B^{(n + 1) s}$, total length $\le 10^{-7} B^s u^n$, each
splitting at most one component). Let $a_n, b_n$ be the surviving
length and component count after stage $n$ (setting $a_j = A, b_j = 1$
for $j < 0$). Because every stage-$n$ deletion occurs inside the
stage-$(n - 7)$ survivor components, the 7-stage ancestor bounds
$a_{n - 7} \le u^{-6} a_{n - 1}$, $b_{n - 7} \le K B^{n - 7} a_{n - 7}$
(using $K A > B^7$ for $n < 7$), $a_{n - 1} \ge A u^n$, and
$10^{-7} B^s / A < 10^{-12}$ give the exact recurrences

$$a_n \ge a_{n - 1} - \bigl(d a_{n - 7} + E B^{-n} b_{n - 7}\bigr) - 10^{-7} B^s u^n \ge \left(1 - u^{-6}\bigl(d + E K B^{-7}\bigr) - 10^{-12}\right) a_{n - 1},$$

$$b_n \le b_{n - 1} + \bigl(\mu B^n a_{n - 7} + J b_{n - 7}\bigr) + 10^{-7} B^{(n + 1) s} \le \left(\frac{K}{B} + u^{-6}\bigl(\mu + J K B^{-7}\bigr) + 10^{-12}\right) B^n a_{n - 1}.$$

Exact rational verification in `evidence/main.py` certifies

$$(1 - u) u^6 > d + E K B^{-7} + 10^{-12}, \qquad K(u - 1/B) u^6 > \mu + J K B^{-7} + 10^{-12}, \qquad K A > B^7,$$

preserving $a_n \ge u a_{n - 1} > 0$ and $b_n \le K B^n a_n$ for all
$n \ge 0$. Nested compactness produces a survivor outside the open
cover, proving $\dim_H \ge s > 5/6$ at $496309/10^6$; adding $1/10^6$
yields strict-supremum $\dim_H > 5/6$ at $496310/10^6$. $\blacksquare$
