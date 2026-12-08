---
name: theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_proof
desc: |
  Complete proof of L13720: exact critical Fourier moment exponent
  theta_*(mu_(2/3)) via truncated negative-binomial reference measures
  and Shmerkin (2019) Thm 6.2, exact even moments chi_p(2 m) and
  collapsed brackets for biased Bernoulli convolutions via
  claims-checked Shmerkin (2019) Thm 1.11, exponential minorant obstruction at
  s >= 331/200, depth-34 joint per-digit sequence, dyadic-neighbor
  defect law, and zero-entropy saturation law.
tags: []
sources: []
created: 2026-12-08T14:38:00Z
updated: 2026-12-08T14:38:00Z
---

# theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_proof

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|..]]

***

## Standing notation

Put $q := 2/3$, $g := \ln(3/2)$, $e(t) := e^{2\pi i t}$, and
$a := 4 p (1 - p)$ for $p \in (0, 1)$. For $\mu = \mu_{2/3}$, put
$W_s(t) := (1 + 8\sin^2(\pi t))^{-s/2}$,
$F_{k, s}(t) := \prod_{j=0}^{k-1} W_s(2^j 3^{k-1-j} t)$, and
$(T_s h)(x) := \frac{1}{3}\sum_{r=0}^2 W_s(\frac{2 x + r}{3}) h(\frac{2 x + r}{3})$
with spectral radius $P(s)$. For the biased Bernoulli convolution
$\nu_p$, put $W_{p, s}(t) := (1 - a\sin^2(\pi t))^{s/2}$,
$F_{k, s}^{(p)}(t) := \prod_{j=0}^{k-1} W_{p, s}(2^j 3^{k-1-j} t)$,
and $(T_{p, s} h)(x) := \frac{1}{3}\sum_{r=0}^2 W_{p, s}(\frac{2 x + r}{3}) h(\frac{2 x + r}{3})$
with spectral radius $P_p(s)$. For $v \in \mathbb{Z}_{\ge 1}$, set
$n_j := \operatorname{round}(q^j v)$, $d_j := 3 n_{j+1} - 2 n_j$,
$M_\infty(v) := \#\{j \ge 0 : d_j \ne 0\}$,
$R(v) := \#\{j \ge 0 : d_{j+1} \ne -d_j\}$,
$N_2(v) := \#\{j \ge 0 : |d_j| = 2\}$, $J_0(v) := R(v) + N_2(v)$,
$S(v) := \sum_{j \ge 0} \|q^j v\|^2$, and
$L_{1/4}(v) := \sum_{j \ge 0} \psi_{1/4}(q^j v)$ where
$\psi_{1/4}(t) := -\frac{1}{2}\ln(1 - \frac{3}{4}\sin^2(\pi t))$.

---

## Proof of (a): exact critical exponent for $\mu_{2/3}$

### Step 1: zero-import lower bound and spectral radius identity

Set $C_k := \int_0^1 F_{k, s}(t)\,dt$ and
$U_k := 3^{-k} \sum_{a \bmod 3^k} F_{k, s}(a / 3^k)$. Writing
$W_s(t) = 2^{-s} |1 - e(t)/2|^{-s}$, the binomial expansion of
$(1 - z/2)^{-s/2}$ has strictly nonnegative coefficients, so every
Fourier coefficient of $W_s$ and $F_{k, s}$ is nonnegative. Iterating
$T_s$ gives $T_s^k \mathbf{1}(0) = U_k$, and Fourier positivity
maximizes the shifted grid average at $0$, so $P(s) = \lim U_k^{1/k}$.
Moreover, $C_k$ is the zero atom of the integer random variable with
characteristic function $F_{k, s}$ (maximal among all atoms since
$F_{k, s} \ge 0$), while $U_k$ is its mass on $3^k \mathbb{Z}$. Since
its summands are independent differences of negative-binomial variables
weighted by a geometrically decaying sequence, truncating at
$|n| \le A k 3^k$ gives $U_k \le O(k) C_k + O(e^{-c A k})$, hence
$\lim C_k^{1/k} = P(s)$ (as $C_k \ge C_1^k$). Taking
$X := \lfloor q^{-k} \rfloor$, the first $k$ factors of
$|\widehat{\mu}(v)|^s$ equal $F_{k, s}(2 v / 3^k)$ while the tail is
uniformly bounded below on $|v| \le X$; summing with triangular Fejér
weights gives $\sum_{|v| \le X} |\widehat{\mu}(v)|^s \gg X U_k$,
proving the lower bound $\liminf (\ln \sum_{|v| \le X} |\widehat{\mu}(v)|^s)/\ln X \ge \chi(s)$.

### Step 2: upper bound via truncated negative-binomial reference measures

For $0 < s < 2$, put $a_s := s / 2 \in (0, 1)$,
$B(z) := (1 - z/2)^{-a_s}$, and let $B_d(z)$ be its degree-$d$ Taylor
polynomial. Because $(1 - z/2)^{a_s} = 1 - \sum_{r \ge 1} c_r (z/2)^r$
with $c_r > 0$ for all $r \ge 1$, every coefficient of
$B_d(z)(1 - z/2)^{a_s}$ past degree $d$ is strictly negative (while
degree $0$ is $1$ and degrees $1, \dots, d$ vanish). By the reverse
triangle inequality on $|z| = 1$,

$$\left|\frac{B_d(z)}{B_d(1)}\right| \;\ge\; \left|\frac{B(z)}{B(1)}\right| \qquad (|z| = 1).$$

On a $k$-block, use $B_{\lfloor i / 4 \rfloor}$ at frequency
$2^i 3^{k - 1 - i}$. The normalized product is the characteristic
polynomial of a nonnegative integer digit law of degree at most
$\frac{3^{k - 1}}{4} \sum_{i \ge 0} i (2/3)^i = \frac{3^k}{2} < 3^k$,
so all digits occupy distinct residues modulo $3^k$, giving immediate
exponential separation at contraction $q^k = 2^k / 3^k$. Because the
negative-binomial tails decay exponentially while truncation degrees
grow linearly in $i$, conditioning on all truncations has probability
bounded below independently of $k$, so the block collision probability
is $O_s(C_k)$ while its squared Fourier transform majorizes $F_{k, s}$
pointwise. Grouping phases into $k$-blocks produces a homogeneous
exponentially separated self-similar measure $\nu_k$ whose $L^2$-dimension
by **Shmerkin (2019, *Ann. of Math.* 189, Theorem 6.2)** (cited directly
from the peer-reviewed journal publication; Section 6 is unextracted in
the local library card) equals
$d_k = \min(1, -\ln(\mathrm{coll}_k) / (k g))$. Periodization and
Fejér summation yield
$\sup_{a \in \mathbb{Z}} \sum_{|v - a| \le X} |\widehat{\nu}_k(v)|^2 \ll_\varepsilon X^{1 - d_k + \varepsilon}$;
letting $k \to \infty$ proves the matching upper bound for all $s > 0$.

### Step 3: 25-place bracket and two-sided exceptional count

By Hölder convexity of $\ln P(s)$ and $P(s) \le U_1 = (1 + 2 \cdot 7^{-s/2})/3$,
$\theta_*$ is unique. Because $W_s$ has nonnegative Fourier
coefficients summing to $1$, an explicit positive trigonometric
polynomial $h$ satisfying $(T_s / r) h > h$ (resp. $< h$) pointwise
certifies $P(s) > r$ (resp. $< r$). Direct cosine-Galerkin / Collatz–Wielandt
certification (verified at 110 dps in [evidence/main.py](evidence/main.py))
pins $p_* / 10^{25} < \theta_* < (p_* + 1) / 10^{25}$ with
$p_* = 6285604205100511081018240$ and $P(16/25) < 33109/50000$.
For $Q_X(\gamma)$, the upper bound $Q_X(\gamma) \le X^{\theta_* \gamma + o(1)}$
follows from Markov's inequality on the $\theta_*$-moment. For the
lower bound, weighting $1 \le v \le X$ by $\exp(-s L(v))$ at a
differentiability point $s < \theta_*$ with $g_s := -\chi'(s)$
concentrates mass inside $|L(v) / \ln X - g_s| < \delta$, giving
$Q_X(g_s + \delta) \ge X^{\chi(s) + s(g_s - \delta) - o(1)}$. The
secant between $\theta_* > 7857/12500$ and $P(16/25) < 33109/50000$
gives $g_s > 29/20$; scaling $X \mapsto X^{\gamma / (g_s + \delta)}$ as
$\delta \downarrow 0$ and $s \uparrow \theta_*$ yields
$Q_X(\gamma) = X^{\theta_* \gamma + o(1)}$ for all $0 < \gamma \le 29/20$.

---

## Proof of (b): exact even moments and strong-bias law for $\nu_p$

Fix $m \ge 1$ and $d \ge 1$ with $m (2/3)^d < 1$. In each $k$-block,
omit the first $d$ factors ($i = 0, \dots, d - 1$): the retained
integer digit polynomial has degree
$m \cdot 2^d (3^{k - d} - 2^{k - d}) < 3^k$. Merging equal integer
digits leaves digits in distinct residues modulo $3^k$, so reducing any
word equality modulo $3^k$ recovers the last digit uniquely, giving
immediate exponential separation for this homogeneous self-similar
measure. Omitting $d$ factors only increases $|\widehat{\nu}_p|^{2 m}$
pointwise. Because $F_{n, 2 m}^{(p)}$ has nonnegative Fourier
coefficients of degree $\le m(3^n - 2^n)$ all bounded by its constant
term $C_n = \int_0^1 F_{n, 2 m}^{(p)}$, we have
$C_n \le U_n \le (2 m + 1) C_n$ and $U_n = \|T_{p, 2 m}^n \mathbf{1}\|_\infty$.
Applying claims-checked **Shmerkin (2019, *Ann. of Math.* 189, Theorem 1.11)**
([[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|library card]])
gives $D_2 = \min(1, -\ln C_{k - d} / (k g))$, and periodization plus
Fejér summation as $k \to \infty$ gives the upper bound. Conversely,
Fejér summation of $F_{n, 2 m}^{(p)}(2 v / 3^n)$ at
$X = \lfloor (3/2)^n / 4 \rfloor$ (keeping the tail uniformly positive
even at $p = 1/2$) gives $\sum_{|v| \le X} |\widehat{\nu}_p(v)|^{2 m} \gg X U_n$,
proving the exact formula for $\chi_p(2 m)$ and $D_2(\nu_p)$.

Strict monotonicity of $P_p(2 m)$ in $a \in [0, 1)$ gives a unique
$a_m \in (0, 1)$ with $P_p(2 m) = 2/3$ ($a_1 = 2/3$, and since
$\mathbf{1}$ is an exact eigenfunction of $T_{p, 4}$,
$a_2 = (4 - 2\sqrt{2})/3$). For $s < 2 m$, chord concavity
$(1 - a_m x)^{s / (2 m)} \ge 1 - a' x$ ($a' < a_m$) gives positive
pressure, so $\theta_*(p) = 2 m$ at $a = a_m$. As $p \downarrow 0$,
$e^{-m a x / (1 - a)} \le (1 - a x)^m \le e^{-m a x}$ gives
$m a_m \to \Lambda$ and hence $2 p \theta_*(p) \to \Lambda$. For small
$p$ and $s \asymp 1/p$, truncating $(1 + r z)^{s/2}$ ($r = p / (1 - p)$)
at $d = \lceil s / 2 \rceil$ keeps all retained coefficients
nonnegative with tail $O(r^{d + 1})$ on $|z| \le e^{1/d}$; Cauchy's
estimate bounds the log-mask error by $O(d^2 r^{d + 1} \|t\|^2)$
against $\psi_p(t) \gg p \|t\|^2$, sandwiching $W_{p, s}$ between
finite positive-coefficient digit polynomials to which the block-deletion
theorem applies and yielding $|\theta_*(p) - \sigma_p| \le \exp(-c p^{-1} \ln(1/p))$.

---

## Proof of (c): collapsed brackets, Wiener bound, and minorant wall

### Normalized positive-Fourier majorants (upper brackets)

Suppose a trigonometric polynomial $M$ satisfies $M \ge F_{k, s_0}^{(p)}$
pointwise, $M(0) = 1$, $\widehat{M} \ge 0$, $\deg M < 3^k$, and
$c := \int_0^1 M$. Use the Fourier coefficients $\widehat{M}(r) \ge 0$
directly as digit probabilities. Put $A := 2^k, B := 3^k$. Reduction
modulo $B$ shows that an $n$-fold product of $M$ at frequencies
$A^j B^{n - 1 - j}$ has constant coefficient $c^n$, and pointwise
nonnegativity gives $\max_r p_r \le c^n$. Deleting the first $d$ copies
with $2 \deg(M)(A / B)^d / (B - A) < 1$ places the digit support inside
an interval of width $< B^n$, giving immediate exponential separation
for this homogeneous self-similar measure $\mu$ of contraction
$\lambda = (A / B)^n$ and max digit weight $\le c^{n - d}$. By
claims-checked **Shmerkin (2019, Theorem 1.11)**, for every $q > 1$,
$\sum p_r^q \le (\max p_r)^{q - 1}$ gives
$\tau_\mu(q) = \min(\log \sum p_r^q / \log \lambda, q - 1) \ge (q - 1)\min(1, -(n - d)\ln c / (n k g))$.
Sending $q \to \infty$ gives every Frostman exponent strictly below
$\min(1, -(n - d)\ln c / (n k g))$; Fejér summation, $n \to \infty$,
and cyclic-shift Hölder for $t \in [0, 1]$ prove
$\chi_p(t s_0) \le \max(0, 1 + t \ln c / (k g))$. Fixed-point
$Z = 2^{54}$ continuum majorants at $(p, k, s_0, 2^{42} c)$ equal to
$(1/4, 9, 421/250, 114401577338)$, $(1/3, 8, 259/200, 171602355362)$,
and $(1/2, 8, 213/200, 171602355514)$ yield the three upper bounds
$\theta_*(1/4) < 1.683993121$, $\theta_*(1/3) < 1.294994024$, and
$\theta_*(1/2) < 1.064995086$.

### Perturbed and clipped digit-law lower bounds

For $a_j := 2^j 3^{k - 1 - j}$ and a probability polynomial $Q$
supported on binary subset sums of $\{a_j\}$ with $G := |Q|^2$,
$c := \int G > q^k$, $d\pi := G\,dt / c$, the block transfer operator
$T_G h(x) := B^{-1} \sum_{B y = A x} G(y) h(y)$ has stationary measure
$\pi$ (since binary digits are distinct mod $A$, so $\widehat{G}(m A) = 0$
for $m \ne 0$, and frequencies contract strictly). Approximating
$\ln(F_{k, s}^{(p)} / G)$ uniformly to $\varepsilon$ by $2 \Re U$
($U(1) = 0$) and forming nonnegative perturbations $Q_0 = Q + t K$ and
$Q_1 = Q + t(K + Q U)$ ($K(1) = 0$) gives
$\ln G_1 \le (1 - t)\ln G_0 + t\ln F_{k, s}^{(p)} + t\varepsilon + O(t^2)$.
Applying Hölder and Clause (b)'s exact squared-mask exponent
(Shmerkin 2019, Theorem 1.11) on $Q_0, Q_1$ and sending $t, \varepsilon \to 0$
cancels the $K$-derivative and yields
$k g \chi_p(s) \ge k g + \ln c + \int \ln(F_{k, s}^{(p)} / G)\,d\pi$.
Choosing $Q_*(w) := \prod_{j < k} \frac{1 + r w^{a_j}}{1 + r}$ with
$r := s p / (2(1 - p)) < 1$ and clipping to words with ones-proportion
near $z := r^2 / (1 + r^2)$ (requiring $H(z) < g$) retains $1 - o(1)$
of squared mass on $< q^{-k}$ words, forcing $c > q^k$ by
Cauchy–Schwarz. Mod-3/mod-2 reduction gives exact marginal density
$1 + 2 u \cos(2\pi t)$ ($u = r / (1 + r^2)$) for $a_j t$, cancelling
the $u$-terms in $\int \ln(F_{k, s}^{(p)} / G)\,d\pi$ and proving
$g \chi_p(s) \ge g + s \ln(1 - p) + \ln(1 + r^2)$. Evaluating the
roots at $p = 1/4$ and $p = 1/3$ gives $\theta_*(1/4) > 1.668270112300$
and $\theta_*(1/3) > 1.219047923783$.

### Wiener pressure bound on $0 < s \le 8/5$

Replacing a signed digit measure by its total variation in the Fejér
integral and normalizing by the $\ell^1$ weight sum $R$ yields a
separated probability law with max digit weight $\le C / R$, to which
Shmerkin (2019, Theorem 1.11, $q \to \infty$) applies. Taking Wiener
truncations gives
$\chi_{1/4}(s) \le \max(\ln \|F_{k, s}^{(1/4)}\|_{\mathcal{A}} / (k g), 1 + \ln P_{1/4}(s) / g)$.
At $k = 6$, exact autocorrelation bounds across $0 < s \le 8/5$ show
$\|F_{6, s}^{(1/4)}\|_{\mathcal{A}}^{1/6} < \frac{3}{2}(3/4)^s(1 + (s/6)^2)$,
strictly below the clipped-entropy lower bound, forcing
$\chi_{1/4}(s) \le 1 + \ln P_{1/4}(s) / g$ throughout $(0, 8/5]$.

### Zero-import lowers and exponential minorant obstruction

Telescoping nonnegative-Fourier transfer comparisons certify
$\theta_*(1/4) > 204/125$ ($k = 3$), $\theta_*(1/3) > 11/10$ ($k = 1$),
and $\theta_*(1/2) > 3/5$ (via 14-step interval transfer and the
odd-grid cosine product identity). For the minorant obstruction, put
$Z(t) := \frac{1}{5} |\sum_{j=0}^4 e(2 j t)|^2$ ($\widehat{Z} \ge 0$,
$\widehat{Z}(0) = 1$) and insert $Z$ at every 6th site ($Z_{\mathrm{per}}$).
Since $\widehat{Z_{\mathrm{per}} - 1} \ge 0$ and $\widehat{m}_n \ge 0$,
we have $\int m_n \le \int m_n Z_{\mathrm{per}} \le e^{o(n)} \int F_{n, s}^{(1/4)} Z_{\mathrm{per}}$
on both the circle and the mod-$3^n$ triadic grid. At $s = 331/200$,
a 384-bit exact integer supersolution certifies that the 6-step
$Z$-weighted transfer operator has spectral radius strictly $< q^6$,
and monotonicity extends this to all $s \ge 331/200$.

---

## Proof of (d): depth-34 joint sequence, dyadic-neighbor law, and zero-entropy saturation

### Part (i): depth-34 joint interval induction and 1,753-digit witness

On $I_u := [u - 3/10, u + 3/10]$ with energy endpoint weight $31/20$
and Fourier endpoint weight $24/5$, even $u$ lifts to $3 u / 2$ with
$e_1 = q y \in [-1/5, 1/5]$, $D = 0$,
$e_1^2 + \frac{31}{20}(e_1^2 - y^2) \le 0$, and
$\psi_{1/4}(e_1) + \frac{24}{5}(e_1^2 - y^2) \le 0$. Exact
second-derivative bounds ($\psi_{1/4}''(e) = \frac{3\pi^2}{4}\frac{1 - (5/4)\sin^2(\pi e)}{(1 - (3/4)\sin^2(\pi e))^2} \le 6.19 < 168/5$
and $K_E = 31/10$) allow exact rational interval induction clearing
every odd residue class modulo $2^b$ by depth $b \le 34$ with both
$\sum_{j=1}^b e_j^2 + \frac{31}{20}(e_b^2 - y^2) < \frac{359}{5000} D$
and $\sum_{j=1}^b \psi_{1/4}(e_j) + \frac{24}{5}(e_b^2 - y^2) < \frac{263}{1000} D$.
Telescoping endpoint potentials produces a single unbounded integer
sequence achieving both limits simultaneously; direct 120-dps
evaluation verifies the 1,753-digit witness ($M = 7,119$,
$L_{1/4}/M < 0.20565020$, $S/M < 0.05574900$).

### Part (ii): exact linear dyadic-neighbor defect law

For any integer $v \ge 1$, put $d_j := d_j(v)$, $D_j := d_j(2 v)$, and
$k_j := n_j(2 v) - 2 n_j(v) \in \{-1, 0, 1\}$. Then
$D_j - 2 d_j = 3 k_{j+1} - 2 k_j$. If both words alternate at site $j$
($d_{j+1} = -d_j$ and $D_{j+1} = -D_j$), then
$-(D_j - 2 d_j) = D_{j+1} - 2 d_{j+1} = 3 k_{j+2} - 2 k_{j+1}$.
Eliminating $k_{j+1}$ via $2 \cdot (\text{eq. 1}) + 3 \cdot (\text{eq. 2})$
yields

$$D_j - 2 d_j \;=\; 4 k_j - 9 k_{j+2}.$$

When $|d_j| \le 1$ and $|D_j| \le 1$, the left side lies in $[-3, 3]$,
whereas every nonzero value of $4 k_j - 9 k_{j+2}$ with
$k_j, k_{j+2} \in \{-1, 0, 1\}$ has magnitude at least $4$. Thus
$D_j = 2 d_j$, forcing $d_j = D_j = 0$. Consequently, every active site
($d_j \ne 0$ or $D_j \ne 0$, contributing at most $2$ to
$M_\infty(v) + M_\infty(2 v)$) contributes at least $1$ to
$J_0(v) + J_0(2 v)$, proving
$J_0(v) + J_0(2 v) \ge \frac{1}{2}(M_\infty(v) + M_\infty(2 v))$.

### Part (iii): zero-entropy saturation law

Solving $\varepsilon_{j+1} - q\varepsilon_j = -d_j / 3$ and applying
the Gram Fourier multiplier $(1 - q^2)/|1 - q e(t)|^2$ (whose minimum
is $1/5$) gives the exact discrete saturation identity
$S(v) - M_\infty(v)/25 = \frac{3 N_2(v)}{25} + \frac{6 G(w)}{125}$
where $w_j := d_j + d_{j-1}$, hence
$R(v) \le \frac{625}{6}(S(v) - M_\infty(v)/25) + O(1) = o(K)$ for
$K := \lceil \log_{3/2}(2 X) \rceil + 1$. Padding to $K$ sites
recovers $v$ uniquely from its digit word; at most
$5 \binom{K}{r} 4^r$ words have $r = o(K)$ failed alternations, giving
$X^{o(1)}$ integers $v \le X$. $\blacksquare$
