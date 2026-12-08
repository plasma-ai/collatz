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
updated: 2026-12-08T14:46:00Z
---

# theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_proof

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|..]]

***

## Standing notation

Set $\lambda := 9/8$, $r := 8/9$, $f := \log\lambda$,
$w := \log(64/9)$, $\ell := \log_8 9$,
$P(x) := \prod_{j \ge 0}(1 - x^{2^j})$ ($P(r) = 0.004427485744...$),
$B_D := (9 - P(r))/144 = 0.062469253571...$, and
$U(w_0, \dots, w_{b-1}) := \sum_{i < b} w_i 8^i 9^{b - 1 - i}$.

---

## Proof of (a): zero-import sub-`0.32` counting record

### Step 1: shared-ratio reduction across a $3 m$-wide bad interval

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

At $t_0 = k + m$, put $h := \lfloor v_3(Y_0) / 2 \rfloor \in [0, m)$
and reduce $v_0 / (Y_0 / 9^h) = A / B$ ($B > 0$, $\gcd(A, B) = 1$,
$B$ odd, $v_3(B) \le 1$). At $t_1 = k + 4 m$, put
$l := \lfloor v_2(Y_1) / 3 \rfloor \in [0, m)$ and
$z_1 := (9^{2 m} v_1 - Y_1) / 8^{t_1} \in \mathbb{Z}$. Equating the
ratios at $t_0$ and $t_1$ yields

$$9^{5 m - h} A - 8^{k + 4 m - l - 1} C_1 = B, \tag{2}$$

where $C_1 := 8 z_1 B / (Y_1 / 8^l) \in \mathbb{Z}$ satisfies
$|A| \le 8^m$, $B \le 21 \cdot 9^{m - \max(h, l)}$, and
$|C_1| \ll 9^{2 m} / 8^k$.

### Step 2: beta-integral Padé forms and $\vartheta(x) \sim x$

For positive integers $r_0, s_0, T$ ($r_0 < T$), put
$n := T + s_0 - r_0$, $d := T - r_0 - 1$,
$K_0 := (T + s_0)! / (r_0! s_0! d!)$, and

$$P(z) := K_0 \int_0^1 (t - z)^{r_0} t^{s_0} (1 - t)^d \, dt, \qquad (1 - z)^T Q(z) := K_0 \int_z^1 (t - z)^{r_0} t^{s_0} (1 - t)^d \, dt.$$

Exact beta integration gives integer coefficients
$P_i = (-1)^i \binom{r_0 + s_0 - i}{s_0} \binom{T + s_0}{i}$ and
$Q_i = \binom{r_0 + s_0 - i}{r_0} \binom{T - r_0 - 1 + i}{i}$, and
$P - (1 - z)^T Q$ vanishes to exact order $r_0 + s_0 + 1$ at $z = 0$.
The cross determinant of the $(r_0, s_0)$ and $(r_0 + 1, s_0 + 1)$
pairs has degree $\le r_0 + s_0 + 1$ and exact order $r_0 + s_0 + 1$,
hence is nonzero at $z = 1/9$, giving two linearly independent integer
vectors $(V, E)$ where $V = 9^{r_0} P(1/9)$, $W = 9^{s_0} Q(1/9)$, and
$E = 9^n V - 8^T W$.

Every prime $p \in (\max(r_0, s_0, T - r_0) + 2, (T + s_0)/2]$ divides
$(T + s_0)!$ to order at least $2$ and $r_0! s_0! d!$ to order $0$,
while monomial integration loses at most one factor ($T + s_0 + 2 < p^2$),
so $p$ divides every coefficient of both pairs. A self-contained Newman
Tauberian argument (Chebyshev $\vartheta(x) = O(x)$, nonvanishing of
$\zeta(1 + i t)$ via $|\zeta(\sigma)^3 \zeta(\sigma + i t)^4 \zeta(\sigma + 2 i t)| \ge 1$,
and residue contour integration of $e^{U z}(1 + z^2 / R^2)/z$ on the
Laplace transform of $e^{-t}\vartheta(e^t) - 1$) yields
$\vartheta(x) \sim x$ with zero external imports. Dividing both pairs
by this prime product saves $(G + o(1)) m$ natural-log units where
$G = (T + s_0)/2 - \max(r_0, s_0, d)$ in normalized coordinates.

### Step 3: 38-box elimination and Hermite counting

Covering $[0, 1]^2$ by $38$ dyadic rectangles $[h_-, h_+] \times [l_-, l_+]$
and bounding $|E|/8^{T m}$ and $|V|/8^{T m}$ by saddle-point roots of
the beta integrand certifies $\max(e + \alpha, v + \beta) < G$ and
$G > 0$ on every box, forcing $B V - A E = 0$ for both independent
pairs, contradiction. Hence a good middle block exists. Pairing the
good middle block, right block, and left block via three-factor Hölder
with the degree-$7$ Hermite majorant of $y^{3/2}$
($b_3 = (1 + 2\sum_{j=1}^3 \cos^3(j\pi/8))/8$,
$-\log_2(b_3)/3 > 412003 / 10^6$) yields counting exponent
$(5 + k/m - 0.412003(2 + k/m))/15 < 31984 / 100000$.

---

## Proof of (b): six-digit tapered record and architecture barrier

### Part (i): $L = 6$ folded-superdigit tapered record (`0.277809`)

Multiply a degree-$48$ Fourier majorant of $|\cos(\pi y)|^p$ at
$(p_1, p_2) = (40/13, 20/7)$ ($2/p_1 + 1/p_2 = 1$) across six
frequencies $8^i 9^{5 - i}$ ($0 \le i < 6$), combining duplicate
frequencies before folding modulo $8^6$. Channel-norm bounds
($\sum |c| \le 6/5$, every mod-$9$ channel norm $\le 1/2$) keep every
intermediate signed integer within `int64` range ($\le 2^{62}$) with
rigorous quantization error absorbed into the largest folded bin.
Sampling one representative per residue class modulo $8^6$ preserves
the majorant in expectation and restores first-superdigit peeling.

Take two middle blocks of $m = 5{,}574{,}065$ units ($35$ chunks,
cyclic windows of $8$, $q_1 = 35/8$), $k = 4{,}543{,}563$, and four
tapered terminal chunks $(1355125, 1431882, 1512986, 1598684)$ with
unequal weights $(35, 33, 32, 30)/130$. On each terminal chunk preceded
by $u$ omitted digits and followed by $v$ omitted digits, reducing the
address-difference congruence modulo $8^{b - v}$ eliminates the
trailing omitted block identically and yields
$9^{a + u} z \equiv Y \pmod{8^{b - v}}$ with $|Y| \le 96 \cdot 9^u$.
Applying published **Schlickewei (1977, *Arch. Math.* 29, 267–270)**
(journal-only; subsumed by claims-checked
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse-Schlickewei (2002)]])
with $u \log_8 9 + v < k s$ on all four chunks and
$(27 m / 35)\log 9 < k \log 8$ on both middle blocks establishes
uniform separation, and evaluating the five folded $\ell^q$-norms gives
$N(X) \ll X^{277809 / 10^6}$.

### Part (ii): sharp taper limit and `> 2775/10000` architecture barrier

A terminal projection keeping an interval ending at $e$ of length $g$
obeys $\ell(e - g) + (n - e) \le k$, i.e.
$g \ge (n - k + (\ell - 1) e)/\ell$. Integrating the decreasing density
$(n - k + (\ell - 1) x)^{-1}$ over $[e - g, e]$ gives mass at least
$\frac{\ln\ell}{\ell - 1}$ per projection; averaging over uniform kept
weight $1/q$ and comparing to $\int_0^n (n - k + (\ell - 1) x)^{-1}\,dx$
gives $(\ell n - k)/(n - k) \ge \ell^q$, i.e.
$n/k \le (\ell^q - 1)/(\ell^q - \ell)$.

For the architecture barrier, take any nonnegative trigonometric kernel
$K(x) = \sum_{|j| \le d} w_{|j|} e^{2\pi i j x}$ ($w_0 = 1$, $d \le 4$).
Backward peeling modulo $9$ ($2 d \le 8 < 9$) makes the $L$-fold
Fourier product collision-free, so its dual $\ell^{1/t}$-norm factors
exactly. Conditioning backwards on the $9$ cosets $x + j/9$ yields for
$1 \le p_0 \le p$ ($s = 1/p$, $\lambda_0 = 1 - t$):

$$g := (L p)^{-1}\log_2 \|S\|_{1/\lambda_0} \;\ge\; \frac{1}{p_0}\log_2 \inf_x \frac{1}{9}\sum_{j=0}^8 K(x + j/9) f(x + j/9)^{p_0} - s h_K(1 - \lambda_0),$$

where $h_K(t) = t\log_2(1 + 2\sum_{j=1}^d w_j^{1/t})$. Setting
$\sigma = 111/400 = 2775/10000$, $V = 1 - 3\sigma$, $\beta = 1647/2000$,
and $\ell_0 = 5283/5000 < \ell$, exact dyadic rational subdivision
certifies $V + g + \beta\ell_0 s t > 0$ on all $(s, t) \in [0, 1]^2$
and $3\sigma k + \sum_j n_j (V + g_j) > \beta k (1 - w)$ across all
terminal outer weights $w \in [0, 1]$ and all chunk counts $d \ge 1$.
Summing ordinary and terminal residuals yields
$D + \sum b_r g_r > 3\sigma(D - k)$.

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
$i \ge i_0$. Putting $m_i = \operatorname{round}(\theta \lambda^i)$,
$s_i = \mathbf{1}_{\theta\lambda^i < m_i}$, $h_i = 8 m_i - s_i$,
$a_i = 1 - 2 s_i$, and $F_i(x) = a_i \sum_{j \ge 0} a_{i+j} x^j$ gives
$8 h_{i+1} = 9 h_i + s_i$ and $|e_i| = (9 - F_i(r))/144$. Equal
length-$L$ factors at $i < j$ force $8^L \mid (h_j - h_i)$ and hence
$A L \le j + O_\theta(1)$ ($A = \log 8 / f$).

Whenever $F_i(x) \ge (1 - \delta) P(x)$ with $\delta < x^6$,
Thue–Morse pairing $\mu(+) = +-$, $\mu(-) = -+$ doubles the block
length while squaring $x$. For arbitrarily large $M = 2^k$ and
$N := \lfloor c \exp(2 w M) \rfloor$, the relative error at $i \ge N$
obeys $144 \varepsilon N^{-C_*} / P(r) < r^{3 M} = (r^{M/2})^6$,
executing $k$ pairings to produce an aligned $M$-block start
$n \in [N, 2 N]$. Setting $H_j := 2 h_{n + j M} + 1$, $Q := 8^M$,
$L := 9^M$, and $\alpha := L/Q$ gives

$$Q H_{j+1} = L H_j + D_M b_j \quad (b_j \in \{-1, 1\}), \qquad D_M := \prod_{i < k}(9^{2^i} - 8^{2^i}) \ge d_0 9^M,$$

with $D_M$ odd and $H_j = 16\theta\lambda^{n + j M} + E_j$ ($|E_j| \le 1$).
For $\Delta_d := \det(H_{i+j})_{0 \le i, j < d}$, right-to-left column
operations give $D_M^{d - 1} \mid \Delta_d$, while bottom-to-top row
operations $R_i \leftarrow R_i - \alpha R_{i - 1}$ ($i = d - 1, \dots, 1$)
factor out $(D_M / Q)^{d - 1}$ directly, leaving one top row of norm
$\le \sqrt{d}(1 + 16\theta\lambda^n \alpha^{d - 1})$ and $d - 1$ sign
rows of norm $\sqrt{d}$. Hadamard's inequality yields

$$\frac{|\Delta_d|}{D_M^{d - 1}} \;\le\; Q^{1 - d} d^{d/2}\bigl(1 + 16\theta\lambda^n \alpha^{d - 1}\bigr).$$

Using the exact cancellation $w + 2 f - \log 9 = 0$ and
$c = 1 / (400 \lambda^2)$, the normalized logarithm on
$n \le d \le 100 n$ is at most $-\frac{1}{2}\log 2 + o(1) < 0$,
forcing $\Delta_d = 0$ for all $n \le d \le 100 n$.

Let $d < n$ be maximal with $\Delta_d \ne 0$. Then the monic
degree-$d$ annihilator of $H$ annihilates $H$ and $b$ through index
$T - 2 = 100 n - 2$. Extracting a nonzero integer relation $R$ of
degree $\le d$ from the $\pm 1$ window matrix of $b$ gives
$\|R\|_1 \le (d + 1) d^{d/2}$. Dividing out any $(Q z - L)$ factors
leaves $R(\alpha) \ne 0$ while $K_j := (R(S) H)_j \in \mathbb{Z}$
obeys $Q K_{j+1} = L K_j$ with $|K_0| < Q^{T - 1}$, forcing
$K_{T - 1} = 0$. Yet $|R(\alpha)| \ge Q^{-n}$ makes the main term of
$K_{T - 1}$ strictly larger than its error term ($9^{101} > 512 \cdot 8^{100}$),
contradiction. Since $9^{35} < 8^{33} \cdot 64^2$, we have $C_* < 1/11$.

### Part (ii): symbolic counterexample and exponential converse

Setting $K = 4096$ and $T = 0^K W \mu(W) \mu^2(W) \cdots$ for a word
$W$ of length $K$ whose length-$160$ windows on $[K, 4 K)$ are distinct
and contain forbidden $\mu^2$-factors (`000, 111, 010101, 101010`),
the even-suffix identity $F_{2 i}^{\mu(S)}(x) = (1 - x) F_i^S(x^2)$
and odd-suffix bound $F_{2 i + 1}^{\mu(S)}(x) \ge 1/(1 + x) > P(x)$
yield $F_n(r) \ge P(r) - r^{n/8192}/(1 - r^{n/8192})$ while maintaining
$l \le j / 20 + 2 K$. Conversely, if $F_n(r) \ge P(r)(1 - O(r^{\beta n}))$
with $\beta > 6 / (A - 2)$, repeated pairing drives
$\limsup (v + C_0)/m \le (2 A + 1)/(A - 1) < 3 < A - 2$, contradicting
$v \ge (A - 2) m - O(1)$.

### Part (iii): uncountability bracket `[36/145, 496309/10^6]`

Grouping six consecutive times with $B = (9/8)^6$, period $P = 8^5$,
and $e = 3691/10^6$ ($1/2 - e = 496309/10^6$), merging overlapping
forbidden open bands $r^i(j + 1/2 \pm e)$ ($0 \le i < 6$) across two
periods bounds mean density by $d = 44112/10^6$ and mean band count by
$\mu = 815047/10^5$. With $u = 8915/10000$, $K = 495/10$, $A = 10^6$,
and $s = \log_B(B u) = 0.837483894236... > 5/6$, the 7-stage ancestor
induction preserves $a_n \ge u a_{n-1}$ and $b_n \le K B^n a_n$ under
deletion of any open $s$-cover of content $< 10^{-7}$, proving
$\dim_H \ge s > 5/6$ at $496309/10^6$ (and strict-supremum
$\dim_H > 5/6$ at $496310/10^6$). $\blacksquare$
