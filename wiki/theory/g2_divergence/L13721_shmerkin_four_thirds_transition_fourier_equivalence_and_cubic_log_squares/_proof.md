---
name: theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_proof
desc: |
  Complete proof of L13721: global binary separation and sharp 4/3
  phase transition in L13565, clustered L13543(a) phase thickening and
  (log b)^3 floor for individual squares, exact U(V) asymp F_(1/6)(V)
  equivalence, Collatz observable H_(2/3) Fourier sandwich and Frostman
  exponent 1 via Shmerkin (2019) Thm 1.11, exact Mahler continuation
  threshold c_* > theta, unrestricted polynomial-doubling run floor via
  Evertse-Ferretti (2013) Thm 3.1, and zero-import sharp harmonic-height
  and band-harmonic run floors.
tags: []
sources: []
created: 2026-12-08T14:42:00Z
updated: 2026-12-08T14:42:00Z
---

# theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_proof

[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|..]]

***

## Proof of (a): sharp $4/3$ transition in `L13565`

Put $y_i := T^i(n) + 1$, $E_i := E_i(n)$, $O_i := i - E_i$,
$\gamma_i := 3^{O_i} / 2^i$, $\kappa := 1 / (2 - \alpha) = 2.40942083...$,
and $\tau_{\mathrm{cross}} := 1 / \log_2(3/2) = 1.70951129...$.

### Part (i): global binary separation

For $\varepsilon \in \{0, 1\}^N$, the integers
$I(\varepsilon) := 2^{N - 1} \sum_{i < N} \varepsilon_i \gamma_i = \sum_{i < N} \varepsilon_i 2^{N - 1 - i} 3^{O_i}$
are pairwise distinct: at the largest index $d$ where
$\varepsilon_d \ne \varepsilon'_d$, dividing $I(\varepsilon) - I(\varepsilon')$
by $2^{N - 1 - d}$ leaves $\pm 3^{O_d}$ (odd) plus even integers. On
any fiber $\sum_{i < N} \varepsilon_i y_i = s$, the integers
$I(\varepsilon) - 2^{N - 1} a s = 2^{N - 1} \sum_{i < N} \varepsilon_i (\gamma_i - a y_i)$
lie inside a closed interval of length at most
$2^{N - 1} \sum_{i < N} |\gamma_i - a y_i|$, which contains at most
$1 + \lfloor 2^{N - 1} \sum_{i < N} |\gamma_i - a y_i| \rfloor$
integers.

### Part (ii): exact shell expectation and sharp $4/3$ transition

Write $y_i = \gamma_i(n + 1) + b_i$ with $b_0 = 0$,
$b_{i+1} = \frac{3}{2} b_i$ (odd $T^i(n)$), and
$b_{i+1} = \frac{b_i + 1}{2}$ (even $T^i(n)$), so $b_i \ge 0$. On
$n \in [2^L, 2^{L+1})$,
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] makes the
first $N \le L$ parities exact i.i.d. fair Bernoulli($1/2$), giving
$\mathbb{E}[b_{i+1} \mid \mathcal{F}_i] = b_i + 1/4$,
$\mathbb{E}[b_i] = i/4$, and
$\mathbb{E}\sum_{i < N} b_i = N(N - 1)/8$. Taking $a = 1/(n + 1)$ in
Part (i) gives $\mathbb{E}[M_N(n)] \le 1 + 2^{N - L} N(N - 1)/16$,
yielding $\mathbb{E}[M_L(n)] \le 1 + L(L - 1)/16$ and the upper bound
for $\tau \le 1$. For $1 < \tau \le 2\kappa$, fixing the last $N - L$
mask bits gives $M_N(n) \le 2^{N - L} M_L(n) \le L^3 2^{N - L}$ with
probability $1 - O(1/L)$. For the lower bound, by
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]
Section 1, outside $O_\varepsilon(2^{(1 - \delta_\varepsilon) L})$
starts in $[2^L, 2^{L+1})$ the orbit descends typically to
$b(T^s(n)) \le 2\varepsilon L$ at $s = (2\kappa + O(\varepsilon)) L$,
yielding $1 + \sum_{i < N} y_i \le C_0 2^{(1 + C_1 \varepsilon) L}$
and hence $M_N(n) \ge 2^N / |\operatorname{supp} c_N| \ge c_0 2^{N - (1 + C_1\varepsilon) L}$.
Letting $\varepsilon \downarrow 0$ gives
$(\log_2 M_N(n))/L \xrightarrow{\mathbb{P}} (\tau - 1)_+$, crossing
per-step base $4/3$ at $\tau_{\mathrm{cross}} = 1 / \log_2(3/2)$.

### Part (iii): sparse parity layers

Write $y_i = \gamma_i(n + 1 + S_i)$ with
$S_i = \sum_{t < i,\, t\text{ paid}} 1 / \gamma_t$ and
$D := \max_{0 \le i \le N} |E_i - i E / N|$. Choosing $a = 1/(n + 1)$
when $(1 - E/N)\alpha \le 1$ and $a = 1/(n + 1 + S_N)$ otherwise gives
$|\gamma_i - a y_i| \le E \cdot 3^{2 D} / (r + 1)$, so Part (i) yields
$\sup_{n \equiv r \pmod{2^N},\, n \ge 1} M_N(n) \le 1 + 2^{N - 1} N^2 3^{2 D} / (r + 1)$.
Under uniform sampling on $\binom{N}{E}$, hypergeometric concentration
gives $D = o(N)$ in probability, and conditioning on the first
$N - \lfloor \varepsilon N \rfloor$ parities shows
$\Pr(r \le 2^{(1 - \varepsilon) N}) \to 0$ whenever
$\min(E, N - E) \to \infty$, proving $M_N(n) = 2^{o(N)}$ in probability.

### Part (iv): pointwise fixed-$E$ minimax bound

Split $[0, N)$ at the $E' \le E$ even steps into $E' + 1$ pure odd runs
$B_0, \dots, B_{E'}$ of lengths $L_0, \dots, L_{E'}$. For each
$r \in \{0, \dots, E'\}$, fix mask bits above $B_r$ via
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]]
Lemma 3.1 (at most $C_{q_0, E} q_0^{\sum_{j > r} L_j}$ choices) and
bits below $B_r$ trivially ($2^{E' + \sum_{j < r} L_j}$ choices); then
$B_r$ has pairwise distinct subset sums by Part (i), leaving at most
$1$ choice on $B_r$. Solving the simplex minimax
$\max_{\sum \ell_j = 1} \min_r (\sum_{j < r} \ell_j + \gamma_q \sum_{j > r} \ell_j)$
(attained at $\ell_r \propto \gamma_q^{E' - r}$) yields exponent
$\gamma_q (1 - \gamma_q^{E'}) / (1 - \gamma_q^{E' + 1}) \le \gamma_q (1 - \gamma_q^E) / (1 - \gamma_q^{E + 1}) < \log_2(4/3)$.

---

## Proof of (b): cubic-log floor for individual squares and $U(V)$ equivalence

### Part (i): clustered `L13543(a)` and two-sided phase thickening

Suppose $y_0, \dots, y_N \in \mathbb{Z}_{\ge 1}$ obey
$2 y_i = 3 y_{i-1} + a_i$ ($|a_i| \le 2$), $y_0 \ge 3$,
$N \ge 2^{1000}$, and $5(1 + b(y_0)) \le N$. If the paid indices
$\{t : a_t \ne 0\}$ were covered by $f \le (\log_2 N)/100$ intervals
of diameter $\le \sqrt{N}$, picking one representative $t_r$ per
interval and applying Dirichlet's pigeonhole with $Q = 2^{20}$ produces
$m = 100 g \le 100 N^{1/5}$ and $d = \lfloor N/m \rfloor$ with
$|t - d l(t)| \le R \le 2 d / Q$ for every paid $t$. Setting
$D_0 = 6^R$, $Z = 2 D_0 y_0$, and
$S(X) = \sum_{t\text{ paid}} D_0 a_t q^{t - d l(t)} X^{l(t)}$ gives
$Z + S(q^d) = 2 D_0 q^N y_N \in 2^{d m} \mathbb{Z}_{(2)}$,
$q^N y_N \ge y_0 - 2 \ge y_0/3$, $\log_2 Z / (m d) < 0.2001$, and
$(K + \beta + \log_2(4(m + 1)) + 2)/(m d) < 10^{-4}$, contradicting
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543(a)]].

Now let $x > 0$, $B = \lfloor \log_\rho x \rfloor$, and
$y_i := \operatorname{round}(x q^{B - i})$ ($0 \le i \le B$). Then
$|2 y_{i+1} - 3 y_i| \le 2$, and every paid edge touches an index with
$\|x q^{B - i}\| \ge 1/10$. On each dyadic window $[s, 4 s]$ with
$s = 8^h \in [\sqrt{B}, B/8]$ (at least $(\log_2 B)/7$ windows), we
have $N = 3 s \ge 2^{1000}$, $y_s \ge \rho^s - 1/2 \ge 3$, and
$5(1 + b(y_s)) \le 5(3 + s\log_2(3/2)) \le 3 s$ (since
$5\log_2(3/2) = 2.92481250... < 3$). A maximal $4\ell$-separated set
$S_h \subset [s, 4 s]$ of $1/10$-far indices has size
$|S_h| > (\log_2 B)/200$. For each $j = B - i^*$ ($i^* \in S_h$), at
least one of $[j - \ell, j]$ or $[j, j + \ell]$ consists entirely of
$\tau_\ell$-far indices ($\tau_\ell := 1/(4 \cdot 3^{2\ell})$): if
$a \in [j - \ell, j]$ and $b \in [j, j + \ell]$ both had error
$< \tau_\ell$, then $|3^{b-a} n_b - 2^{b-a} n_a| < 2 \cdot 3^{2\ell}\tau_\ell = 1/2$,
forcing $3^{b-a} n_b = 2^{b-a} n_a$ and $\|x q^j\| < \tau_\ell < 1/10$,
contradiction. These $(\ell + 1)$-blocks are pairwise disjoint in
$[B/3, B]$, giving at least $\frac{\ell + 1}{1400}(\log_2 B)^2$ indices.

### Part (ii): cubic-log floor for individual squares

Apply Part (i) to $x = 2 m$ with $H = b(m)$ (or
$H = \lfloor \exp(b^\eta) \rfloor$, $0 < \eta < 1/5$) and
$\ell := \lfloor \frac{1}{2}\log_3(H/8) \rfloor \le B^{1/5}$, so
$H \tau_\ell \ge 2$. For each selected $j \in [B/3, B]$,
$|H^{-1}\sum_{h=0}^{H-1} e^{2\pi i h (2 m q^j)}| \le (2 H \tau_\ell)^{-1} \le 1/4$,
and adding $h^2 q^j$ shifts the mean by at most
$2\pi H^2 q^{B/3} < 1/4$, giving
$H^{-1}\sum_{h=0}^{H-1} \sin^2(\pi (m + h)^2 q^j) \ge 1/4$. Since
$\sin^2(\pi/10) = 0.09549150... < 1/8$, at least $H/8$ values of $h$
obey $\|(m + h)^2 q^j\| \ge 1/10$. Double-counting pairs $(h, j)$
yields at least $H/16$ integers $0 \le h < H$ with
$D_{1/10}((m + h)^2) \gg (\ell + 1)(\log b)^2$. On a reversed
cost-$d(v)$ path from $v$ down to $1$, error stays $< 2$ and contracts
by $q$ on free steps, so $D_{1/10}(v) \le d(v)(\lfloor\log_\rho 20\rfloor + 1) + 3 = 8 d(v) + 3$,
and [[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545(a)]]
gives $w(v) \ge d(v) + 1$, establishing the $(\log b)^3$ floor (and
$b^\eta (\log b)^2$ on sub-exponential blocks).

### Part (iii): exact $U(V) \asymp F_{1/6}(V)$ equivalence

By [[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545]]
Lemma 1.2, $-4/5 < G^i(v) - (-q)^i v < 6/5$. Five consecutive empty
columns contract the error to $< (6/5) q^5 = 64/405 < 1/6$, so
$F_{1/6}(V) \le 5 U(V)$. Conversely, setting
$n_j = \operatorname{round}((-q)^j v)$ and $a_j = 2 n_j + 3 n_{j+1}$
gives $|a_j| \le 2$ with $a_j \ne 0$ forcing $j$ or $j + 1 \in F_{1/6}(V)$;
by L13545 Lemma 2.3 every carry in $[-2, 2]$ dies in at most $4$ zero
inputs, giving $U(V) \le 6 F_{1/6}(V)$. Applying this to
$V = \{(m + h)^2 : 0 \le h < H\}$ above $J = \lceil\log_\rho(48 H^2)\rceil$
and rescaling thresholds yields $U(m, H) \asymp w(m^2) + D_{1/(24 H)}(2 m) + \log H$.

---

## Proof of (c): Collatz observable Fourier equivalence and Mahler threshold

By [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534(c)]],
$H_u(n) \ll_u 1 + b(n)$ pointwise. Decomposing $\{1, \dots, Y\}$ into
dyadic blocks of size $2^k$ and coupling the first $k$ parities via
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] bounds the
tail by $O_u(\alpha_u^k \log(2 Y))$ ($\alpha_u = (1 + u)/2$); summing
over $k \le \log_2 Y$ gives
$W_1(\operatorname{law}_{1 \le n \le Y} H_u(n), \mu_u) \ll_u \log(2 Y)\, Y^{-\gamma}$.

At $u = 2/3$, putting $t := 1 - \cos\theta \in [0, 2]$ gives
$|\mathbb{E}[e^{i\theta W}]|^2 = (1 + 4 t)^{-1}$ and
$|\mathbb{E}[e^{i\theta B}]|^2 = 1 - 4 t / 9$. Since
$(1 + 4 t)(1 - 4 t/9) = 1 + \frac{16}{9} t(2 - t) \ge 1$ and
$\ln(1 + 4 t) \le 4 t \le -9 \ln(1 - 4 t/9)$ on $[0, 2]$, multiplying
over scales $(2/3)^k$ yields
$|\widehat{\nu_{1/3}}(\xi)|^9 \le |\widehat{\mu_{2/3}}(\xi)| \le |\widehat{\nu_{1/3}}(\xi)|$.
Writing $W - 1 = B + 2 V$ with independent $B \sim \mathrm{Bernoulli}(1/3)$
and $V \sim \mathrm{Geom}_0(3/4)$ exhibits $\nu_{1/3}$ as a
convolution factor of $\mu_{2/3}$. Since $\nu_{1/3}$ is exponentially
separated at ratio $2/3$ and $(1/3)^q + (2/3)^q \le (2/3)^{q - 1}$ for
every $q > 1$, claims-checked **Shmerkin (2019, Theorem 1.11)**
([[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|library card]])
gives $D_{\nu_{1/3}}(q) = 1$ for all $q > 1$, hence Frostman exponent
$1$ for $\nu_{1/3}$ and therefore for $\mu_{2/3}$.

For the Mahler threshold, putting $a = \sqrt{3/8}$, $p_0 = 49/80$,
$b_0 = p_0 - a = 0.00012756... > 0$, $\rho_0 = 79/80$, and
$Y_t = \Lambda_{t, \theta}\sum_{j < t} p^{t-1-j} S_j$ yields
$a d_{\theta, t} \ge X_{\theta, t} + b_0 Y_t - O_\theta(\rho_0^{(1 - 2\theta) t})$
and $|d_{\theta, t}| \le 2 Y_t$. By Vivanti–Pringsheim, meromorphic
continuation of $\mathcal{D}_\theta(z)$ across $z = 1$ is equivalent to
exponential decay of $Y_t$, which holds iff $c_* > \theta$ (strictly
excluding $c_* = \theta$ by choosing $t = j + 1 + \lceil \delta j \rceil$
with $\delta \ln(1/p_0) < \gamma' / 2$). For the spatial resolvent
$\mathcal{G}_z(X)$, at any primitive $2^k$-th root of unity $\zeta$,
$2^j$-periodicity of $E_j(n)$ and irreducibility of
$\Phi_{2^k}(X) = X^{2^{k-1}} + 1$ over $\mathbb{Q}$ (together with
$|E_k(n) - E_k(n + 2^{k-1})| = 1$ and $u \in \mathbb{Q} \cap (0, 1)$)
force $A_k(\zeta) \ne 0$, giving nonzero radial limit
$\lim_{R \uparrow 1} (1 - R)\mathcal{G}_z(R \zeta) = z^k A_k(\zeta)/(1 - \alpha_u z) \ne 0$
on a dense set of $|X| = 1$, so $|X| = 1$ is a natural boundary.

---

## Proof of (d): unrestricted polynomial-doubling and harmonic-height run floors

### Part (i): unrestricted $B_N \gg (\ln N\,\ln\ln N)^{1/\eta}$

Put $m := B_N + 1$ and $T := \lfloor N^{1/4} \rfloor$ (assuming
$m \le N^{1/8}$, else the bound is immediate). Since at least
$(N - \log_2 n)/2$ steps are odd and an odd run starting at $x$ has
length $\le h(x)$, consecutive entrance heights grow by $< 2$, giving
$\gg \ln N$ disjoint first crossings of height from scale $U$ to $16 U$
with $N^{1/2} \le U \le N^{3/4}$. If a crossing has $\le r$ odd runs
longer than $T$, discarding runs of depth $\le T$ (cost $\le m T < U/4$)
and remaining runs of depth $< U / (2 r)$ (cost $\le U/2$) from the
$> 23 U$ odd steps leaves between $2$ and $2 r$ retained runs of depth
$\ge U / (2 r)$ and total depth $> 22 U$. Writing $x + 1 = 2^d a$
($a$ odd) at successive retained entrances yields the exact integer
identity $2^{G + d'} a' = 3^{d + o} a + B$ ($B > 0$ odd). Bounded
variation gives $e^{O(r)}$ rounded exponent profiles, and claims-checked
**Evertse–Ferretti (2013, Theorem 3.1)**
([[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|library card]])
confines the crossing vectors to $e^{O(r)}$ proper subspaces; strictly
separated $2$-adic valuations across separated height scales allow at
most $2 r - 1$ vectors per subspace per scale class, bounding crossings
with $\le r$ long odd runs by $e^{O(r)}$. Taking $r := c_1 \ln\ln N$
leaves $\gg \ln N$ crossings each supplying $> r$ globally
$> T$-separated right endpoints in compressed time; disjoint translates
of $C_T$ in $C_N + C_N$ yield $b_N^{1 + \eta} \gg (\ln N\,\ln\ln N) b_T$,
and strong induction yields $B_N \gg_{n, \eta, C} (\ln N\,\ln\ln N)^{1/\eta}$.

### Part (ii): zero-import sharp harmonic-height and band-harmonic floors

Every maximal odd block of length $\ell$ starting at height
$h_{\mathrm{start}}$ obeys $\ell \le h_{\mathrm{start}}$ (since
$2^\ell \mid (x + 1)$), contributing $\le 1$ to $\mathcal{H}_N$ while
increasing $\ln h$ by at most $\ln \alpha$. On every even step
($x \ge 2$ even, $h = \log_2(x + 1)$, $h' = \log_2(x/2 + 1)$),
$1/h \le \ln(h / h') / (\alpha \ln \alpha)$ (equality at $x = 2$, and
for $x \ge 4$, $h - h' \ge \log_2(5/3) > \alpha \ln \alpha$). Summing
over the $B_N + 1$ odd blocks and telescoping $\ln h$ proves
$\mathcal{H}_N \le (1 + 1/\alpha)(B_N + 1) + \ln h(0)/(\alpha \ln \alpha)$,
asymptotically sharp on the $1 \leftrightarrow 2$ cycle.

For any height set $E \subset [1, \infty)$, define the potential
$\Phi(h) := \int_1^h \mathbf{1}_{\operatorname{dist}(y, E) \le 1}\, dy/y$.
Every selected odd step ($h \in E$) increases $\Phi$ by at least
$\delta / (\alpha h)$, every selected even step decreases $\Phi$ by at
least $\delta / h$, and each whole odd block increases $h$ by a factor
at most $\alpha$, contributing at most $W(E)$ upward variation. Since
total downward variation is at most total upward variation plus
$\Phi(h(0)) \le (B_N + 1) W(E) + \ln h(0)$, combining odd and even
contributions yields
$\sum_{t < N,\, h(t) \in E} 1/h(t) \le \frac{\alpha + 1}{\delta}(B_N + 1) W(E) + \frac{\ln h(0)}{\delta}$.
$\blacksquare$
