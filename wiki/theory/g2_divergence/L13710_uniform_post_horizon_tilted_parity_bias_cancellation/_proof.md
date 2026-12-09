---
name: theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_proof
desc: |
  Proof of L13710: prefix-carry Fourier decomposition over the multiplicative
  subgroup <3> mod 2^(v+1), binomial equidistribution, exact h = 12 integer
  certificate 24,134,219,581,312,724, multiplicative identity and r-fold smoothed
  cutoff for post-cut mass 1/2, and exact Syracuse/Fourier-band/shift-flip proofs.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T21:55:00Z
---

# theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_proof

[[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_index|..]]

***

## Proof of Clause (a): Uniform post-horizon parity-bias cancellation

Fix an odd integer $d \in \mathbb{Z}$, $L \ge 4$, $m \ge 0$, and $h \in [1, L)$.
Put $H = 2^h$, $\ell = L - h$, $v = h + m$, and $P = 2^{v + 1}$. Every
$n \in [j 2^L, (j + 1) 2^L)$ writes uniquely as
$n = j 2^L + r + 2^\ell b$ with $0 \le r < 2^\ell$ and $0 \le b < H$.
By the Terras prefix-carry identity (valid for every odd $d$), the first
$\ell$ shortcut parities depend only on $r$, giving odd-step count
$a := s_\ell(r)$, and $T_d^\ell(n) = d_r + 3^a b$ where
$d_r := T_d^\ell(r) + j H 3^a$. Under the probability measure
$2^{-\ell} F_\ell(r)$ on $\{0, \dots, 2^\ell - 1\}$, $a \sim \mathrm{Bin}(\ell, p)$
exactly.

Define $G_v(x) := F_v(x)\bigl(2\mathbf{1}_{T_d^v(x)\text{ odd}} - 1\bigr)$ and
$U_t^{(j)} := Z_t^{(j)}(2\pi_t^{(j)} - 1)$. Conditioning on $r$ yields

$$
U_{L + m}^{(j)}
= \mathbb{E}_r\!\left[\frac{1}{H}\sum_{b = 0}^{H - 1} G_v(d_r + 3^a b)\right].
$$

Because $F_v(x + 2^v) = F_v(x)$ while
$T_d^v(x + 2^v) = T_d^v(x) + 3^{s_v(x)}$ flips parity (as $3^{s_v(x)}$ is odd),
we have $G_v(x + 2^v) = -G_v(x)$ identically. Hence $G_v$ is $P$-periodic and
its normalized discrete Fourier transform
$\widehat{G}_v(\xi) := P^{-1}\sum_{x \bmod P} G_v(x) e(-\xi x / P)$ is
supported strictly on the $2^v$ odd residues $\xi \bmod P$. By Parseval,

$$
\sum_{\xi \bmod P} |\widehat{G}_v(\xi)|^2
= \frac{1}{P}\sum_{x \bmod P} G_v(x)^2
= \frac{1}{2^v}\sum_{x \bmod 2^v} F_v(x)^2
= \bigl(2 p^2 + 2 (1 - p)^2\bigr)^v
= A^v.
$$

Applying Cauchy–Schwarz over the $2^v$ odd frequencies yields

$$
\sum_{\xi \bmod P} |\widehat{G}_v(\xi)| \le (2 A)^{v/2}.
$$

Expanding $G_v(d_r + 3^a b)$ in Fourier series and writing
$D_H(w) := H^{-1}\sum_{b = 0}^{H - 1} e(w b / P)$, the triangle inequality
removes the $r$-dependent phase $e(\xi d_r / P)$ and gives

$$
|U_{L + m}^{(j)}|
\le \sum_{\xi\text{ odd}} |\widehat{G}_v(\xi)| \, \mathbb{E}_a\bigl[|D_H(\xi 3^a)|\bigr].
$$

For $v \ge 2$, the multiplicative subgroup $\langle 3 \rangle \bmod P$ has
exact order $S = 2^{v - 1} = P / 4$. For each odd $\xi$, as $s$ runs over
$\langle 3 \rangle \bmod P$, the residue $w = \xi s \bmod P$ runs injectively
over $S$ distinct odd residues in $(0, P)$. Since $|\sin(\pi x)| \ge 2 x$ on
$[0, 1/2]$, we have $|D_H(w)| \le \min\!\bigl(1, \frac{P}{2 H \min(w, P - w)}\bigr)$.
Summing over the $S$ odd residues gives

$$
\frac{1}{S}\sum_{s \in \langle 3 \rangle \bmod P} |D_H(\xi s)|
\le \frac{4}{P} \cdot 2\left(\frac{P}{2 H} + \frac{P}{2 H}\ln(H + 1)\right)
\le \frac{C(1 + v)}{2^h}
$$

for an absolute constant $C > 0$.

For every $1 \le k \le S - 1$, the binomial characteristic function satisfies

$$
\bigl|\mathbb{E}[e^{2\pi i k a / S}]\bigr|
= \bigl(1 - 4 p(1 - p)\sin^2(\pi k / S)\bigr)^{\ell / 2}
\le \exp\!\left(-\frac{8 p(1 - p)\ell}{S^2}\right).
$$

For any $\psi : \mathbb{Z}/S\mathbb{Z} \to \mathbb{C}$ with $|\psi| \le 1$,
Parseval gives
$|\mathbb{E}[\psi(a \bmod S)] - S^{-1}\sum_{u \bmod S} \psi(u)| \le \sqrt{S} \exp(-8 p(1 - p)\ell / S^2)$.
Applying this to $\psi(a) = |D_H(\xi 3^a)| \le 1$ and summing over $\xi$ yields

$$
|U_{L + m}^{(j)}|
\le (2 A)^{v/2}\left(\frac{C(1 + v)}{2^h} + S \exp\!\left(-\frac{8 p(1 - p)(L - h)}{S^2}\right)\right).
$$

Given $0 < c < c_* = (1 - \log_2 A)/4$, pick
$b_0 \in \bigl(\frac{2 c}{1 - \log_2 A}, \frac{1}{2}\bigr)$, set
$v = \lfloor b_0 \log_2 L \rfloor$, and $h = v - m$. Since $2 b_0 < 1$,
$S^2 = O(L^{2 b_0}) = o(L)$, so the exponential term decays faster than any
power of $L$, while the first term is
$O\bigl((1 + \log L) 2^{m - \frac{v}{2}(1 - \log_2 A)}\bigr) = O\bigl((1 + \log L) L^{-\delta}\bigr)$
with $\delta := \frac{b_0}{2}(1 - \log_2 A) - c > 0$.

Finally, $Z_{t+1}^{(j)} - Z_t^{(j)} = (2p - 1) U_t^{(j)}$ with $Z_L^{(j)} = 1$.
Telescoping over $0 \le t < m \le c \log_2 L$ gives
$|Z_{L + m}^{(j)} - 1| = O_c((1 + \log L)^2 L^{-\delta}) \to 0$ and hence
$|\pi_{L + m}^{(j)} - \frac{1}{2}| = \frac{1}{2}|U_{L + m}^{(j)}| / Z_{L + m}^{(j)} = O_c((1 + \log L) L^{-\delta}) \to 0$,
uniformly in $j \in \mathbb{Z}$.

## Proof of Clause (b): Effective $h = 12$ one-step certificate ($3x + 1$)

Set $m = 0$, $h = v = 12$, $H = 4096$, $P = 8192$, $S = 2048$, and
$z = p/(1 - p)$. Since $Z_L^{(j)} = 1$,

$$
\left|\pi_L^{(j)} - \frac{1}{2}\right|
= \frac{1}{2}|U_L^{(j)}|
\le \frac{1}{2}\mathbb{E}_a\bigl[M(3^a \bmod P)\bigr],
\qquad
M(s) := \max_{d \bmod P}\left|\frac{1}{H}\sum_{b = 0}^{H - 1} G_{12}(d + s b)\right|.
$$

Because $|G_{12}(x)| = F_{12}(x)$ is $H$-periodic and every
$s \in \langle 3 \rangle \bmod P$ is odd, we have
$M(s) \le H^{-1}\sum_{b = 0}^{H - 1} F_{12}(d + s b) = H^{-1}\sum_{x < H} F_{12}(x) = 1$
identically for every $s$. Thus $\frac{1}{2} M(s) \in [0, 1/2]$, and replacing
the distribution of $a \bmod S$ by uniform on $\mathbb{Z}/S\mathbb{Z}$ incurs
total error at most

$$
\frac{1}{2} S \exp\!\left(-\frac{8 p(1 - p)(L - 12)}{S^2}\right)
< 0.000345196603
\qquad \text{for all } L \ge 2^{25}.
$$

Quantizing the signed weights as exact integers
$w_x := (2\mathbf{1}_{T^{12}(x)\text{ odd}} - 1)\lfloor 2^{40} z^{s_{12}(x) - 12} \rfloor$
(with exponent $0$ handled exactly as $2^{40}$ and the twelve nontrivial floors
certified by matching 100-dps directed interval endpoints in `mpmath.iv`,
satisfying $w_{x + 4096} = -w_x$), exact integer prefix-sum evaluation across
all $2048$ strides $s \in \langle 3 \rangle \bmod 8192$ (`evidence/main.py`)
certifies

$$
\sum_{s \in \langle 3 \rangle \bmod 8192} \max_{d \bmod 8192}\left|\sum_{b = 0}^{4095} w_{d + s b}\right|
= 24{,}134{,}219{,}581{,}312{,}724.
$$

Restoring the scale factor $(2 p)^{12} / (2 H \cdot 2^{40})$ and adding one
quantization unit per summand ($+ H$ per stride) bounds the subgroup average by
$0.021322866464$. Summing the two bounds yields

$$
\left|\pi_L^{(j)} - \frac{1}{2}\right|
< 0.021322866464 + 0.000345196603
= 0.021668063067 < 0.021668064
$$

for every $j \in \mathbb{Z}$ and every $L \ge 2^{25}$.

## Proof of Clause (c): Multiplicative identity, checkpoint cuts, and post-cut mass

### Part (c1): Multiplicative orbit identity

The exact shortcut orbit identity
$x_t / n = 3^{s_t} 2^{-t} \prod_{i < t,\, x_i\text{ odd}} (1 + \frac{1}{3 x_i})$
raised to $\lambda = \log_3(p/(1 - p))$ gives $3^{\lambda s_t} = (p/(1 - p))^{s_t}$.
Since $\lambda = p \log_2(p/(1 - p))$ and
$\eta - \lambda = 1 - H_2(p) - p\log_2(p/(1 - p)) = 1 + \log_2(1 - p)$, we have
$2^{(\eta - \lambda) t} = [2(1 - p)]^t$, proving (c1) identically.

### Part (c2): Checkpoint-cut equivalence

On any block $[r L, (r + 1) L]$ with $x_{r L} \ge B$ and $x_{(r + 1) L} \ge B$,
using $(x + 1)/2 \le T(x) + 1 \le 3(x + 1)/2$ gives both
$x_{r L + i} + 1 \ge (B + 1) 2^{-i}$ and
$x_{r L + i} + 1 \ge (B + 1)(2/3)^{L - i}$ for $0 \le i \le L$. Their crossover
at $i = (1 - p) L$ gives $\max(2^{-i}, (2/3)^{L - i}) \ge 2^{-(1 - p)L} = B^{p - 1}$,
hence $x_{r L + i} + 1 \ge (B + 1) B^{p - 1} > B^p$. Every intervening odd
iterate therefore exceeds $B^p - 1$, so the product in (c1) is
$1 - O(k L / B^p)$. Since any $k$-checkpoint survivor $n \in [B, 2 B)$ has
$x_{k L}/n > 1/2$, a single survivor contributes at least
$2^{-\lambda + k \eta L - O(k L / B^p)}$ to $B \cdot 2^{L \Delta_{k, L}^{\mathrm{cut}}}$,
forcing $\Delta_{k, L}^{\mathrm{cut}} \ge k\eta - 1 - \lambda/L - O(k / B^p)$.
Conversely, if a shell has zero $k$-checkpoint survivors, its cut sum is $0$
($\Delta_{k, L}^{\mathrm{cut}} = -\infty$). This proves the equivalence.

### Part (c3): Post-first-cut mass $= 1/2$ via $r$-fold smoothed cutoff

Fix $0 < c < c_*$, choose $b_0 \in (\frac{2 c}{1 - \log_2 A}, \frac{1}{2})$ and
$\eta_0 > 0$ with $b_0 + \eta_0 < \frac{1}{2}$, and adopt Clause (a)'s prefix
decomposition with $v = \lfloor b_0 \log_2 L \rfloor$, $h = v - m$,
$\ell = L - h$, $S = 2^{v - 1} = O(L^{b_0})$, and $a = s_\ell(r) \sim \mathrm{Bin}(\ell, p)$.

For $n \in [B, 2 B)$:

- If $a \ge a_+ := \lceil p(L + m) \rceil$, then $3^{s_t(n)} \ge 3^a \ge 2^{L + m}$,
  so $T^t(n) > 3^a B / 2^{L + m} \ge B$ for every $t \in [L, L + m]$ (all
  post-horizon cuts pass automatically).
- Conversely, $c_L(n) = \sum_{k=1}^{s_L} 3^{s_L - k} 2^{d_k} < \frac{1}{4} 3^{s_L} B$
  gives $T^L(n) < \frac{9}{4} 3^{s_L}$, so $T^L(n) > B$ forces
  $3^{s_L} > \frac{4}{9} B > 2^{L - 2}$, hence $a \ge a_- := \lfloor p(L - 2) \rfloor - h$.

Set $W := \lfloor L^{b_0 + \eta_0} \rfloor = o(\sqrt{L})$, define the moving
average $(M_W g)(a) := W^{-1}\sum_{u = 0}^{W - 1} g(a - u)$, and fix an integer
$r \ge 1$ such that $r(\frac{1}{2} - b_0) > 2$ and $(r - 1)\eta_0 > 2$. Put
$\chi := M_W^r \mathbf{1}_{[a_+, \infty)}$ and
$\phi := M_W^r \mathbf{1}_{[a_- - r W,\, a_+ + 2 r W]}$. Pointwise on $[B, 2 B)$,
the survival indicator $\mathbf{1}_{\mathcal{S}_{L + m}}(n)$ satisfies

$$
\chi(a) \le \mathbf{1}_{\mathcal{S}_{L + m}}(n) \le \chi(a) + \phi(a).
$$

For any $f = M_W^r g$ with $\|g\|_{\ell^\infty} \le 1$ and
$\|\Delta g\|_{\ell^1} \le 2$ (both cutoffs $\chi, \phi$ have $g$ indicator-valued,
so $\|g\|_{\ell^\infty} \le 1$ and $\|\Delta g\|_{\ell^1} \le 2$), $r$-fold discrete
summation by parts with $P(a) := \mathbb{P}(\mathrm{Bin}(\ell, p) = a)$ gives,
for $1 \le k < S$,

$$
\bigl|\mathbb{E}[f(a) e^{2\pi i k a / S}]\bigr|
\le |e^{2\pi i k / S} - 1|^{-r} \sum_{j = 0}^r \binom{r}{j}
    \bigl\|\Delta^j f \cdot \Delta^{r - j} P(\cdot + j)\bigr\|_{\ell^1}.
$$

Splitting $\mathrm{Bin}(\ell, p)$ into $r + 1$ independent binomial blocks
yields $\|\Delta^q P\|_{\ell^1} = O_r(\ell^{-q/2})$ and
$\|\Delta^q P\|_{\ell^\infty} = O_r(\ell^{-(q + 1)/2})$ via Young's inequality,
while commuting $\Delta M_W = M_W \Delta$ once gives
$\|\Delta^j f\|_{\ell^1} \le 2(2/W)^{j - 1}$ for $1 \le j \le r$. Therefore
$\max_{1 \le k < S} |\mathbb{E}[f(a) e^{2\pi i k a / S}]| \ll_r (S/\sqrt{L})^r + \frac{S}{\sqrt{L}}(S/W)^{r - 1} = O_r(L^{-2})$.

Inserting $f \in \{\chi, \phi\}$ (which depend only on the prefix $r$) into
Clause (a)'s Fourier expansion replaces the equidistribution error by
$\sqrt{S} \cdot O_r(L^{-2})$, so multiplying by $(2 A)^{v/2}$ still yields
$|U_{L + t}(f)| = O_r((1 + \log L) L^{-\delta})$ uniformly for $0 \le t < m$
with the same $\delta > 0$. Telescoping
$Z_{L + t + 1}(f) - Z_{L + t}(f) = (2p - 1) U_{L + t}(f)$ from
$Z_L(f) = \mathbb{E}[f(a)]$ gives
$Z_{L + m}(f) = \mathbb{E}[f(a)] + O_r((1 + \log L)^2 L^{-\delta})$. By the
binomial central limit theorem and local peak bound $O(L^{-1/2})$,
$\mathbb{E}[\chi(a)] = \frac{1}{2} + O((r W + h + m)/\sqrt{L}) \to \frac{1}{2}$
and $\mathbb{E}[\phi(a)] = O((r W + h + m)/\sqrt{L}) \to 0$, proving
$Z_{L + m}(\mathcal{S}_{L + m}) \to \frac{1}{2}$ uniformly for
$0 \le m \le c \log_2 L$.

### Part (c4): Stage-1 low-endpoint pruning

For $n \in [B, 2 B)$ with $x_{2 L} \le B^\theta$, we have
$x_{2 L} / n \le B^{\theta - 1}$, so (c1) bounds each such summand by
$2^{2\eta L} B^{-\lambda(1 - \theta)} = 2^{[2\eta - \lambda(1 - \theta)] L}$.
The condition $2\eta - \lambda(1 - \theta) < 2\eta - 0.07816443900816$ is
equivalent to $\theta < 1 - 0.07816443900816 / \lambda = 0.8398522818046581...$.

## Proof of Clause (d): Exact structural identities

1. **(d1) Syracuse canonical representative:** Iterating $T$ on $0 \le r < 2^L$
   gives $2^L T^L(r) = 3^a r + \sum_{i = 1}^a 3^{i - 1} 2^{d_{a + 1 - i}}$, so
   $T^L(r) \ge 0$. For the upper bound, the affine lift gives
   $T^L(r) - 3^a = T^L(r - 2^L)$. Because $r - 2^L \le -1$ and the $+1$
   shortcut map $T$ preserves $\mathbb{Z}_{\le -1}$ (for even $x \le -2$,
   $x/2 \le -1$; for odd $x \le -1$, $(3x + 1)/2 \le -1$), we immediately get
   $T^L(r) - 3^a \le -1$, i.e., $0 \le T^L(r) \le 3^a - 1 < 3^a$. Reducing the
   affine identity modulo $3^a$ removes $3^a r$ and gives
   $T^L(r) \equiv \sum_{i=1}^a 3^{i-1} 2^{-(L - d_{a+1-i})} \pmod{3^a}$,
   identifying $T^L(r)$ as the unique canonical representative in $[0, 3^a - 1]$.
2. **(d2) Fourier-band increment identity and recursion:** Splitting $x \bmod 2^t$
   into even $x = 2 y$ and odd $x = 2 y + 1$ in the definition of
   $\widehat{F}_{t, d}(\xi)$ gives
   $\widehat{F}_{t, d}(\xi) = (1 - p)\widehat{F}_{t - 1, d}(\xi) + p e_{2^t}(d \cdot 3^{-1} \xi)\widehat{F}_{t - 1, d}(3^{-1}\xi)$.
   For any frequency $\xi = 2^{L - b}\eta$ of order dividing $2^b$ ($1 \le b \le L$),
   averaging $F_L(x)$ over the $2^{L - b}$ lifts $x \bmod 2^L$ of a fixed
   residue $x_0 \bmod 2^b$ averages the remaining $L - b$ independent uniform
   Terras parity bits (each contributing $p + (1 - p) = 1$), so
   $\mathbb{E}[F_L(x) \mid x \equiv x_0 \bmod 2^b] = F_b(x_0)$ and therefore
   $\widehat{F}_L(2^{L - b}\eta) = \widehat{F}_b(\eta)$. By Parseval on
   $\mathbb{Z}/2^L\mathbb{Z}$,
   $Z_{L + b}^{(j)} = \sum_{\eta \bmod 2^b} \widehat{F}_b(\eta)\Phi_L(2^{L - b}\eta) = \sum_{\operatorname{ord}(\xi) \mid 2^b} \widehat{F}_L(\xi)\Phi_L(\xi)$.
   Taking the difference between $b$ and $b - 1$ isolates the exact
   additive-order band $\operatorname{ord}(\xi) = 2^b$.
3. **(d3) Shift-flip symmetry:** Shifting $j \mapsto j + 2^m$ shifts
   $n \mapsto n + 2^{L + m}$, which preserves the first $L + m$ parities (hence
   preserves $F_{L + m}(n)$ and $Z_{L + m}^{(j)}$) while shifting
   $T_d^{L + m}(n)$ by the odd integer $3^{s_{L + m}(n)}$, flipping the
   $(L + m + 1)$-th parity on every $n$ in the shell. Thus
   $\pi_{L + m}^{(j + 2^m)} = 1 - \pi_{L + m}^{(j)}$.
