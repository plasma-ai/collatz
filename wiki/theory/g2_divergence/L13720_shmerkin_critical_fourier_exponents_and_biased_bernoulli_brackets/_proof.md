---
name: theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_proof
desc: |
  Complete proof of L13720: exact critical Fourier moment exponent
  theta_*(mu_(2/3)) via truncated negative-binomial reference measures
  and claims-checked Shmerkin (2019) Thm 1.11, exact even moments
  chi_p(2 m) and collapsed brackets for biased Bernoulli convolutions
  via Shmerkin (2019) Thm 1.11, exponential minorant obstruction at
  s >= 331/200, depth-34 joint per-digit sequence, dyadic-neighbor
  defect law, and zero-entropy saturation upper bound.
tags: []
sources: []
created: 2026-12-08T14:38:00Z
updated: 2026-12-08T22:53:40Z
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
$n_j := \operatorname{round}(q^j v)$, $\varepsilon_j := q^j v - n_j$,
$d_j := 3 n_{j+1} - 2 n_j$, $M_\infty(v) := \#\{j \ge 0 : d_j \ne 0\}$,
$R(v) := \#\{j \ge 0 : d_{j+1} \ne -d_j\}$,
$N_2(v) := \#\{j \ge 0 : |d_j| = 2\}$, $J_0(v) := R(v) + N_2(v)$,
$S(v) := \sum_{j \ge 0} \|q^j v\|^2 = \sum_{j \ge 0} \varepsilon_j^2$, and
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
proving the lower bound
$\liminf (\ln \sum_{|v| \le X} |\widehat{\mu}(v)|^s)/\ln X \ge \chi(s)$.

### Step 2: upper bound via truncated negative-binomial reference measures

For $0 < s < 2$, put $a_s := s / 2 \in (0, 1)$,
$B(z) := (1 - z/2)^{-a_s}$, and let $B_d(z)$ be its degree-$d$ Taylor
polynomial. Because $(1 - z/2)^{a_s} = 1 - \sum_{r \ge 1} c_r (z/2)^r$
with $c_r > 0$ for all $r \ge 1$, every coefficient of
$B_d(z)(1 - z/2)^{a_s}$ past degree $d$ is strictly negative (while
degree $0$ is $1$ and degrees $1, \dots, d$ vanish). By the reverse
triangle inequality on $|z| = 1$,

$$\left|\frac{B_d(z)}{B_d(1)}\right| \;\ge\; \left|\frac{B(z)}{B(1)}\right| \qquad (|z| = 1).$$

On a $k$-block ($k \ge 5$), use $B_{\lfloor i / 4 \rfloor}$ at frequency
$2^i 3^{k - 1 - i}$. The normalized product is the characteristic
polynomial of a finite non-atomic nonnegative integer digit law $\Delta_k$
of degree at most
$\frac{3^{k - 1}}{4} \sum_{i \ge 0} i (2/3)^i = \frac{3^k}{2} < 3^k$,
so all digits occupy distinct residues modulo $3^k$. Reducing any
$n$-step word equality modulo $3^k$ recovers the last digit uniquely,
giving immediate exponential separation for the one-point pleasant
homogeneous self-similar measure $\nu_k$ with contraction
$\lambda = q^k$. Because the negative-binomial tails decay exponentially
while truncation degrees grow linearly in $i$, conditioning on all
truncations has probability bounded below independently of $k$, so the
block collision probability $\|\Delta_k\|_2^2 = \mathrm{coll}_k$ obeys
$\mathrm{coll}_k = O_s(C_k)$ while $|\widehat{\Delta}_k|^2$ majorizes
$F_{k, s}$ pointwise. Applying claims-checked
**Shmerkin (2019, *Ann. of Math.* 189, Theorem 1.11)**
([[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|library card]])
at $q = 2$ yields $D_2(\nu_k) = \min(1, -\ln(\mathrm{coll}_k) / (k g))$.
Periodization and Fejér summation yield
$\sup_{a \in \mathbb{Z}} \sum_{|v - a| \le X} |\widehat{\nu}_k(v)|^2 \ll_\varepsilon X^{1 - D_2(\nu_k) + \varepsilon}$;
letting $k \to \infty$ proves the matching upper bound for all $s \in (0, 2)$,
and monotonicity handles $s \ge 2$ since $\chi(s) = 0$ already for
$s \ge \theta_* < 2$.

### Step 3: 384-bit Collatz–Wielandt bracket and two-sided exceptional count

By Hölder convexity of $\ln P(s)$ and $P(s) \le U_1 = (1 + 2 \cdot 7^{-s/2})/3$,
$\theta_*$ is unique. Because $W_s(t) = 2^{-s}|1 - e(t)/2|^{-s}$ has
strictly nonnegative Fourier coefficients summing to $W_s(0) = 1$,
rounding the exact negative-binomial coefficients and $2^{-s}$ downward
at scale $Q = 2^{384}$ through degree $N = 120$ gives integer cosine
coefficients $0 \le w_i \le Q \widehat{W}_s(i)$ whose omitted Fourier
tail (including rounding) is at most $(Q - W_{\mathrm{sum}})/Q$ with
$W_{\mathrm{sum}} := w_0 + 2\sum_{i=1}^N w_i \le Q$. For any cosine
polynomial $h(t) = h_0 + 2\sum_{j \ge 1} h_j \cos(2\pi j t)$ with
$H_{\mathrm{sum}} := h_0 + 2\sum_{j \ge 1} |h_j| < 2 h_0$, we have
$h(t) \ge 2 h_0 - H_{\mathrm{sum}} > 0$ everywhere on $\mathbb{T}$.
Applying the truncated operator $v = \lfloor (\mathrm{num}/\mathrm{den}) T_s^{\mathrm{trunc}} h \rfloor$
bounds the uniform circle error of $(\mathrm{num}/\mathrm{den})(T_s h)(t) - h(t)$
around $v_0 - h_0$ by
$\mathrm{err} := \operatorname{len}(v) + 1 + \lceil \frac{\mathrm{num}(Q - W_{\mathrm{sum}}) H_{\mathrm{sum}}}{\mathrm{den}\,Q} \rceil + 2\sum_{i \ge 1} |v_i - h_i|$.
Thus $|v_0 - h_0| > \mathrm{err}$ certifies pointwise
$(\mathrm{num}/\mathrm{den}) T_s h > h$ (hence $P(s) > \mathrm{den}/\mathrm{num}$
by Collatz–Wielandt) when $v_0 > h_0$, and $P(s) < \mathrm{den}/\mathrm{num}$
when $v_0 < h_0$. Live zero-float execution in
[evidence/main.py](evidence/main.py) certifies
$P(p_* / 10^{25}) > 2/3 > P((p_* + 1) / 10^{25})$
($p_* = 6285604205100511081018240$) and $P(16/25) < 33109/50000$.

For $Q_X(\gamma)$, the upper bound $Q_X(\gamma) \le X^{\theta_* \gamma + o(1)}$
follows from Markov's inequality on the $\theta_*$-moment. For the
lower bound, weighting $1 \le v \le X$ by $\exp(-s L(v))$ at a
differentiability point $s < \theta_*$ with $g_s := -\chi'(s)$
concentrates mass inside $|L(v) / \ln X - g_s| < \delta$, giving
$Q_X(g_s + \delta) \ge X^{\chi(s) + s(g_s - \delta) - o(1)}$. The
secant between $\theta_* > 7857/12500$ and $P(16/25) < 33109/50000$
gives $g_s > 29/20$ (checked in exact rationals in
[evidence/main.py](evidence/main.py)); scaling $X \mapsto X^{\gamma / (g_s + \delta)}$
as $\delta \downarrow 0$ and $s \uparrow \theta_*$ yields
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

### Normalized positive-Fourier majorants and block dilution (upper brackets)

Suppose a trigonometric polynomial $M$ satisfies $M \ge F_{k, s_0}^{(p)}$
pointwise, $M(0) = 1$, $\widehat{M} \ge 0$, $\deg M < 3^k$, and
$c := \int_0^1 M$. Use the Fourier coefficients $\widehat{M}(r) \ge 0$
directly as digit probabilities. Put $A := 2^k, B := 3^k$. Reduction
modulo $B$ shows that an $n$-fold product of $M$ at frequencies
$A^j B^{n - 1 - j}$ has constant coefficient $c^n$, and the same
reduction gives constant coefficient $c^h$ whenever only $h \le n$
blocks are active. Pointwise nonnegativity gives $\max_r p_r \le c^h$
and $0 \le M \le 1$.

For any rational dilution proportion $t = h / m \in (0, 1]$, keep
$h$ active copies of $M$ per $m$-block superblock (filling the remaining
$m - h$ slots with $1 \ge M$) and apply the deletion argument across
superblocks: deleting the first $d$ blocks with
$2 \deg(M)(A / B)^d / (B - A) < 1$ places the digit support inside an
interval of width $< B^n$, giving immediate exponential separation for
the homogeneous self-similar measure $\mu$ of contraction
$\lambda = (A / B)^n$ and maximum digit weight $\le c^{(1 - o(1)) t n}$.
By claims-checked **Shmerkin (2019, Theorem 1.11)**, for every $q > 1$,
$\sum p_r^q \le (\max p_r)^{q - 1}$ gives
$D_\mu(q) = \min\bigl(\frac{\ln \sum p_r^q}{(q - 1)\ln \lambda},\; 1\bigr) \ge \min\bigl(1,\; -\frac{(1 - o(1)) t \ln c}{k g}\bigr)$.
Sending $q \to \infty$ yields every Frostman exponent strictly below
$\min(1, -t \ln c / (k g))$. Integrating the Fejér kernel at scale $2 X$
in dyadic annuli around the finitely many integers meeting the support,
taking $n \to \infty$, applying Hölder across the $m$ cyclic shifts of
the active pattern (where the geometric mean of the $m$ shifts equals
the $t$-th power of the full product), and passing to arbitrary
$t \in [0, 1]$ by continuity proves

$$\chi_p(t s_0) \;\le\; \max\!\left(0,\; 1 + \frac{t \ln c}{k g}\right) \qquad (0 \le t \le 1).$$

When $-\ln c / (k g) > 1$, setting $t := k g / \ln(1/c) \in (0, 1)$
yields $\chi_p(t s_0) = 0$ and $\theta_*(p) \le t s_0 = \frac{s_0 k g}{\ln(1/c)}$.
Fixed-point $Z = 2^{54}$ continuum majorants (exact-int64 FFT + fourth-derivative
curvature bounds, archived in [evidence/main.py](evidence/main.py) under
`--all-heavy`) at $(p, k, s_0, 2^{42} c)$ equal to
$(1/4, 9, 421/250, 114401577338)$, $(1/3, 8, 259/200, 171602355362)$,
and $(1/2, 8, 213/200, 171602355514)$ (the balanced row majorizes
$a = 399/400$, hence majorizes $a = 1$ including its zeros) yield
$\theta_*(1/4) < 1.683993121$, $\theta_*(1/3) < 1.294994024$, and
$\theta_*(1/2) < 1.064995086$.

### Perturbed and clipped digit-law lower bounds (via Shmerkin Theorem 1.11)

Fix $0 < p < 1/2$, put $r := s p / (2(1 - p)) < 1$,
$z := r^2 / (1 + r^2)$, and assume $H(z) := -z\ln z - (1 - z)\ln(1 - z) < g$.
Put $a_j := 2^j 3^{k - 1 - j}$, $A := 2^k$, $B := 3^k$, and let $Q$ be
any probability polynomial supported on binary subset sums
$\sum_{j=0}^{k-1} \varepsilon_j a_j$ ($\varepsilon_j \in \{0, 1\}$),
with $G := |Q|^2$, $c := \int_0^1 G > q^k$, and probability measure
$d\pi := G\,dt / c$.

**Step 1 (Normalized block transfer operator and derivative formula).**
First assume $Q$ has no zeros on the unit circle. Because
$\deg Q \le \sum_{j=0}^{k-1} a_j = B - A < B$, the only multiple of $B$
in $\operatorname{supp}\widehat{G}$ is $0$, so the block transfer
operator $(T_G h)(x) := B^{-1} \sum_{B y = A x \pmod 1} G(y) h(y)$
satisfies $T_G \mathbf{1} = \widehat{G}(0) = c$. Moreover, any difference
of two binary subset sums is $\sum \delta_j a_j$ ($\delta_j \in \{-1, 0, 1\}$);
if this is a multiple of $A = 2^k$, iteratively reducing modulo $2$
forces every $\delta_j = 0$, so $\widehat{G}(m A) = 0$ for all $m \ne 0$.
Since $(T_G e(n\cdot))(x)$ is supported solely on frequencies that are
multiples of $A$, multiplying by $G(x)$ and integrating leaves only the
zero frequency $\ell = -n$, giving
$\int_0^1 (c^{-1} T_G h)\,d\pi = \int_0^1 h\,d\pi$: the **normalized**
operator $c^{-1} T_G$ has stationary probability measure $\pi$. On
frequency $n$, output frequencies $A(n + j)/B$ ($|j| \le B - A$)
strictly decrease in magnitude for $|n| > A$, and the remaining
nonconstant frequencies $\pm A$ contract by $|\widehat{G}(B - A)| / c < 1$;
thus $(c^{-1} T_G)^l f \to \int f\,d\pi$ uniformly for every continuous
$f$, and the directional derivative of log spectral radius $\ln P(T_G)$
in continuous log-mask direction $f$ equals $\int f\,d\pi$.

Approximate $\ln(F_{k, s}^{(p)} / G)$ uniformly to error $\varepsilon$
by $2 \Re U$ ($U$ a real-coefficient polynomial with $U(1) = 0$). Choose
a polynomial $K$ with $K(1) = 0$ so that $Q_0 := Q + t K$ and
$Q_1 := Q + t(K + Q U)$ both have nonnegative coefficients for small
$t > 0$, giving $G_i := |Q_i|^2$ satisfying
$\ln G_1 \le (1 - t)\ln G_0 + t\ln F_{k, s}^{(p)} + t\varepsilon + O(t^2)$.
Multiplying over $(\ln X)/(k g) + O(1)$ blocks and applying Hölder to
the integer sum yields $\chi_{G_1} \le (1 - t)\chi_{G_0} + t\chi_p(s) + (t\varepsilon + O(t^2))/(k g)$.
Both finite nonnegative-digit laws $Q_0, Q_1$ satisfy the exact
squared-mask physical exponent formula of Clause (b) (via
claims-checked **Shmerkin 2019, Theorem 1.11** after fixed initial block
deletion at contraction $A / B$); since $c > q^k$, the positive branch
$\chi_{G_i} = 1 + \ln P(T_{G_i}) / (k g)$ applies near $t = 0$.
Dividing by $t$ and sending $t \downarrow 0$ then $\varepsilon \downarrow 0$
cancels the $K$-derivative and yields

$$k g \chi_p(s) \;\ge\; k g + \ln c + \int_0^1 \ln\!\left(\frac{F_{k, s}^{(p)}}{G}\right) d\pi.$$

A small generic positive perturbation of the constant term removes
unit-circle zeros, and continuity of $G \ln G$ extends this inequality
to all such $Q$ with $c > q^k$.

**Step 2 (Clipping error bound and exact unclipped marginal).**
Start from the unclipped product polynomial
$Q_*(w) := \prod_{j < k} \frac{1 + r w^{a_j}}{1 + r}$ with
$c_* := \int |Q_*|^2 = ((1 + r^2)/(1 + r)^2)^k$ and
$\pi_* := |Q_*|^2 / c_*$. Form the clipped polynomial $\widetilde{Q}$
retaining only binary words $\varepsilon \in \{0, 1\}^k$ with
$||\varepsilon|/k - z| \le k^{-1/3}$, and normalize
$Q := \widetilde{Q} / \widetilde{Q}(1)$ (note $\pi = |Q|^2 / c = |\widetilde{Q}|^2 / \widetilde{c}$
is invariant under positive scaling). Under the squared weights
$p_\varepsilon^2 / c_*$, $|\varepsilon| \sim \operatorname{Bin}(k, z)$,
so the discarded squared mass is $\delta_k^2 c_*$ with
$\delta_k = e^{-\Omega(k^{1/3})}$, while the retained word count is
$\le e^{(H(z) + o(1)) k} < q^{-k}$ for large $k$ (since $H(z) < g$).
Cauchy–Schwarz on $Q(1) = 1$ therefore gives $c > q^k$.

Writing $u := Q_* / \sqrt{c_*}$ and $\widetilde{u} := \widetilde{Q} / \sqrt{c_*}$,
Parseval gives $\|u - \widetilde{u}\|_2 = \delta_k$ and Cauchy–Schwarz
gives $\||\widetilde{u}|^2 - |u|^2\|_1 \le 2\delta_k$, whence
$\|\pi - \pi_*\|_1 \le (2\delta_k + \delta_k^2)/(1 - \delta_k^2) = O(\delta_k)$.
For any trigonometric polynomial supported on $\le 2^k$ frequencies,
Cauchy–Schwarz gives $\pi, \pi_* \le 2^k$ everywhere. On $[0, 2^k]$,
$|x\ln x - y\ln y| \le |x - y|(1 + k\ln 2) + |x - y|\ln(1/|x - y|)$
(for $|x - y| \le 1$), so Jensen's inequality gives
$|\int \pi\ln\pi - \int \pi_*\ln\pi_*| \le O(\delta_k(1 + k\ln 2 + \ln(1/\delta_k))) = o(1)$.
Because $0 < p < 1/2$, every factor of $F_{k, s}^{(p)}$ is bounded below
by $(1 - 2 p)^s > 0$ (no zeros!), so
$|\ln F_{k, s}^{(p)}| \le k s |\ln(1 - 2 p)|$ uniformly, giving
$|\int (\pi - \pi_*)\ln F_{k, s}^{(p)}| \le k s |\ln(1 - 2 p)| \|\pi - \pi_*\|_1 = o(1)$.
Thus replacing $\pi$ by the **unclipped** density $\pi_*$ in Step 1
changes the right-hand side by $o(1) = o(k)$:

$$k g \chi_p(s) \;\ge\; k g + \int_0^1 \pi_* \ln F_{k, s}^{(p)} - \int_0^1 \pi_* \ln \pi_* - o(k)$$

(using $\ln c + \int \pi \ln(1 / G) = -\int \pi \ln \pi$). Under the
unclipped product density $\pi_*$, any difference of two binary words
equal to $m a_j$ has all digits right of $j$ zero mod $3$ and left of
$j$ zero mod $2$, so only $m \in \{0, \pm 1\}$ occur and the single-phase
marginal of $a_j t$ is exactly $1 + 2 u \cos(2\pi t)$ with
$u := r / (1 + r^2)$. Expanding $\ln(1 + r e(t))$ ($r < 1$) gives per site
$\frac{1}{k}\int \pi_* \ln \pi_* = -\ln(1 + r^2) + 2 r u$ and
$\frac{1}{k}\int \pi_* \ln F_{k, s}^{(p)} = s\bigl(\ln(1 - p) + \frac{p}{1 - p} u\bigr)$.
Because $2 r = s p / (1 - p)$, the $u$-terms cancel identically; dividing
by $k$ and sending $k \to \infty$ proves

$$g \chi_p(s) \;\ge\; g + s \ln(1 - p) + \ln(1 + r^2).$$

Evaluating the roots in 110-dps interval arithmetic
([evidence/main.py](evidence/main.py)) gives
$\theta_*(1/4) > 1.668270112300$ and $\theta_*(1/3) > 1.219047923783$.

### Wiener pressure bound on $0 < s \le 8/5$

Replacing a signed digit measure by its total variation in the Fejér
integral and normalizing by its $\ell^1$ weight sum $R$ yields a
separated probability law with maximum digit weight $\le C / R$, to
which Shmerkin (2019, Theorem 1.11, $q \to \infty$) applies. Taking
Wiener truncations gives
$\chi_{1/4}(s) \le \max(\ln \|F_{k, s}^{(1/4)}\|_{\mathcal{A}} / (k g), 1 + \ln P_{1/4}(s) / g)$.
At $k = 6$, live exact-integer autocorrelation bounds across all 111
subintervals of $(0, 8/5]$ in [evidence/main.py](evidence/main.py) prove
$\|F_{6, s}^{(1/4)}\|_{\mathcal{A}}^{1/6} < \frac{3}{2}(3/4)^s(1 + (s/6)^2)$,
strictly below the clipped-entropy lower bound above, forcing
$\chi_{1/4}(s) \le 1 + \ln P_{1/4}(s) / g$ throughout $(0, 8/5]$.

### Zero-import lowers and exponential minorant obstruction

Telescoping nonnegative-Fourier transfer comparisons
$J(3^k u)\prod_{i < k} W_{p, s}(3^{k-i} 2^i u / (2\pi)) \ge G(3 u) J(2^k u)$
with $c_0 > q^k$ (live 105-dps interval verification in
[evidence/main.py](evidence/main.py)) certify wholly zero-import
$\theta_*(1/4) > 204/125$ ($k = 3$) and $\theta_*(1/3) > 11/10$ ($k = 1$),
while the 14-step interval transfer $\min T_{1/2, 3/5}^{14} \mathbf{1} > (714/1000)^{14}$
combined with the odd-grid cosine product identity proves zero-import
$\theta_*(1/2) > 3/5$.

For the minorant obstruction, put
$Z(t) := \frac{1}{5} |\sum_{j=0}^4 e(2 j t)|^2$ ($\widehat{Z} \ge 0$,
$\widehat{Z}(0) = 1$) and insert $Z$ at every 6th site ($Z_{\mathrm{per}}$).
Since $\widehat{Z_{\mathrm{per}} - 1} \ge 0$ and $\widehat{m}_n \ge 0$,
we have $\int m_n \le \int m_n Z_{\mathrm{per}} \le e^{o(n)} \int F_{n, s}^{(1/4)} Z_{\mathrm{per}}$
on both the circle and the mod-$3^n$ triadic grid. At $s = 331/200$,
live 384-bit exact-integer supersolution certification in
[evidence/main.py](evidence/main.py) proves that the 6-step $Z$-weighted
transfer operator has spectral radius strictly $< q^6$, and monotonicity
extends this to all $s \ge 331/200$.

---

## Proof of (d): depth-34 joint sequence, dyadic-neighbor law, and zero-entropy saturation

### Part (i): depth-34 joint interval induction and 1,753-digit witness

On $I_u := [u - 3/10, u + 3/10]$ with energy endpoint weight $31/20$
and Fourier endpoint weight $24/5$, even $u$ lifts to $3 u / 2$ with
$e_1 = q y \in [-1/5, 1/5]$, $D = 0$,
$e_1^2 + \frac{31}{20}(e_1^2 - y^2) \le 0$, and
$\psi_{1/4}(e_1) + \frac{24}{5}(e_1^2 - y^2) \le 0$. For the
second-derivative interpolation remainder on each linear piece of
$\Phi(y) := \sum_{j=1}^b \psi_{1/4}(e_j(y)) + \frac{24}{5}(e_b(y)^2 - y^2)$
($e_j'(y) = q^j$), differentiating $\psi_{1/4}(e) = -\frac{1}{2}\ln(1 - \frac{3}{4}\sin^2(\pi e))$
twice gives

$$\psi_{1/4}''(e) \;=\; \frac{3\pi^2}{4}\cdot\frac{1 - \frac{5}{4}\sin^2(\pi e)}{\bigl(1 - \frac{3}{4}\sin^2(\pi e)\bigr)^2} \;=\; \frac{\pi^2}{4}\!\left(\frac{25}{8} - 2\!\left(\frac{1}{y} - \frac{5}{4}\right)^2\right),$$

where $y := 1 - \frac{3}{4}\sin^2(\pi e) \in [1/4, 1]$ ($1/y \in [1, 4]$).
Thus $\psi_{1/4}''(e)$ attains its exact maximum $25\pi^2 / 32 = 7.7106...$
at $1/y = 5/4$ ($\sin^2(\pi e) = 4/15$) and its exact minimum
$-3\pi^2 = -29.6088...$ at $1/y = 4$ ($e = 1/2$), so
$|\psi_{1/4}''(e)| \le 3\pi^2$ on $\mathbb{R}$. Since
$\sum_{j=1}^b q^{2 j} < \sum_{j \ge 1} (4/9)^j = 4/5$, the downward
curvature of $\Phi$ satisfies

$$-\Phi''(y) \;\le\; \frac{4}{5}\cdot 3\pi^2 + \frac{48}{5} \;=\; \frac{12\pi^2 + 48}{5} \;=\; 33.28705... \;<\; \frac{168}{5},$$

while the energy objective $E(y) := \sum_{j=1}^b e_j(y)^2 + \frac{31}{20}(e_b(y)^2 - y^2)$
obeys $-E''(y) \le K_E = 31/10$. Exact rational interval induction
(archived under `--all-heavy` in [evidence/main.py](evidence/main.py))
clears every odd residue class modulo $2^b$ by depth $b \le 34$
(pending counts at depths $29..34$: `1598, 722, 300, 70, 8, 0`) with both
$\sum_{j=1}^b e_j^2 + \frac{31}{20}(e_b^2 - y^2) < \frac{359}{5000} D$
and $\sum_{j=1}^b \psi_{1/4}(e_j) + \frac{24}{5}(e_b^2 - y^2) < \frac{263}{1000} D$.
Telescoping endpoint potentials produces a single unbounded integer
sequence achieving both limits simultaneously; live 120-dps evaluation in
[evidence/main.py](evidence/main.py) verifies the explicit 1,753-digit
witness ($M_\infty = 7,119$, $L_{1/4}/M_\infty < 0.20565020$,
$S/M_\infty < 0.05574900$).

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

### Part (iii): zero-entropy saturation upper bound

From $\varepsilon_{j+1} - q\varepsilon_j = -d_j / 3$ with $\varepsilon_0 = 0$,
Parseval gives $S(v) = \int_0^1 \frac{|\widehat{d}(t)|^2}{9|1 - q e(t)|^2}\,dt$.
Using $\sum_{j \ge 0} d_j^2 = M_\infty(v) + 3 N_2(v)$ and
$\frac{1}{9|1 - q e(t)|^2} - \frac{1}{25} = \frac{6}{125}\cdot\frac{1 - q^2}{|1 - q e(t)|^2}|1 + e(t)|^2$,
setting $w_j := d_j + d_{j-1}$ ($d_{-1} := 0$) and
$G(w) := \int_0^1 \frac{1 - q^2}{|1 - q e(t)|^2} |\widehat{w}(t)|^2\,dt = \sum_{j, k \ge 0} q^{|j - k|} w_j w_k$
yields the exact discrete saturation identity

$$S(v) - \frac{M_\infty(v)}{25} \;=\; \frac{3 N_2(v)}{25} + \frac{6 G(w)}{125}.$$

Since the Gram multiplier $(1 - q^2)/|1 - q e(t)|^2$ has minimum $1/5$
(at $e(t) = -1$) and every failed alternation $d_{j+1} \ne -d_j$ gives
$w_{j+1}^2 \ge 1$, we have
$R(v) \le \sum_{j \ge 0} w_j^2 \le 5 G(w) \le \frac{625}{6}(S(v) - M_\infty(v)/25)$.
For $v \le X$ with $S(v)/M_\infty(v) \le 1/25 + \varepsilon(X)$, putting
$K := \lceil \log_{3/2}(2 X) \rceil + 1$ gives $M_\infty(v) \le K$ and
$R(v) = o(K)$. Padding the digit word $(d_0, \dots, d_{K-1})$ to length
$K$ reaches terminal center $n_K = 0$ and recovers $v$ uniquely; at most
$5 \binom{K}{r} 4^r$ words have $r$ failed alternations, giving at most
$X^{o(1)}$ integers $v \le X$ (equivalently $\log(1 + \#\{\cdots\}) = o(\log X)$;
the counted set may be empty if $\varepsilon(X) \to 0$ rapidly).
$\blacksquare$
