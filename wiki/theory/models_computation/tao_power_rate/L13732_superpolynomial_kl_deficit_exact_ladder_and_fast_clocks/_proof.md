---
name: theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_proof
desc: |
  Complete proof of L13732: ratio-lambda entropy recurrence and
  linear-transport KL seed for the superpolynomial KL deficit upper bound,
  stationary signed overlap identity and ballot-bridge + Doeblin
  finite-mixing collective lower bound k^(-7/2) e^(-I(sigma) k)/ln k, exact
  forced-row elimination for KL levels 19/21/22, unbanded Gibbs fast-clock
  pressure gates and fair central-window routing, finite-level obstruction
  f <= gamma_L, and typical-target / quinary controls.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_proof

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|..]]

***

## Proof of (a): superpolynomial KL deficit and collective stationary lower bound

### Part (a1): superpolynomial upper bound

**Step 1: Quantitative ratio-$\lambda$ entropy recurrence.**
Let $\mathcal{P}$ denote the fair-gap prepending operator on $\mathbb{Z}_3$,
let $J_h(\nu)$ be the expected chi-square divergence of the $h$-th ternary
digit of a law $\nu$ from uniform conditional on the lower digits (with
$J_h := J_h(\mu)$ for the stationary law $\mu$), and set
$F_i(h) := \sup_\nu J_h(\mathcal{P}^{h - i} \nu)$ for integers $h \ge i \ge 1$.
By digit data processing $J_{h + 1}(\mathcal{P}\eta) \le J_h(\eta)$
([[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
Lemma 2.1), both $J_h$ and $F_i(h)$ (for fixed $i$) are nonincreasing in $h$.
Fix any $\lambda < 1/K_* = 1 - \sigma/2$, and choose $v$ with
$\sigma/2 < v < 1 - \lambda$. Peeling off $r = \lfloor v h \rfloor$ fair
gaps in the
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]]
convolution rule and the
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]]
entropy budget (Eq. 10, applied at $r = \lfloor v h \rfloor$ in place of the
fixed ratio $10 m$) bounds the omitted-total probability
$\mathbb{P}(N(L_r) < \ell) \le \mathbb{P}(L_r < \sigma h)$ exponentially in $h$
uniformly for all $\ell \le h$, since $2 v > \sigma$. Average over the height
interval $r + \lceil \lambda h \rceil \le \ell \le h$: because $v < 1 - \lambda$,
this interval has positive relative length at least $(1 - \lambda - v) h$, while
the sum of conditional digit contraction budgets across all $\ell \ge 1$ is
$O(\ln h)$ and every $\ell$ in this interval leaves remaining precision
$\ell - r \ge \lceil \lambda h \rceil$. Selecting the height $\ell$ in
$[r + \lceil \lambda h \rceil, h]$ with minimal contraction $\bar{k}_{r, \ell}$
gives $\bar{k}_{r, \ell} = O_{\lambda, v}(\ln h / h)$. Whenever
$\lceil \lambda h \rceil \ge i$, monotonicity of $F_i$ together with
$h \ge \ell$ and $\ell - r \ge \lceil \lambda h \rceil$ yields

$$
F_i(h) \le F_i(\ell) \le \bar{k}_{r, \ell}\, F_i(\ell - r)
\le O_{\lambda, v}\!\left(\frac{\ln h}{h}\right) F_i(\lceil \lambda h \rceil),
$$

and identically $J_h \le O_{\lambda, v}(\ln h / h)\, J_{\lceil \lambda h \rceil}$
at the stationary law. Iterating at the stationary input yields

$$
J_h \le \exp\!\left[
  -\frac{(\ln h)^2}{2\ln(1/\lambda)} + O_\lambda(\ln h \ln\ln h)
\right].
$$

Summing the tail $h > m$, applying the entropy chain rule, and using Pinsker's
inequality gives the stationary $L^1$ lifting modulus bound

$$
\omega(m) = \sup_{N \ge m} \|\rho_N - \operatorname{Lift}\rho_m\|_1
\ll_b \exp\!\left(-b (\ln m)^2\right)
\qquad\text{for every } b < \frac{1}{4\ln K_*}.
$$

We also use the finite-iteration version of the same contraction via $F_i$: if
a terminal probability density $G$ has precision $m$, then $\mathcal{P}^t G$
agrees with $\rho_t$ through digit $t$, remains constant above precision
$t + m$, and whenever $\lambda^j (t + i) \ge i$ with slack for $1 \le i \le m$,
iterating the $F_i$ recurrence $j$ times bounds each remaining digit's
conditional information by $J_{t + i}(\mathcal{P}^t G) \le F_i(t + i) = O_j((\ln t / t)^j)$
for fixed $j$ and $m = O(t)$, giving
$\|\mathcal{P}^t G - (\operatorname{av} G)\operatorname{Lift}\rho_t\|_1 = O_j(\sqrt{m}\,(\ln t / t)^{j/2})$.

**Step 2: Linear $L^1$ transport and KL seed construction.**
For a gap word $w$ of length $j$ and gap sum $s$, write
$\operatorname{wt}(w) = 3^j 2^{-s}$ and $\operatorname{off}(w) = Y_j$.
Its transfer $T_w$ sends a density $f$ to $\operatorname{wt}(w) f(y)$ at
$x = \operatorname{off}(w) + \operatorname{wt}(w) y$ (and $0$ off that
cylinder), with Haar mean $2^{-s}\operatorname{av} f$. Take integer
parameters $d = \lfloor k/50 \rfloor$, $p_0 = 8 d$, $q = p_0 + d = 9 d$,
$p = 40 d$, $t = d$, and $m = \lfloor d / 1024 \rfloor$, so $p + t + q = 50 d \le k$.
Start with $p_0$ selected letters followed by $d$ stationary digits (seed
precision $q$), later extend the selected prefix to $p$ letters in blocks of
length $d$, and finish with $t$ free letters. In each selected block of length
$z$, retain the central degree window $|s - 2 z| \le z / 128$.

In the initial $p_0$ letters, cut at the last minimum of
$L_j - (\sigma + 1/4) j$ (including $j = 0$) and discard cuts later than $m$;
a cut beyond $m$ requires $L_j \le (\sigma + 1/4) j$ for some $j > m$, which
has probability $O(e^{-I(\sigma + 1/4) m})$. Write $u$ for the word through
the cut. By the same geometric tail, $\sum_u 2^{-\deg u} = O(1)$ even summed
over all cut lengths. After the cut, the real offset of the remaining initial
segment is at most $\frac{1}{3}\sum_{j \ge 1} 2^{-j/4}$, and subsequent
central blocks keep the total real offset bounded.

Factor $T_u$ outside the comparison. By
[[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07]],
at fixed degree of the remaining selected prefix, distinct words have distinct
integer sources by numerator decoding; with common weight $w_0$ and bounded
real offset, their sources lie in an interval of length $O(1/w_0)$, so at
continuation precision $Q$ their transfer of $|f|$ is bounded by
$O(1 + 3^Q w_0)\operatorname{av}|f|$. Setting $g = 2 - \sigma - 1/128$,
after factoring out the cut a prefix of $S$ selected letters has weight at
most $2^{-g S + m/4}$, so the condition $3^Q w_0 \le 1$ at the first stage
($S = p_0 = 8 d$, $Q = 2 d$) and final stage ($S = p = 40 d$, $Q = q + t = 10 d$)
follows from the two packing gates

$$
8 g - \frac{1}{4096} > 2\sigma, \qquad 40 g - \frac{1}{4096} > 10\sigma,
$$

both checked directly in `evidence/main.py`. Summing degrees costs $O(k)$ with
a bounded number of block comparisons independent of $k$ (linear $L^1$
transport).

**Step 3: Tilting the renewal operator to bound $1 - \gamma_k$.**
Let $Z_u$ be the remaining initial selected transfer of $\rho_d$ after
factoring out $T_u$, and for a target loss $\varepsilon > 0$ define the seed
on $D_k$ by

$$
w = \tfrac{1}{2} \sum_u T_u (Z_u - \varepsilon)_+ .
$$

Because the initial selected events are disjoint, converting $w$ to a physical
density $f(z) = w(d_z z)/d_z$ on units ($d_z = 1$ for $z \equiv 2 \bmod 3$,
$d_z = 2$ for $z \equiv 1 \bmod 3$) gives $f \le \rho_q / 2$, with deficit
consisting of the omitted events plus a clipping loss dominated by
$\varepsilon G$, where $G$ is a constant multiple of the physical conversion
of $\sum_u T_u 1$ and therefore has bounded mean and precision at most
$m + 1$.

At each intermediate block comparison, replacing $\operatorname{Lift}\rho_z$
by the next selected transfer costs at most $\omega(z)$ plus the degree-window
rejection probability in $L^1$. At the final comparison,
$\mathcal{P}^t \rho_q = \rho_{t+q}$ identically, while smoothing $G$ to
$(\operatorname{av} G)\operatorname{Lift}\rho_t$ via four contractions at
$\lambda = 1/5$ yields $O(k^{-3/2}(\ln k)^2)$ error (beating the $O(k)$
packing cost), and replacing $\rho_t$ by $\rho_{t+q}$ costs at most
$\varepsilon \omega(t)$. Thus $\mathcal{P}^t f$ dominates
$(\frac{1}{2} - O(\varepsilon))\operatorname{Lift}\rho_d$ up to an $L^1$
negative-part error of

$$
O\!\left(
  \omega(d) + \Pr(\text{omission}) +
  \varepsilon \bigl[\omega(t) + \|\mathcal{P}^t G - (\operatorname{av} G)\operatorname{Lift}\rho_t\|_1\bigr]
\right).
$$

Choosing $\varepsilon = \exp(-b'(\ln k)^2)$ with $b < b' < 1/(4\ln K_*)$
makes all packed errors $o(\varepsilon)$ (since $d = t = \lfloor k/50 \rfloor$
preserves the leading $(\ln k)^2$ coefficient while the omission probabilities
are exponentially small in $k$). Clipping each lower bound at zero and
summing over disjoint initial events yields $K_1^{p+t} w \ge (1 - O(\varepsilon)) w$,
where $K_\theta = (I - 4^{-\theta} P)^{-1} (F_\theta - 4^{-\theta} P)$ is the
one-division Krasikov–Lagarias renewal operator on $D_k$ (every intervening
lift agrees by precision $p + t + q \le k$). Every retained full word has
physical weight $\operatorname{wt}/d_z \le 2^{-\kappa(p+t)}$ for a fixed
$\kappa > 0$, so tilting to $\theta = 1 - C\varepsilon / (p + t)$ absorbs the
$1 - O(\varepsilon)$ loss and gives $K_\theta^{p+t} w \ge w$. By
superadditivity, $\sum_{i < p+t} K_\theta^i w$ is a nonzero subsolution of
$F_\theta$; comparing against the positive left Perron vector of every policy
proves $\gamma_k \ge \theta$, hence
$1 - \gamma_k \ll_b k^{-1}\exp(-b(\ln k)^2)$ (with the $k^{-1}$ factor coming
directly from $(p + t)^{-1} = \Theta(k^{-1})$).

---

### Part (a2): exact stationary overlap, ballot-bridge lower bound, and Doeblin mixing

**Stationary overlap identity.**
Recall $g_i \sim \operatorname{Geom}(1/2)$ i.i.d. ($\Pr(g_i = l) = 2^{-l}$ for
$l \ge 1$), $L_i = \sum_{j=1}^i g_j$, $X_i = L_i - \sigma i$,
$Y_k = \sum_{i=1}^k 3^{i-1} 2^{-L_i} \in \mathbb{Z}_3$,
$\rho_k(x) = 3^k \Pr(Y_k \equiv x \bmod 3^k)$ on $\mathbb{Z}/3^k\mathbb{Z}$
with uniform probability measure $\operatorname{av}(h) = 3^{-k}\sum_{x \bmod 3^k} h(x)$
and $\|h\|_1 = \operatorname{av}(|h|)$, $f_k = \rho_k - \operatorname{Lift}\rho_{k-1}$,
$U(x) = 4x + 1$, and $A f(x) = \frac{3}{4}\sum_{j \ge 0} 4^{-j} f(U^j x)$.
Writing the first gap as $u + 2 j$ ($u \in \{1, 2\}$, parity weights $2/3$ and
$1/3$, conditional geometric weight $\frac{3}{4} 4^{-j}$) gives
$f_{k+1}((1 + 3 z) 2^{-u}) = \frac{3}{2^{u - 1}} (A f_k)(z)$ on
$u \in \{1, 2\}$ (and $0$ on $3 \mid y$), so averaging over $y \bmod 3^{k+1}$
yields $\|f_{k+1}\|_1 = \|A f_k\|_1$. Since $4 A f = 3 f + A f \circ U$,
averaging $|4 A f_k| = |3 f_k + A f_k \circ U|$ gives the exact drop identity

$$
\|f_k\|_1 - \|f_{k+1}\|_1
= \frac{2}{3}\operatorname{av}\!\left[
    \min(3|f_k|, |A f_k \circ U|)\,\mathbf{1}_{f_k(A f_k \circ U) < 0}
  \right],
$$

and pairing consecutive terms $(2 j, 2 j + 1)$ in the series for $A f_k$ gives
$\|f_{k+1}\|_1 \le (1 - 2 T_k/5)\|f_k\|_1$, where
$T_k = \|f_k\|_1^{-1}\operatorname{av}[\min(4|f_k|, |f_k \circ U|)\,\mathbf{1}_{f_k(f_k \circ U) < 0}]$.

**Collective ballot-bridge lower bound.**
Tilt the gap distribution to mean $\sigma = \log_2 3$ via parameter
$\lambda = \ln(\sigma/(\sigma - 1)) > \ln 2$. Cyclic rotation after the
minimum of $L_i - i\lceil \sigma k \rceil / k$ produces $\gg k^{-3/2}$ ballot
bridges ($L_k = \lceil \sigma k \rceil$, $X_i \ge 0$ for $0 \le i \le k$).
Splitting paths into thirds with optional stopping on $[0, \sqrt{n}]$ yields
the killed-walk kernel $G_n(x, y) \le K(1 + x)(1 + y)(1 + n)^{-3/2}$ with
$K = 2^{17}$, whence $\mathbb{E}[Y_k \mathbf{1}_{\mathrm{ballot}}] \le 264 K^2 (1 + k)^{-3/2}$
and mass $\gg k^{-3/2}$ satisfies $Y_k \le 10^5 K^2$. Excluding parents hit
by any competing prefix that crosses $X_i < -d$ ($d = 512$) or visits
$d + X_i \in [0, m]$ at least $2^{24}(m + 1)^3$ times ($m \ge 1$) removes
$< k^{-3/2}/720$ of the tilted mass (via the explicit exclusion bound
$18 U_0 \cdot 8 K (d + 1)[(3/8)^d + 24/(2^{1024}(2^{1024} - 24))] < 1/720$,
where $B_0 = 10^5 K^2$ and $U_0 = 40 K (1 + B_0)$, verified exactly in
`evidence/main.py`). On every surviving parent, every compatible word has
$Y_k \le 34 \cdot 2^{536}$ and total $\ge \sigma k - 512$, bounding the parent
density by $M k$ with $M = 8(2^{512} + 34 \cdot 2^{536}) + 1$.

For the suffix, tilt instead by $Q(g) = 3 \cdot 4^{-g}$, whose likelihood
ratio is $Z_j = 3^j 2^{-L_j}$ with positive log-drift
$g_0 = \ln 3 - \frac{4}{3}\ln 2$. Stopping when $Z_j \ge 4 M k$ by time
$J = \lceil 2\ln(4 M k)/g_0 \rceil = O(\ln k)$ gives original success
probability $\ge 1/(12 M k)$ on maximal disjoint cylinders of density at least
twice the parent density, proving $\omega(k) \gg k^{-5/2} e^{-I(\sigma) k}$.
Since level increments are nonincreasing by first-gap contraction, telescoping
across at most $J = O(\ln k)$ levels yields
$\|f_k\|_1 \gg k^{-5/2} e^{-I(\sigma) k}/\ln k$. On $D_k$, $V_k = \rho_k/2$
under normalized counting measure, and the first-gap relation on
$x \equiv 1 \pmod 3$ gives $\|\Delta V_k\|_1 = \|f_k\|_1$ for all $k \ge 2$,
hence $\|\Delta V_k\|_1 \gg k^{-5/2} e^{-I(\sigma) k}/\ln k$.

**Doeblin finite-mixing comparison to $1 - \gamma_k$.**
On $D_k$, write the averaged Krasikov–Lagarias operator at $\theta = 1$ as
$\mathcal{A} = \frac{1}{4} P + B E$, where $P$ is the mandatory permutation,
$E$ averages each three-lift sibling fiber, and $B$ inserts the divided-row
weights at $\theta = 1$, so $\mathcal{A} V_k = V_k$. Let $S$ select a smallest
$V_k$-value in each three-lift fiber and set $L = 1 - \operatorname{av}(S V_k)$.
For any three nonnegative numbers, the difference between mean and minimum is
at least $\frac{3}{4}$ of the mean absolute deviation from the mean, so
$L \ge \frac{3}{4}\|\Delta V_k\|_1$.

Both $P$ and $\frac{4}{3} B E$ preserve mean, and $\mathcal{A}$ is their
$(1/4, 3/4)$ convex combination. In any product of these operators, sibling
averaging commutes past $P$ and passes across each divided step to the next
lower precision (the three lifts of a divided row map bijectively to three
siblings), so every word containing at least $k - 1$ divided steps acts on its
input solely through its mean. At step $j$, the omitted product weight is at
most $\Pr(\operatorname{Bin}(j, 3/4) < k - 1) \le 2^k (5/8)^j$. Taking an
immediate divided branch (or one mandatory step before it on $5 \bmod 9$)
gives $\min V_k \ge (3/16)^{k - 1}$, while any nonnegative density of mean $p$
on $D_k$ has maximum at most $3^{k - 1} p$. Since
$2^k (5/8)^j \cdot 3^{k - 1} / (3/16)^{k - 1} \le 32 (5/8)^{16} < 1/2$ for
$j \ge n := 16 k$ (verified in `evidence/main.py`), we obtain the Doeblin
minorization

$$
\mathcal{A}^j w \ge \tfrac{1}{2} V_k \operatorname{av}(w)
\qquad\text{for all } j \ge n = 16 k,\ w \ge 0.
$$

Set $t = (2 n)^{-1}$ and $\mathcal{A}_t = \frac{1}{4} P + B[(1 - t) E + t S]$.
Writing $d = B(E - S) V_k \ge 0$, we have $\operatorname{av}(d) = 3 L / 4$,
$\mathcal{A}_t V_k = V_k - t d$, and $\mathcal{A}_t \ge (1 - t)\mathcal{A}$.
Telescoping $\mathcal{A}_t^{2 n} V_k$ and retaining the $n$ losses at
$j = n, \dots, 2 n - 1$ using $(1 - t)^{2 n} \ge 1/4$ gives

$$
\mathcal{A}_t^{2 n} V_k \le \left(1 - \frac{3 L}{64}\right) V_k.
$$

Put $r = (1 - 3 L / 64)^{1/(2 n)}$ and
$z = \sum_{j < 2 n} r^{-j} \mathcal{A}_t^j V_k > 0$. The deterministic policy
selecting the first minimizer of $z$ in each fiber satisfies
$M_\sigma(1) z = F_1 z \le \mathcal{A}_t z \le r z$, and scaling the weights
at $\theta \le 1$ multiplies every row by at most $4^{1 - \theta}$, giving
$M_\sigma(\theta) z \le 4^{1 - \theta} r z$. Solving $4^{1 - \theta} r \le 1$
yields

$$
1 - \gamma_k
\ge \frac{3}{2048 k \ln 4}\bigl(1 - \operatorname{av}(S V_k)\bigr)
\ge \frac{9}{8192 k \ln 4}\|\Delta V_k\|_1
\gg \frac{e^{-I(\sigma) k}}{k^{7/2} \ln k}.
$$

---

## Proof of (b): zero-float exact-integer KL ladder ($k = 19, 21, 22$)

Using directed lower/upper rational coefficients together with subhomogeneity
$F_{p\theta}(v^p) \le (F_\theta v)^p$ ($p \ge 1$) converts exact unrounded
integer inequalities on $W - D v$ into strict two-sided brackets on $\gamma_k$.
For level $19$ ($3^{18} = 387{,}420{,}489$ rows, scale $D = 2^{62}$), the six
directed integer coefficients for $(1/4)^\theta, (3/4)^\theta, (3/2)^\theta$
at $\theta = 0.909437631$ (lower) and $0.909437632$ (upper) are certified via
256-bit directed binary-root enclosures in `evidence/main.py`.

For levels $21$ and $22$, eliminating forced rows $i \equiv 1 \pmod 3$ via
$v_i = 4^{-\theta} v_{4 i + 2}$ leaves two retained types $3 j, 3 j + 2$ on
$2 \cdot 3^{k - 2}$ entries with an exact 6-case transition table (weights
$a, b, c, a^2, a b, a c$ at scale $D = 2^{30}$, certified by exact integer
power checks $C^q v^p \le D^q u^p$ for lower brackets and $\ge$ for upper
brackets in `evidence/main.py`). Strict inequalities on retained rows plus
equality on forced rows yield strict inequalities on all $3^{k - 1}$ rows
after two iterates. Physical-slot frame rotation in the archived zero-float C
kernel (`KL_C_SOURCE`, replayable via `evidence/main.py --replay-kl`)
certifies in unrounded `__int128` arithmetic:

- `KL19_LO` ($\gamma_{19} > 0.909437631$, `min_v = 2625202481215`, `min_d = +214`, all rows strictly positive),
- `KL19_HI` ($\gamma_{19} < 0.909437632$, `min_v = 2625202412949`, `max_d = -752`, all rows strictly negative),
- `KL21_LO` ($\gamma_{21} > 0.92032$ on $3{,}486{,}784{,}401$ full rows, `min_W_diff = +1122911974436`),
- `KL21_HI` ($\gamma_{21} < 0.92033$ on $3{,}486{,}784{,}401$ full rows, `max_W_diff = -210072343544`),
- `KL22_LO` ($\gamma_{22} > 0.92465$ on $10{,}460{,}353{,}203$ full rows, `min_W_diff = +53726558647`).

Moreover, $3^{12} > 2^{19}$ (so $\sigma > 19/12$) and the exact integer
inequality
$7535^{12} \cdot 2^{19} \cdot 12^{12} \cdot 7^7 < 7967^{12} \cdot 19^{19}$
certify $\delta_{22}/\delta_{21} < 7535/7967 < e^{-I(\sigma)}$.

---

## Proof of (c): uniform fast clocks, clock-2 `< 4/5`, and finite-level obstruction

### Parts (c1)–(c2): unbanded Gibbs clocks, band `71/26`, and fair central-window routing

**Low clocks ($2, 9/4, 5/2$) and clock-2 `< 4/5` impossibility.**
The archived zero-float C kernel `PRESSURE_C_SOURCE` (`evidence/main.py --replay-clocks`)
computes all $141$ exact unbanded pressure rows on units modulo $3^L$
($56$ common rows at $L \in \{14..18\}$, SHA-256
`7d98e18b659f7d19d493fb2ec95d426a5f3c0118f2883a7f6f0515fac25e9774`;
$L = 17, m = 82$ with $(E, q) = (15, 11472797)$; $18$ rows at $L = 19$,
SHA-256 `3efafb6c3c6fd159bb6e0a38f6d087fc3d810336bcd8883bef4e161097caaf33`;
$6$ fine-grid $L = 17$ rows at $j/1024$; and two $L = 17$ continuations on
$m \in [50, 78]$ and $m \in [83, 113]$, SHA-256
`d3f69a1772877195ad8f7808a421e654d963aa9a420ee78cdeb8cb41cb56119b` and
`3f1f232f2fb2f2ec3631f18734ef99947199b202b718325076d7e441d5eb4049`).
Exact rational convex-secant-ray coverage (`verify_pressure_gates` in
`evidence/main.py`) certifies $P_x(t) \ge h + c t$ on all of $\mathbb{R}$ for
$(h, c) = (79701/200000, 53/168)$, $(4/9 \cdot 84759/100000, 350518/10^6)$,
and $(4407/12500, 189279/500000)$, paired with the exact height inequalities
$3^{108542} > 2^{172032}$, $3^{9 \cdot 350517} > 2^{5000000}$, and
$3^{37855799} > 2^{60000000}$. The $O(1/n)$ stopped second-moment martingale
bound yields the uniform boxed exponents $\tau h$: $0.79701$ at clock $2$,
$0.84759$ at clock $9/4$, and $0.8814$ at clock $5/2$.

At clock $2$, the averaged entropy ceiling over fertile parity words of length
$\tau \log_2 R$ reaching $b$ within $[1, X]$ is
$\theta_{\max}(2) = 2 H_2(1/(2\sigma)) - 1 = 0.7987626528... < 4/5$, proving
that uniform exponent $4/5$ is impossible at clock $2$.

**Direct band $\tau = 71/26$ floor.**
The archived zero-float C kernel `BAND_C_SOURCE` (`evidence/main.py --replay-clocks`)
runs the direct band DP on $|j| \le 13$ ($27$ rows, $c = 2/5$, $w = 17/8$,
$L = 15$, $s_0 = 305$, $s_1 = 345$), producing
$(E_0, E_1, \text{pos}, m_c, M_g, q_b, \text{max\_pre}) = (224, 254, 247049178, 1609339, 588934153, 19532501, 2079402031)$,
with growth factor $G = 2^{E_1 - E_0 - 24} q_b (8/17)^{16}$ and exact rational
gates $3^{142} > 2^{225}$, $G^{71} > 2^{910}$, and
$(2^{63} m_c / (6 M_g (17/8)^{13}))^{568} > V^{497} 2^{7280}$
($V = 64 \cdot 3^{14}$), establishing the uniform floor $\ge 2^{-63} R^{7/8}$
at clock $\tau = 71/26$.

**High clocks ($3, 7/2, 4$): zero-import `(c1)` and Vandehey-free entropy-route `(c2)`.**
For $\tau \in \{3, 7/2, 4\}$, put $c_\tau = 4206201/10^7, 4506644/10^7, 4731976/10^7$
(each satisfying $c_\tau > (1 - 1/\tau)/\sigma$) and $158497/100000 > \sigma$.
For any $f$ whose pressure obeys
$P_x(t) \ge (f/\tau + 10^{-6}) + c_\tau t$ on $[0, 158497 f / 100000]$,
defining the two payoffs
$X_d = (N^{-1}\log_2 n_d - f/\tau,\ N^{-1}\log_2 n_d - f(1 - \sigma d/N))$
and updating a deterministic 2-coordinate payoff-tracking tree by maximizing
$D \cdot X_d$ and setting $D' = (D - X_d)_+$ satisfies
$\|D'\|^2 \le \|D\|^2 - 2\eta_0 \|D\|_1 + 8$ ($\eta_0 = 9 \cdot 10^{-7}$),
keeping $\|D\| < 5 \cdot 10^6$ throughout. Routing initially to a nonperiodic
fertile odd parent of $b$ (among the two distinct fertile odd inverse parents
with $2^e b \equiv 1 \pmod 3$, $e \le 6$, at most one lies on a cycle) yields
uniform floor $\ge c_\tau R^f$. The 141 zero-import rows certify $f = 0.89468$
at all three clocks `(c1)`.

For `(c2)`, we add the fair central-window line
$20751/100000 + t/2$ on $[0, 158497 f / 100000]$ along large multiples of $N$
without invoking `s14.4` or `L13549` (Vandehey):
1. First route any fertile target $b$ ($3 \nmid b$) to a nonperiodic fertile
   odd parent $p = (2^e b - 1)/3 < 22 b$ using the two exponents
   $1 \le e_1 < e_2 \le 6$ with $2^{e_i} b \equiv 4, 7 \pmod 9$ (as
   $\operatorname{ord}_9(2) = 6$, at least one of the two distinct parents
   does not lie on the same periodic orbit as $b$ and cannot be periodic).
2. Next apply
   [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]
   (Eq. 41) and subsections `s14.1`–`s14.3` (Eqs. 72–83, strictly before
   Vandehey enters in `s14.4`) of
   [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]],
   which provide a fixed depth $q$ and favorable residue class
   $y \bmod 3^q$ enjoying the uniform fixed-length lower bound
   $\mathcal{R}_n^{(n, s)}(r) \ge \kappa' \pi_n(s)$ on every integer in
   $y \bmod 3^q$. Since $2$ is a primitive root modulo $3^{q+1}$, one
   exponent $e' \in [1, 2 \cdot 3^q]$ satisfies
   $t_0 = (2^{e'} p - 1)/3 \equiv y \pmod{3^q}$ with $t_0 = O(b)$ (as $q$ is
   fixed).
3. Summing over the central total window at length $m$ on $t_0$ produces
   $2^{(2 - \sigma) m - O(\log m)}$ words of duration $2 m + O(1)$ and degree
   $m + O(1)$ with bounded routing overhead. Dividing by duration gives
   pressure intercept tending to $1 - \sigma/2 = 0.2075187496... > 20751/100000$
   and slope tending to $1/2$, uniformly on $[0, 158497 f / 100000]$.
4. Finite pressure certificates persist on multiples of $N$ by concatenation;
   re-running the exact rational convex-secant-ray gate (`verify_pressure_gates`)
   with the fair line added certifies $f = 0.90851$ ($\tau = 3$),
   $f = 0.93365$ ($\tau = 7/2$), and $f = 0.95878$ ($\tau = 4$).

### Part (c3): finite-level obstruction, typical targets, and quinary separation

**Finite-level pressure obstruction.**
Evaluating any level-$L$ minimum-over-lifts pressure certificate at
$t = f\sigma$, normalizing by $2^{-f}$, and eliminating forced
$x \equiv 1 \pmod 3$ rows $v(x) = 2^{-f} v(2 x)$ recovers the
Krasikov–Lagarias operator $F_f$ on $D_L$ identically; summing $P$ normalized
iterates yields a one-step subsolution of $F_f$ and forces $f \le \gamma_L$
($< 0.92033$ for $L \le 21$ by Clause (b)).

**Typical-target high clocks.**
For every probability vector $q = (q_0, q_1, q_2)$ on $\mathbb{Z}/3\mathbb{Z}$
and uniform law $U = (1/3, 1/3, 1/3)$, the ternary simplex inequality

$$
D(q \| U)
\ge \frac{4\ln 2}{3}\cdot\frac{3\sum_{i=0}^2 q_i^2 - 1}{2}
\ge \frac{9}{10} |\hat{q}(1)|^2
$$

holds with equality at $q = U$ and strict inequality off uniformity (since
$\frac{4\ln 2}{3} = 0.924196... > \frac{9}{10}$ and
$3\sum q_i^2 - 1 = 2|\hat{q}(1)|^2$). Together with the two rational
threshold checks at $(\tau, x, p_0) = (3, 67/100, 21/50)$ and
$(7/2, 72/100, 9/20)$ (verified in `evidence/main.py`), this closes the
induction $J_h = O(h^{-3/2})$, whence Pinsker's inequality gives $L^1$ lifting
error $O((\ln\ln R)^{-1/4})$ for $R > e$ and biased-gap Chernoff yields the
boxed count $\ge R^f$ off a set of fertile targets of relative natural density
$O_f((\ln\ln R)^{-1/4})$.

**Quinary separation ($5x + 1$).**
For $5x + 1$, the one-step entropy increment satisfies
$H(Y_k^{(5)}) - H(Y_{k-1}^{(5)}) \le 2\ln 2$, giving mean conditional
Kullback–Leibler divergence $\mathbb{E}[D(q \| U_5)] \ge \ln 5 - 2\ln 2 = \ln(5/4)$
over lower quinary digits, where $q$ is the conditional distribution of the
$k$-th quinary digit given the lower $k - 1$ digits and $U_5$ is uniform on
$\mathbb{Z}/5\mathbb{Z}$. For each individual conditional distribution $q$,
convex secants of $t \mapsto t\ln(5 t)$ on $[0, 1/5]$ and $[1/5, 1]$ give
$D(q \| U_5) \le \frac{5\ln 5}{8}\|q - U_5\|_1$. Averaging over the lower
$k - 1$ digits yields
$\ln(5/4) \le \mathbb{E}[D(q \| U_5)] \le \frac{5\ln 5}{8}\|\Delta\rho_k^{(5)}\|_1$,
hence $\|\Delta\rho_k^{(5)}\|_1 \ge \frac{8\ln(5/4)}{5\ln 5}$ for every
$k \ge 1$. $\blacksquare$
