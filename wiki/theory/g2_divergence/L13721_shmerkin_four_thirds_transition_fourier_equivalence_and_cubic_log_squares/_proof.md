---
name: theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_proof
desc: |
  Complete proof of L13721: global binary separation and sharp 4/3
  phase transition in L13565, clustered L13543(a) phase thickening and
  (log b)^3 floor for individual squares, exact U(V) asymp F_(1/6)(V)
  and U(m, H) equivalence (H >= 3), Collatz observable H_(2/3) Fourier
  sandwich and Frostman exponent 1 via Shmerkin (2019) Thm 1.11, exact
  Mahler continuation threshold c_* > theta with full pole removal and
  Vivanti-Pringsheim proof, complete EF13 fixed-system proof of the
  unrestricted polynomial-doubling run floor, and zero-import sharp
  harmonic-height and band-harmonic run floors.
tags: []
sources: []
created: 2026-12-08T14:42:00Z
updated: 2026-12-08T22:53:40Z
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
any fiber $\sum_{i < N} \varepsilon_i y_i = s$ and for any real $a$,
the integers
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

Fix $E \ge 0$ and $q_0 \in (4/3, 2)$, and put $\gamma_q := \log_2 q_0 \in (\log_2(4/3), 1)$.
Split $[0, N)$ at the $E' \le E$ even steps into $E' + 1$ pure odd runs
$B_0, \dots, B_{E'}$ of lengths $L_0, \dots, L_{E'}$. For each
$r \in \{0, \dots, E'\}$, fix mask bits above $B_r$ via
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]]
Lemma 3.1 and clause (b) (at most $C_{q_0, E} q_0^{\sum_{j > r} L_j}$
choices) and bits below $B_r$ trivially ($2^{E' + \sum_{j < r} L_j}$
choices); then $B_r$ has pairwise distinct subset sums by Part (i),
leaving at most $1$ choice on $B_r$. Solving the simplex minimax
$\max_{\sum \ell_j = 1} \min_{0 \le r \le E'} (\sum_{j < r} \ell_j + \gamma_q \sum_{j > r} \ell_j)$
(attained at $\ell_r \propto \gamma_q^{E' - r}$) yields exponent

$$\gamma_q \frac{1 - \gamma_q^{E'}}{1 - \gamma_q^{E' + 1}} \;\le\; \gamma_q \frac{1 - \gamma_q^E}{1 - \gamma_q^{E + 1}},$$

proving the stated bound for every $q_0 \in (4/3, 2)$. Now, for a
**fixed** $E \ge 0$, as $q_0 \downarrow 4/3$ we have
$\gamma_q \downarrow \gamma := \log_2(4/3) \in (0, 1)$, so
$\gamma_q (1 - \gamma_q^E)/(1 - \gamma_q^{E + 1}) \to \gamma (1 - \gamma^E)/(1 - \gamma^{E + 1}) < \gamma$.
Choosing $q_0 > 4/3$ sufficiently close to $4/3$ (depending on $E$)
therefore yields a pointwise exponential base strictly below $4/3$.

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
$D_{1/10}((m + h)^2) \gg (\ell + 1)(\log b)^2$. By
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516]]
Section 4, on a reversed cost-$d(v)$ path from $v$ down to $1$ error
stays $< 2$ and contracts by $q$ on free steps, so
$D_{1/10}(v) \le d(v)(\lfloor\log_\rho 20\rfloor + 1) + 3 = 8 d(v) + 3$,
and [[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545(a)]]
gives $w(v) \ge d(v) + 1$, establishing the $(\log b)^3$ floor (and
$b^\eta (\log b)^2$ on sub-exponential blocks).

### Part (iii): exact $U(V) \asymp F_{1/6}(V)$ and $U(m, H)$ equivalence ($H \ge 3$)

Recall from
[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545]]
that $\delta_{-3/2}(v) := 2 v - 3 \lfloor 2 v / 3 \rfloor \in \{0, 1, 2\}$
and $G(v) := -\lfloor 2 v / 3 \rfloor$. By L13545 Lemma 1.2,
$-4/5 < G^i(v) - (-q)^i v < 6/5$ for all $i \ge 0$. If $j \ge 1$ has
the preceding $\min(j, 5)$ places empty across $V$, then either
$j \le 5$ (zero initial error, so $\|q^j v\| = 0$) or
$|G^j(v) - (-q)^j v| = q^5 |G^{j - 5}(v) - (-q)^{j - 5} v| < \frac{6}{5} q^5 = \frac{64}{405} < \frac{1}{6}$,
so $j \notin F_{1/6}(V)$. Thus each occupied column $u$ accounts for
at most five indices $j \in \{u + 1, \dots, u + 5\}$ in $F_{1/6}(V)$,
giving $F_{1/6}(V) \le 5 U(V)$. Conversely, setting
$n_j := \operatorname{round}((-q)^j v)$ and $a_j := 2 n_j + 3 n_{j+1}$
gives $|a_j| \le 2$, $2 v = \sum_j a_j (-3/2)^j$, and $a_j \ne 0$
forces $j$ or $j + 1 \in F_{1/6}(V)$; by L13545 Lemma 2.3 every carry
in $[-2, 2]$ dies in at most $4$ zero inputs, so each $j \in F_{1/6}(V)$
produces occupied columns only in $\{j - 1, \dots, j + 4\}$, giving
$U(V) \le 6 F_{1/6}(V)$.

Now fix $m \ge 1$ and $H \ge 3$, put $V := \{(m + h)^2 : 0 \le h < H\}$,
and $J := \lceil \log_\rho(48 H^2) \rceil = O(\log H)$ (so $h^2 q^j < 1/48$
for all $j \ge J$ and $0 \le h < H$). First observe single-integer
threshold rescaling: for any $v \in \mathbb{Z}_{\ge 1}$ and $a \le 1/5$,
two consecutive indices with $\|q^i v\|, \|q^{i+1} v\| < a$ satisfy
$|2 n_i - 3 n_{i+1}| < 5 a \le 1$, forcing $2 n_i = 3 n_{i+1}$ and hence
contraction of the error by $q$ along the run; therefore
$F_{a / c}(v) \le (1 + \lceil \log_\rho c \rceil) F_a(v)$ for all
$c \ge 1$.

- **Upper bound ($U(m, H) \ll w(m^2) + D_{1/(24 H)}(2 m) + \log H$):**
  If $j \ge J$ satisfies $\|m^2 q^j\| < 1/24$ and $\|2 m q^j\| < 1/(24 H)$,
  then $\|(m + h)^2 q^j\| < \frac{1}{24} + \frac{1}{24} + \frac{1}{48} < \frac{1}{6}$
  for all $0 \le h < H$, so $j \notin F_{1/6}(V)$. Hence
  $F_{1/6}(V) \le J + F_{1/24}(m^2) + F_{1/(24 H)}(2 m)$. Rescaling
  $1/24 = (1/6)/4$ gives $F_{1/24}(m^2) \le 5 F_{1/6}(m^2) \le 25 w(m^2)$,
  while at most $\lceil \log_\rho(24 H) \rceil$ indices satisfy
  $1/(24 H) \le 2 m q^j < 1$, giving
  $F_{1/(24 H)}(2 m) \le D_{1/(24 H)}(2 m) + \lceil \log_\rho(24 H) \rceil$.
  Applying $U(m, H) \le 6 F_{1/6}(V)$ yields the upper bound.
- **Lower bound ($w(m^2) + D_{1/(24 H)}(2 m) + \log H \ll U(m, H)$):**
  We have $w(m^2) \le U(m, H)$ (from $h = 0$), and $\log H \ll U(m, H)$
  by L13545(d) for $H \ge 5$ (and trivially for $H \in \{3, 4\}$ since
  $U(m, H) \ge w(m^2) \ge 1$). For any $j \ge J$ with $j \notin F_{1/6}(V)$,
  $\|(m + h)^2 q^j\| < 1/6$ and $h^2 q^j < 1/48$ force $(m^2 + 2 m h) q^j$
  to have signed nearest-integer error $\varepsilon_h \in (-3/16, 3/16)$
  for every $0 \le h < H$. Each successive difference
  $\varepsilon_{h + 1} - \varepsilon_h \in (-3/8, 3/8)$ therefore equals
  the common signed nearest-integer error $\theta_j$ of $2 m q^j$, whence
  $(H - 1)|\theta_j| = |\varepsilon_{H - 1} - \varepsilon_0| < 3/8$ and
  $\|2 m q^j\| < \frac{3}{8(H - 1)} \le \frac{3}{16} < \frac{1}{5}$
  (using $H \ge 3$). Consequently
  $F_{3/(8(H - 1))}(2 m) \le J + F_{1/6}(V)$. Rescaling from
  $3/(8(H - 1))$ down to $1/(24 H)$ has ratio $c = \frac{9 H}{H - 1} \le 13.5$
  (for $H \ge 3$), giving
  $D_{1/(24 H)}(2 m) \le F_{1/(24 H)}(2 m) \le 8(J + F_{1/6}(V)) \le 8 J + 40 U(m, H) \ll U(m, H)$.

---

## Proof of (c): Collatz observable Fourier equivalence and Mahler threshold

### Part (1): Wasserstein convergence, Fourier sandwich, and Frostman exponent $1$

By [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534(c)]],
$H_u(n) \ll_u 1 + b(n)$ pointwise. Decomposing $\{1, \dots, Y\}$ into
dyadic blocks of size $2^k$ and coupling the first $k$ parities via
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] bounds the
tail by $O_u(\alpha_u^k \log(2 Y))$ ($\alpha_u := (1 + u)/2$); summing
over $k \le \log_2 Y$ gives
$W_1(\operatorname{law}_{1 \le n \le Y} H_u(n), \mu_u) \ll_u \log(2 Y)\, Y^{-\gamma}$.

At $u = 2/3$, putting $t := 1 - \cos\theta \in [0, 2]$ gives
$|\mathbb{E}[e^{i\theta W}]|^2 = (1 + 4 t)^{-1}$ and
$|\mathbb{E}[e^{i\theta B}]|^2 = 1 - 4 t / 9$. Since
$(1 + 4 t)(1 - 4 t/9) = 1 + \frac{16}{9} t(2 - t) \ge 1$ and
$\ln(1 + 4 t) \le 4 t \le -9 \ln(1 - 4 t/9)$ on $[0, 2]$, multiplying
over scales $(2/3)^k$ yields
$|\widehat{\nu_{1/3}}(\xi)|^9 \le |\widehat{\mu_{2/3}}(\xi)| \le |\widehat{\nu_{1/3}}(\xi)|$.
Equivalence between `(T)` and power Fourier decay of $\mu_{2/3}$ follows
from [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516(d)]]
(since $p = 1/3 \ne 1/2$). Writing $W - 1 = B + 2 V$ with independent
$B \sim \mathrm{Bernoulli}(1/3)$ and $V \sim \mathrm{Geom}_0(3/4)$
exhibits $\nu_{1/3}$ as a convolution factor of $\mu_{2/3}$. Since
$\nu_{1/3}$ is exponentially separated at ratio $2/3$ and
$(1/3)^q + (2/3)^q \le (2/3)^{q - 1}$ for every $q > 1$, claims-checked
**Shmerkin (2019, Theorem 1.11)**
([[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|library card]])
gives $D_{\nu_{1/3}}(q) = 1$ for all $q > 1$, hence Frostman exponent
$1$ for $\nu_{1/3}$ and therefore for $\mu_{2/3}$.

### Part (2): Mahler continuation threshold $c_* > \theta$ (with pole removal)

Fix $0 < \theta < 1/2$, and put $S := \zeta(3/2) - 1$,
$a := \sqrt{3/8}$, $p_0 := 49/80$, $b_0 := p_0 - a = 0.00012756... > 0$,
$p(u) := p_0 + \frac{3}{8} u$, $\rho_0 := p(1) = 79/80$, and
$Y_t := \Lambda_{t, \theta}\sum_{j < t} p(u)^{t - 1 - j} S_j(u) \ge 0$.
Writing $\mathbf{1}_{3 \mid (m + 1)} = \frac{1}{3}(1 + \chi(m + 1))$,
the shortcut step yields

$$S_{j + 1}(u) \;=\; u \sum_{m \ge 1} \frac{u^{E_j(m)}}{(2 m + 1)^{3/2}} + a\bigl(S_j(u) + D_j(u)\bigr).$$

For $m \ge 16$, $(2 m + 1)^{-3/2} \le (17/33)^{3/2}(m + 1)^{-3/2} \le \frac{3}{8}(m + 1)^{-3/2}$
(since $17^3 \cdot 8^2 = 314432 < 323433 = 33^3 \cdot 3^2$). Setting
$L_j(u) := \sum_{m=1}^{15} u^{1 + E_j(m)} (2 m + 1)^{-3/2}$ and
$L := \sum_{m=1}^{15} (2 m + 1)^{-3/2}$, since $p - a = b_0 + \frac{3}{8} u$,
we have the coefficientwise inequality
$S_{j + 1} + b_0 S_j \preceq p S_j + a D_j + L_j$. Multiplying by
$p^{t - 1 - j}$ and summing $j = 0, \dots, t - 1$ telescopes
$S_{j + 1} - p S_j$:

$$S_t + b_0 \sum_{j < t} p^{t - 1 - j} S_j \;\preceq\; p^t S_0 + a \sum_{j < t} p^{t - 1 - j} D_j + \sum_{j < t} p^{t - 1 - j} L_j.$$

Every seed $1 \le m \le 15$ enters the $1 \leftrightarrow 2$ cycle in
at most $13$ steps and satisfies $1 + E_j(m) \ge (j - 11)/2$ for all
$j \ge 0$. Applying the monotone truncation $\Lambda_{t, \theta}$
(degrees $0 \le s \le \theta t$) therefore annihilates
$\Lambda_{t, \theta}(p^{t - 1 - j} L_j)$ whenever $j > 2\theta t + 11$,
leaving
$\Lambda_{t, \theta}\sum_{j < t} p^{t - 1 - j} L_j \le \frac{L \rho_0^{-12}}{1 - \rho_0} \rho_0^{(1 - 2\theta) t}$.
Putting $\eta_\theta := \rho_0^{1 - 2\theta} \in (0, 1)$ (as $\theta < 1/2$)
and $C_\theta := S + \frac{L \rho_0^{-12}}{1 - \rho_0}$, and noting
$|\chi| \le 2$ gives $|d_{\theta, t}| \le 2 Y_t \le 2 S / (1 - \rho_0) = 160 S$,
we obtain for every $t \ge 1$:

$$0 \;\le\; X_{\theta, t} + b_0 Y_t \;\le\; C_\theta \eta_\theta^t + a\, d_{\theta, t}, \qquad |d_{\theta, t}| \;\le\; 2 Y_t \;\le\; 160\, S.$$

**Pole removal and Vivanti–Pringsheim equivalence.** Because
$|d_{\theta, t}| \le 160 S$, the series
$\mathcal{D}_\theta(z) = \sum_{t \ge 1} \frac{d_{\theta, t}}{(t + 1)^2} z^t$
converges absolutely and uniformly on the closed unit disk $|z| \le 1$,
so $|\mathcal{D}_\theta(z)| \le 160 S$ for all $|z| \le 1$. If
$\mathcal{D}_\theta$ continues meromorphically to a neighborhood of
$z = 1$, boundedness inside $|z| < 1$ rules out any pole at $z = 1$,
making $\mathcal{D}_\theta$ holomorphic at $z = 1$. Since
$\eta_\theta < 1$, the corrected power series

$$H_\theta(z) \;:=\; \sum_{t \ge 1} \frac{C_\theta \eta_\theta^t + a\, d_{\theta, t}}{(t + 1)^2} z^t$$

is also holomorphic at $z = 1$, has radius of convergence $\ge 1$, and
has **nonnegative** coefficients ($C_\theta \eta_\theta^t + a\, d_{\theta, t} \ge X_{\theta, t} + b_0 Y_t \ge 0$).
By the Vivanti–Pringsheim theorem, the radius of convergence of
$H_\theta(z)$ strictly exceeds $1$ (say $> R > 1$), forcing
$b_0 Y_t \le C_\theta \eta_\theta^t + a\, d_{\theta, t} \ll (t + 1)^2 R^{-t}$,
i.e. $Y_t \ll e^{-\gamma' t}$ for some $\gamma' > 0$. Conversely,
$Y_t \ll e^{-\gamma' t}$ gives $|d_{\theta, t}| \le 2 Y_t \ll e^{-\gamma' t}$,
so $\mathcal{D}_\theta(z)$ is holomorphic on $|z| < e^{\gamma'}$.

**Equivalence $Y_t \ll e^{-\gamma' t} \iff c_* > \theta$.**
If $Y_t \ll e^{-\gamma' t}$, pick $\delta > 0$ with
$\delta \ln(1 / p_0) < \gamma' / 2$ and $\theta(1 + \delta) < 1/2$.
Whenever $E_j(n) \le \theta(1 + \delta) j$, setting
$t := j + 1 + \lceil \delta j \rceil$ gives $E_j(n) \le \theta t$, so
the constant term $p_0^{t - 1 - j}$ of $p(u)^{t - 1 - j}$ times
$(n + 1)^{-3/2} u^{E_j(n)}$ contributes to $Y_t$:
$(n + 1)^{-3/2} p_0^{\lceil \delta j \rceil} \le Y_t \ll e^{-\gamma' j}$,
forcing $(n + 1)^{3/2} \gg e^{(\gamma'/2) j}$ and hence
$E_j(n) \ge \theta(1 + \delta) j - B(1 + b(n))$, proving
$c_* \ge \theta(1 + \delta) > \theta$. Conversely, if $c_* > \theta$,
pick $c \in (\theta, c_*)$ and $\lambda \in (\theta / c, 1)$ with
$E_j(n) \ge c j - B(1 + b(n))$. In $Y_t$, indices $j \le \lambda t$
contribute $\le \frac{S}{1 - \rho_0} \rho_0^{(1 - \lambda) t - 1}$,
while indices $\lambda t < j < t$ with $E_j(n) \le \theta t < (\theta/\lambda) j$
force $B(1 + b(n)) \ge (c\lambda - \theta) t$, so
$\sum (n + 1)^{-3/2} \ll 2^{-c' t / 2}$ ($c' := (c\lambda - \theta)/B > 0$),
proving exponential decay of $Y_t$.

### Part (3): natural boundary of the spatial resolvent $\mathcal{G}_z(X)$

For $|z| \le 1$, $|c_n(z)| = |\sum_{j \ge 0} z^j u^{E_j(n)}| \le H_u(n) \ll_u 1 + b(n)$,
so $\mathcal{G}_z(X) = \sum_{n \ge 1} c_n(z) X^{n + 1}$ converges on
$|X| < 1$. Let $\zeta$ be a primitive $2^k$-th root of unity ($k \ge 0$).
By $2^j$-periodicity of $E_j(n)$, the periodic mean of
$u^{E_j(n)} \zeta^{n + 1}$ vanishes for $j < k$ and equals
$\alpha_u^{j - k} A_k(\zeta)$ for $j \ge k$ (where
$A_k(\zeta) := 2^{-k}\sum_{n=1}^{2^k} u^{E_k(n)} \zeta^{n + 1}$). For
$k = 0$, $A_0(1) = 1 \ne 0$. For $k \ge 1$, since $u \in \mathbb{Q} \cap (0, 1)$
and the cyclotomic polynomial $\Phi_{2^k}(X) = X^{2^{k - 1}} + 1$ is
irreducible over $\mathbb{Q}$, $A_k(\zeta) = 0$ would force
$u^{E_k(n)} = u^{E_k(n + 2^{k - 1})}$ for all $1 \le n \le 2^{k - 1}$,
contradicting $|E_k(n) - E_k(n + 2^{k - 1})| = 1$ (flipping the $k$-th
parity bit) and $u \ne 1$. Splitting $\sum_{n=1}^Y c_n(z)\zeta^{n + 1}$
at $j \le k_0 := \lfloor \log_2 Y \rfloor$ bounds the tail $j > k_0$ by
$O_u(\alpha_u^{k_0}\log(2 Y)) \to 0$, so the Cesàro mean of
$c_n(z)\zeta^{n + 1}$ converges to $\frac{z^k A_k(\zeta)}{1 - \alpha_u z} \ne 0$.
By Abel's radial limit theorem,
$\lim_{R \uparrow 1}(1 - R)\mathcal{G}_z(R \zeta) = \frac{z^k A_k(\zeta)}{1 - \alpha_u z} \ne 0$
on the dense set of dyadic roots of unity on $|X| = 1$, proving $|X| = 1$
is a natural boundary.

---

## Proof of (d): unrestricted polynomial-doubling and harmonic-height run floors

### Part (i): unrestricted $B_N \gg (\ln N\,\ln\ln N)^{1/\eta}$ via EF13 Theorem 3.1

Put $m := B_N + 1$ and $T := \lfloor N^{1/4} \rfloor$; we may assume
$m \le N^{1/8}$ (else $B_N \gg N^{1/8}$ already exceeds the claim).
Because an odd step adds $\delta < 3/5$ to bit height $h(x) = \log_2(x + 1)$
and an even step does not increase $h$, there are at least
$(N - \log_2 n)/2$ odd steps in $[0, N)$. Every maximal odd run starting
at $x$ has depth $d = v_2(x + 1) \le h(x)$, so some odd run starts at
height $\ge (N - \log_2 n)/(2 m) \gg N^{7/8} \gg N^{3/4}$. Since
consecutive maximal-odd-run entrance heights obey $h_{i + 1} < 2 h_i$,
the first passage indices $t_j$ across scales $U = U_j := 16^j h_0 \in [N^{1/2}, N^{3/4}]$
supply $\gg \ln N$ disjoint first crossings $[t_j, t_{j+1})$ with
$h_{t_j} < 2 U$, $h_i < 16 U$ for $i < t_{j+1}$, and $h_{t_{j+1}} \ge 16 U$,
each containing total odd depth $> (16 U - 2 U)/\delta > 23 U$.

Fix $r \ge 2$ ($r = \lfloor c_1 \ln\ln N \rfloor$ below) and suppose a
crossing $[t_j, t_{j+1})$ contains at most $r$ odd runs of depth $> T$.
Discard (1) all runs of depth $\le T$ (at most $m$ runs in the entire
orbit, total discarded depth $\le m T \le N^{3/8} < U / 4$ for large
$N$) and (2) all remaining runs of depth $< U / (2 r)$ (at most $r$
runs, total discarded depth $< U / 2$). The total discarded depth is
$V_{\mathrm{disc}} < \frac{3}{4} U < U$. Let $s$ be the number of
retained runs (each of depth $d_i \ge U / (2 r)$ and $> T$), $D$ their
total depth, $h_f$ the height at the first retained run, and
$o \le V_{\mathrm{disc}} < U$ the discarded odd depth after the first
retained run. Then $D > 22 U$, $h_f + \delta o < 2 U + \delta V_{\mathrm{disc}} < 3 U$,
$2 \le s \le r$ (since $d_0 \le h_f < 3 U < D$), and $D < 16 s U \le 32 r U$.

Following
[[theory/g0_cycles/L13500_fast_height_crossing_count/_proof|L13500 §§3–7]]
with parameter $r' := 2 r$, write $x_i + 1 = 2^{d_i} a_i$ ($a_i$ odd)
at the $s$ retained entrances. For $0 \le i \le s - 2$, the stretch
from the exit of retained run $i$ to the start of retained run $i + 1$
has $G_i \ge 1$ steps, $o_i$ of them odd ($\sum o_i \le o < U$), and odd
positive toll $B_i \le 2^{G_i}(3/2)^{o_i}$, satisfying
$2^{L_i} a_{i + 1} = 3^{E_i} a_i + B_i$ with $L_i := G_i + d_{i + 1}$
and $E_i := d_i + o_i$. Put $S_i := \sum_{k < i} L_k$ ($S_0 = 0$),
$N_* := S_{s - 1}$, $e_i := \sum_{k = i}^{s - 2} E_k$ ($e_{s - 1} = 0$),
and define the positive integer crossing vector $Z \in \mathbb{Z}_{> 0}^s$:

$$Z_0 := 3^{e_0} a_0, \qquad Z_{i + 1} := 2^{S_i} 3^{e_{i + 1}} B_i \qquad (0 \le i \le s - 2).$$

Its partial sums obey $Z_0 + \dots + Z_i = 2^{S_i} 3^{e_i} a_i$ (exact
$2$-adic valuation $S_i$; full sum $2^{N_*} a_{s - 1}$). The stretch
lengths $G_i$ cancel in the saving
$\sigma := N_* - \log_2 a_0 - \sum_{i = 0}^{s - 2} \log_2 B_i \ge D - h_f - \delta\sum o_i > D - 3 U > \frac{4}{5} D$.
Moreover $D - 3 U < N_* < 2 D + 5 U < 3 D$,
$\log_2(Z_0 + \dots + Z_{s - 1}) < 3 D$, hops satisfy
$U / (2 r) < L_i < 96 r U$, and the projective height
$H(Z) := \max_k Z_k / \gcd(Z_0, \dots, Z_{s - 1})$ obeys
$N_* - \log_2 s \le \log_2 H(Z) < 3 D$. Since $U \ge N^{1/2}$ and
$r = O(\ln\ln N)$, for large $N$ we have $U \ge 200 r \log_2(4 r)$,
forcing $\log_2 H(Z) > D / 2$ and $\log_2 H(Z) > 18 U \ge 16 s \log_2 s$,
hence $H(Z) \ge s^{16 s}$.

**Fixed system for Evertse–Ferretti (2013, Theorem 3.1).** Over
$K = \mathbb{Q}$ with places $S := \{\infty, 2, 3\}$ ($D_{\mathrm{deg}} = 1$,
$H^* = 1$, $R = s + 1$), define full-rank linear forms (each with
$|\det|_v = 1$, so $A_v = 1$):

- at $v \in \{\infty, 3\}$: $F_{k, v}(X) := X_k$ ($0 \le k \le s - 1$);
- at $v = 2$: $F_{0, 2}(X) := X_0 + \dots + X_{s - 1}$ and $F_{k, 2}(X) := X_k$ ($1 \le k \le s - 1$).

Put $\rho_{k, v} := |F_{k, v}(Z)|_v / \|Z\|_v \in (2^{-3 D}, 1]$ and
$u_{k, v} := -\log_{H(Z)} \rho_{k, v} \in [0, 6)$. Factoring out the
$\{2, 3\}$-free parts of $Z_k$ yields
$\prod_{v \in S} \prod_{k = 0}^{s - 1} \rho_{k, v} \le 2^{-\sigma} H(Z)^{-s} < H(Z)^{-s - 1/5}$,
so $\sum_{k, v} u_{k, v} > s + 1/5$. At each $v \in S$, the total
variation $\sum_{k=0}^{s-2} |u_{k+1, v} - u_{k, v}| < 22$ (exactly as
in `L13500` `(L3)`). Quantizing $g_{k, v} := \lfloor 100 s u_{k, v} \rfloor \in [0, 800 s]$
yields at most $P(s)^3$ exponent types with
$P(s) := (800 s + 1) 2^{s - 1} \binom{2202 s - 2}{s - 1} = e^{O(s)}$.
Setting $u'_{k, v} := g_{k, v} / (100 s)$ satisfies
$\sum_{k, v} u'_{k, v} > s + 1/5 - 3/100 > s + 1/16$; normalizing
$d_{k, v} := -\kappa u'_{k, v} \le 0$ with
$\kappa := (s + 1/16) / \sum u'_{k, v} \in (0, 1)$ produces a fixed
system depending only on the type with $\sum_{k, v} d_{k, v} = -s - 1/16$
($\varepsilon := 1/16$) and $\rho_{k, v} \le H(Z)^{d_{k, v}}$. Because
$H(Z) \ge s^{16 s} = \max\{(H^*)^{1/(3 R D_{\mathrm{deg}})}, s^{s / \varepsilon}\}$,
claims-checked **Evertse–Ferretti (2013, Theorem 3.1)**
([[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|library card]])
confines all such $s$-dimensional crossing vectors across all types to
at most $P(s)^3 N_{\mathrm{EF}}(s) = e^{O(s)}$ proper $\mathbb{Q}$-linear
subspaces of $\mathbb{Q}^s$.

**Exceptional-subspace separation.** Set
$q(r) := 1 + \lceil \log_{16}(96 r^2) \rceil$, so $16^{q(r)} \ge 16 \cdot 96 r^2$.
For any $s$ crossings $j_1 < \dots < j_s$ in the same residue class mod
$q(r)$ with the same $s$ retained runs, every hop of row $c$ strictly
exceeds every hop of row $a < c$ ($U_c / (2 r) \ge 768 r U_a > 96 r U_a$).
Replacing columns by their partial sums multiplies the matrix of rows
by a unit triangular matrix and puts $2^{S_i^{(a)}} \cdot (\text{odd})$
in entry $(a, i)$. Since $S_k^{(c)} - S_i^{(c)} > S_k^{(a)} - S_i^{(a)}$
for all $a < c$ and $i < k$, the anti-diagonal permutation
$\pi_0(a) = s - 1 - a$ achieves the strictly unique minimum $2$-adic
valuation in the determinant expansion, proving linear independence.
Hence each proper subspace holds at most $s - 1$ crossing vectors per
residue class mod $q(r)$, bounding the total number of crossings with
$\le r$ runs longer than $T$ by
$q(r)\sum_{s=2}^r (s - 1) P(s)^3 N_{\mathrm{EF}}(s) \le e^{C_0 r}$.

Taking $r := \lfloor c_1 \ln\ln N \rfloor$ ($c_1 < 1 / (2 C_0)$) makes
$e^{C_0 r} = o(\ln N)$, leaving $\gg \ln N$ crossings each supplying
$> r$ odd runs longer than $T$, whose right endpoints are globally
$> T$-separated in compressed time. Their translates of $C_T$ are
disjoint inside $C_N + C_N$, yielding
$b_N^{1 + \eta} \gg (\ln N\,\ln\ln N) b_T$, and strong induction proves
$B_N \gg_{n, \eta, C} (\ln N\,\ln\ln N)^{1/\eta}$.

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
