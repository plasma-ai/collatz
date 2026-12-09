---
name: theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof
desc: |
  Complete proof of L13734: Vandehey-free multi-stage fairness partition and
  dual-partition logarithmic defect sum, effective full-range shift-RMS
  word-state TV cancellation (zero Subspace Theorem), pointwise linear-lag
  cancellation via Evertse-Schlickewei (2002) Theorem 3.1, sharp postcritical
  high-component survival order k^(-1/2 - C^2/(2 C_*^2)), dyadic maximal-Azuma
  log-free gradient O((1 + ell)^(-1/4)) and TV = 1 local wall, and
  arbitrary-schedule fertile-head arrival kernel and moment criteria.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|..]]

***

## Proof of (a): Vandehey-free multi-stage fairness, logarithmic defect sum, and effective shift RMS

### Step 0: Self-contained conditional-on-early-prefix multi-stage fairness partition

We first establish the multi-stage fairness partition using only
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]] and
the Vandehey-free entropy-route sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]]
(Eq. 10), and subsection `s14.1` (Eqs. 72–73) of
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
(zero conditional `L1150`, zero `s14.4` / `L13549`, zero Subspace Theorem):

1. *Linear-excess joint digit information:* For integer excess $d \ge 0$, set
   $F_h^{(d)} := J_h^*(h - d)$ ($h \ge d$), where $J_h^*(n)$ is the exact-height
   conditional ternary digit information of `s14.1`. Because `s02` Lemma 2.1
   applies to arbitrary independent $\mathbb{Z}_3$-variables at every $h \ge 1$
   without requiring $h \le n$, both monotonicity (`s14.1` Eq. 72,
   $F_{h + 1}^{(d)} \le F_h^{(d)}$) and contraction (`s14.1` Eq. 73,
   $F_\ell^{(d)} \le \bar{k}_{r, \ell} F_{\ell - r}^{(d)}$ whenever
   $\ell - r \ge d$) hold with the same $d$-independent entropy budget
   `s04` Eq. (10) on $\bar{k}_{r, \ell}$. Taking $r = 10 v$ and averaging
   over $11 v < \ell \le 12 v$ (where $\ell - r > v \ge d$ whenever $d \le v$)
   gives $F_{12 v}^{(d)} \ll (\frac{\log(2 v)}{v} + e^{-5 v / 256}) F_v^{(d)}$.
   Iterating $M = \lceil B \rceil + 1$ times from
   $v_0 = \lfloor (a + i)/12^M \rfloor$ with $\eta_B < 12^{-M}$ (keeping
   $d = i \le v_0$) and $F_{v_0}^{(d)} \le 2$ yields
   $J_{a + i}^*(a) \ll_B a^{-B}$ uniformly for all $0 \le i \le \eta_B a$.
2. *Conditional-on-prefix single-stage fairness:* Fix $B \ge 10$ and
   $1 < K < K_*$. Freezing $s = \lfloor \delta k \rfloor$ early source bits
   places each single endpoint on an arithmetic progression $v + 3^u z$
   ($0 \le z < 2^b$, $b = k - s$, $u \le s \le \delta k$). For a $b$-bit
   parity word with $a$ odd steps, writing gaps from the right expresses
   $2^{-b} B_b(w) = c Y_a(h_1, \dots, h_a)$ with $L_a \le b$ and uniform
   weight $2^{-b} = 2^{-(b - L_a)} 2^{-L_a} \le 2^{-L_a}$. Choosing
   $\delta = \delta(B, K) > 0$ small enough that $u \le \eta_{2 B + 6}(b/3)$,
   Pinsker's inequality and Step 0.1 bound every top-digit $\ell^1$
   oscillation $h = a + i$ ($1 \le i \le u$) by
   $\sqrt{2 J_{a + i}^*(a)} \ll_B b^{-B - 3}$. Summing over $O(b^2)$ pairs
   $(a, h)$ and smoothing to ternary precision $q = \lfloor \sqrt{b} \rfloor$
   leaves progressions of length $3^{a + u - q}$ modulo $3^q$ whose reduction
   modulo $2^{m'}$ has total variation error $O_B(b^{-B})$. Iterating
   $R(K) = O_K(1)$ geometrically shrinking restarts (each subsequent stage
   has stride exponent $u' = \lfloor \sqrt{b_{\mathrm{prev}}} \rfloor \ll \eta_B b'$)
   covers strictly past $K k$ with TV error $O_{B, K}(k^{-B})$ per stage
   conditional on every frozen $s$-bit prefix.

### Part (a1): dual-partition margins and $\log(2 k)$ conditional state entropy

Run the Step 0 multi-stage fairness partition (at $B = 10$, stage ratio
$\rho < \alpha$) twice with the same early frozen prefix
$s = \lfloor \delta k \rfloor$: once at $b = k$ and once after subdividing
into $2^{k - b'}$ subintervals of length $2^{b'}$ with
$b' = \lfloor (1 - \eta) k \rfloor$ (small fixed $\eta > 0$). Each internal
stage boundary shifts by $\eta k(1 + \rho + \dots + \rho^{j - 1}) + O_K(1)$,
covering $[k, K k]$ by $O_K(1)$ blocks each having preceding and following
margins of length $\xi_K k$ inside a single stage of one partition.

At a block start $v$, choose driver $G = X$ if $d_v \ge 0$ and $G = Y$ if
$d_v < 0$, with preceding margin word $P^G$. Outside conditional probability
$O_K(k^{-5})$, $|d_v| \le k^{2/3}$ while $P^G$ has $\gg_K k$ odd bits, so
$2^{|P^G|} G_v \equiv c E(P^G) \pmod{3^{|d_v|}}$ recovers
$I_v \bmod 3^{|d_v|}$ from $(P^G, G, d_v)$ alone. Dividing the affine
expansion of $I_v$ by $3^{|d_v|}$ cancels the initial-value terms except
$-3^{\min(A_v, B_v)} 2^{-v}$, leaving quotient
$Q_v = \lfloor I_v / 3^{|d_v|} \rfloor$ bounded by $k^{O_K(1)}$ on the good
event (and $O_K(k)$ bits deterministically on the $O_K(k^{-5})$ exceptional
set). Thus $\mathrm{H}(s_v \mid P^G, G, E) \ll_K \log(2 k)$. Binary
conditioning on $G$ costs at most $\ln 2$, so
$|W|\ln 2 - \mathrm{H}(W^G \mid P^G, G, s_v, E) \ll_K \log(2 k)$. Since
$W^G_{h:h+p} \mapsto W^X_{h:h+p}$ is a triangular bijection given $s_h$,
conditional Pinsker, Jensen, and the chain rule charge each bit index at most
$p$ times, proving
$\sum_{h = k}^{\lfloor K k \rfloor} (D_{k, h, p}/a_k)^2 \ll_K p\log(2 k)$.

For sharpness $\mathrm{H}(s_h \mid E) \asymp_K \sqrt{k}$, Step 0 + `L1000`
give $\mathbb{E}|d_h| \ge 1 - o(1)$ and $\mathbb{E}[d_h^2] \ll_K \sqrt{k}$,
so Cauchy–Schwarz yields $\Pr(|d_h| \ge r \mid E) \ge c'_K > 0$ at
$r = \lfloor c_K \sqrt{k} \rfloor$. On a fair backward margin, the reverse
gaps $g_1, g_2, \dots \sim \operatorname{Geom}(1/2)$ determine
$G_h \equiv c\sum_{j=1}^r 3^{j-1} 2^{-S_j} \pmod{3^r}$; matching the $j$-th
ternary digit constrains $g_j \bmod 2$ with probability at most
$\frac{1/2}{1 - 1/4} = 2/3$, giving residue max-atom $\le (2/3)^r$
(checked for $r = 1..3$ in `evidence/main.py`) and hence
$\mathrm{H}(s_h \mid E) \gg_K r \gg_K \sqrt{k}$.

### Part (a2): common comparison process and shift-RMS cancellation

Set $t_0 := \lfloor \delta k \rfloor$,
$L := \lceil \sqrt{k p\log(2 k)} \rceil = o(k)$, and $R_0 := k - t_0 - 4 L$.
For each retained nonbalanced $t_0$-prefix with counts $(a_0, b_0)$, define
one common comparison process across all cuts $i \in [t_0, t_0 + L)$:
$X' = 3^{a_0 + L} W$, $Y' = 3^{b_0 + L} W$ ($d' = a_0 - b_0, I' = 0$) over
length-$2^{R_0}$ shifted blocks of $W$. Splitting $j \in [0, 2^{k - i})$
modulo $Q = 3^{L - A}$ into complete length-$2^{R_0}$ blocks and recentering
$W = Q^{-1}(V + 3^{-a} C_u + e) + m_0 + w_{\mathrm{loc}}$ yields
$X = X'$ identically and $Y = 3^{b_0 + L + B - A} W - 3^{-d_+} I$, where
the first $R_0$ comparison bits are deterministically exact Haar uniform for
every shift $v$ (recentering identity verified on `4,440` pairs in
`evidence/main.py`). Burning $b_* = \lceil C'_K \sqrt{k\log k} \rceil$ fair
steps contracts $\mathbb{E}[g]$ to $O(1)$ over $\mathbb{Z}[1/3]$ and clears
$3^{d_+}$ into $\mathbb{Z}$, giving per-block fusion failure
$O_K((1 + |\Delta| + \sqrt{b_*})/\sqrt{k})$. Applying Part (a1) to the common
process over the $L$ times $h - i \in [R_0, K' R_0]$ yields
$\|D_{k, h, p}/a_k\|_2 \ll_K (\log(2 k)/k)^{1/4} + \sqrt{L/k} + \sqrt{p\log(2 k)/L} \asymp (p\log(2 k)/k)^{1/4}$.
For $c = +5$, shifting $Y'$ by $\xi \in \{1, 2, 3, 4\}$ with
$\xi \equiv 3^{b_0 + A} 2^{-i} \pmod 5$ cancels $I_i \bmod 5$ identically
(verified in `evidence/main.py`).

---

## Proof of (b): pointwise linear-lag cancellation via Evertse–Schlickewei (2002) Theorem 3.1

Fix $c = \pm 1$ and $0 < \lambda < \frac{1}{2}\log_2 3$. Choose $\rho > 0$
small so that with $r = \lfloor \rho k \rfloor$, $t = k - r$, $m \le \lambda k$,
$L = r + m$, and $P = 2^{L + 1}$, we have $\log_2 P < \alpha(t - s) - \gamma k$
for a fixed $\gamma > 0$ (where $s = \lfloor \delta k \rfloor$ is the early
prefix from Step 0).

**Step 1: Fejér translation regularity.**
On a grid $b_i \in [\eta k, L - \eta k]$ of spacing $\lceil \theta k \rceil$
with $u_i := \lfloor b_i / 2 \rfloor$ and $P_i := 2^{L + 1 - b_i}$,
translating $x \mapsto x + 2^{b_i} 3^{-u_i} h$ ($|h| \le 2^{2\theta k}$)
preserves the first $b_i$ parities of both endpoints, leaving differences
$3^{A_{b_i} - u_i} h$ and $3^{B_{b_i} - u_i - e} h$ whose remaining
denominator exponents and log-gaps are $O(k^{2/3} + |e| + \theta k)$ outside
$e^{-\Omega(k^{1/3})}$ mass. Running $C(k^{2/3} + |e| + \theta k + \log k)$
fair steps fuses both comparisons with failure probability
$O_\eta(\sqrt{\theta}) + o(1)$, giving the normalized $L^2$ translation
bound $\|F(\cdot + 2^{b_i} 3^{-u_i} h) - F\|_2 \ll_\eta \theta^{1/4} + o(1)$
for each bin test $F$ on $\mathbb{Z}/P\mathbb{Z}$. Smoothing in $h \bmod P_i$
with the positive Fejér kernel of bandwidth $\lfloor P_i 2^{-\theta k} \rfloor$
gives a Fourier multiplier $p_i \in [0, 1]$ supported on frequencies with
centered representative $v_i = 3^{-u_i}\xi \bmod^* P_i$ satisfying
$|v_i| \le P_i 2^{-\theta k}$, with $\|(1 - p_i)\widehat{F}\|_2 \ll_\eta \theta^{1/4} + o(1)$.
Retaining frequencies satisfying this cutoff at at least a $1 - \zeta$
fraction of grid points makes the discarded Fourier part have $L^2$ norm
$O_{\eta, \zeta}(\theta^{1/4}) + o(1)$.

**Step 2: Simultaneous arithmetic exclusion via Evertse–Schlickewei (2002) Theorem 3.1.**
We show that at every retained nonzero frequency $\xi \bmod P$, uniformly
over central $a = t/2 + O(k^{2/3})$, the progression sum
$D_{2^r}(3^a \xi) := 2^{-r}\sum_{z < 2^r} e^{2\pi i 3^a \xi z / P}$ obeys
$|D_{2^r}(3^a \xi)| \ll k^{-10}$ for all sufficiently large $k$. Let
$v = v_2(\xi)$ (if $v \ge m + 1$, the geometric sum vanishes identically).
Otherwise, suppose the centered residue $w = 3^a \xi \bmod^* P$ satisfies
$0 < |w| \le 2^{m + 1} k^{10}$. Dividing by $2^v$ gives odd integers
$w' = w / 2^v$ and $v'_i = v_i / 2^v$ at every good grid point with
$b_i < L + 1 - v$, where

$$
X_i := 3^{a + u_i} v'_i \equiv w' \pmod{2^{L + 1 - b_i - v}},
\qquad
|v'_i| \le 2^{L + 1 - b_i - v - \theta k}.
$$

Writing $g$ for the number of these good grid points, choosing
$\eta, \zeta, \theta > 0$ small enough in terms of $(\rho, \lambda)$ gives
$g\theta k > m - v + \gamma' k$ for a fixed $\gamma' > 0$ (as the grid covers
length $L - 2\eta k - O(\theta k)$, the bad fraction costs $\le \zeta L$, the
top $v$ positions cost $\le v + O(\theta k)$, and $L - m = r$).

Suppose for contradiction that such integer vectors $(w', X_1, \dots, X_g)$
occur for unbounded $k$. Pass to an infinite subsequence with a fixed set of
good grid indices and select a rational subspace $W \subseteq \mathbb{Q}^{g + 1}$
of minimal dimension containing infinitely many of these vectors. Because
every $X_i$ is divisible by $3^a$ while $0 < |w'| \ll 2^m k^{10} = o(3^a)$
(as $\lambda < \frac{1}{2}\log_2 3$ and $a = t/2 + O(k^{2/3})$), no fixed
rational linear relation along this subsequence can involve $w'$ with a
nonzero coefficient; hence $W = \mathbb{Q} \times V$ for a rational subspace
$V \subseteq \mathbb{Q}^g$ of dimension $d = \dim V \ge 1$.

Greedily select earliest and latest coordinate bases $I, J \subseteq \{1, \dots, g\}$
for $V$ ($|I| = |J| = d$). Cutting immediately before any coordinate skipped
by the earliest basis gives combined rank $\ge d + 1$ across the cut (and
$\ge d$ at all other cuts), so summing across grid gaps yields

$$
\sum_{j \in J} b_j - \sum_{i \in I} b_i \ge (g - d)\lceil \theta k \rceil.
$$

Take integer coordinates $y = (w', (X_j)_{j \in J}) \in \mathbb{Z}^{d + 1}$ on
$W = \mathbb{Q} \times V$ (expressing each $X_i$ for $i \in I$ as a fixed
rational linear form in $y$, clearing a fixed denominator $D_V$ if needed)
and set $n = d + 1 \ge 2$, $S = \{\infty, 2, 3\}$. Consider the three
independent systems of $n$ rational linear forms on $W$:

- at $v = \infty$ and $v = 3$: the $n$ coordinate forms $L_0 = w'$ and
  $L_j = X_j$ ($j \in J$);
- at $v = 2$: the $n$ forms $L_0 = w'$ and $L_i = X_i - w'$ ($i \in I$).

Evaluating the local absolute values on $y$ cancels every factor
$3^{a + u_j}$ between $v = \infty$ and $v = 3$, while the congruences supply
the $2$-adic factors $|X_i - w'|_2 \le 2^{-(L + 1 - b_i - v)}$ and oddness
gives $|w'|_2 = 1$:

$$
\prod_{v \in S} \prod_{r = 0}^{d} |L_r^{(v)}(y)|_v
\le |w'|\, 2^{-d\theta k + \sum_{i \in I} b_i - \sum_{j \in J} b_j}
\le 2^{m - v - g\theta k + O(\log k)}
\le 2^{-\gamma' k + O(\log k)}.
$$

Let $g_0 = \gcd(y) \in \mathbb{Z}_{\ge 1}$ and pass to the primitive integer
vector $x = y / g_0 \in \mathbb{Z}^n$. By primitivity, $\|x\|_2 = \|x\|_3 = 1$
and $\|x\|_\infty = H_2(x) \le H_2(y) \le 2^{C k}$, while the product formula
gives $\prod_{v \in S} |g_0|_v = \prod_{p \notin S} |g_0|_p^{-1} \ge 1$.
Hence for fixed $0 < \delta_0 < \min(1, \gamma' / (2 C))$ and all sufficiently
large $k$,

$$
\prod_{v \in S} \prod_{r = 0}^{d} \frac{|L_r^{(v)}(x)|_v}{\|x\|_v}
\le H_2(x)^{-n} \cdot 2^{-\gamma' k + O(\log k)}
\le \Delta\, H_2(x)^{-n - \delta_0}.
$$

Applying
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1|Evertse–Schlickewei (2002), Theorem 3.1]]
(which implies the qualitative $p$-adic Subspace Theorem over $\mathbb{Q}$,
i.e., Schlickewei 1977 / Evertse Lecture Notes Ch. 9, Theorem 9.2) confines
all sufficiently large vectors $x$ in the subsequence to finitely many proper
rational subspaces of $W = \mathbb{Q} \times V$, contradicting minimality of
$\dim W$. Thus $|w| > 2^{m + 1} k^{10}$, and the geometric-series bound gives
$|D_{2^r}(3^a \xi)| \ll k^{-10}$.

**Step 3: Unnormalized clipped measure and Parseval closure.**
For each selected bin $b$ inside the event $\{s_s \ne o\}$ (of original
unnormalized mass $p_b \le a_s \asymp_\delta k^{-1/2}$), define the
**unnormalized** measure on $(a, v) \in \{0, \dots, t\} \times \mathbb{Z}/P\mathbb{Z}$
by
$$\mu_a(v) := \Pr_{u \in \{0, 1\}^t}\!\bigl(s_s(u) \ne o,\; u \text{ in bin } b,\; A_t(u) = a,\; C_u \equiv v \pmod P\bigr),$$
so $\sum_{a, v} \mu_a(v) = p_b$, and dominate it pointwise by the pre-bin
unnormalized surviving measure
$\nu_a(v) := \Pr_{u \in \{0, 1\}^t}(s_s(u) \ne o,\; A_t(u) = a,\; C_u \equiv v \pmod P)$.
Decomposing $u = (u_0, u_1) \in \{0, 1\}^s \times \{0, 1\}^{t - s}$ with
$a_0 = A_s(u_0)$ and independent fair $a_1 = A_{t - s}(u_1) \sim \operatorname{Bin}(t - s, 1/2)$,
we have $\sum_{s_s(u_0) \ne o} 2^{-s} = a_s \asymp_\delta k^{-1/2}$ and
$\max_{a_1} \Pr(A_{t - s}(u_1) = a_1) \ll k^{-1/2}$. By Step 0.2 (taking
$B = 12$ and using $\log_2 P < \alpha(t - s) - \gamma k$), for every frozen
surviving $s$-bit prefix $u_0$, the conditional law $\nu_{u_0, a_1}$ of
$C_u \bmod P$ has total variation distance $\varepsilon_{u_0, a_1}$ from
$\mathrm{Unif}(\mathbb{Z}/P\mathbb{Z})$ with
$\mathbb{E}_{a_1}[\varepsilon_{u_0, a_1}] \ll k^{-12}$. Choosing
$M_0 := C_\delta / (k P)$ with $C_\delta$ exceeding the product of the
$a_s k^{1/2}$ and binomial maximum-atom constants, convexity of $x \mapsto (x)_+$
yields
$$\sum_{a, v} \bigl(\mu_a(v) - M_0\bigr)_+ \;\le\; \sum_{a, v} \bigl(\nu_a(v) - M_0\bigr)_+ \;\le\; \sum_{s_s(u_0) \ne o} 2^{-s} \sum_{a_1} \Pr(A_{t-s} = a_1)\,\varepsilon_{u_0, a_1} \;\ll\; k^{-12} a_s.$$
Define the clipped unnormalized measure $\tilde{\mu}_a(v) := \min(\mu_a(v), M_0)$
supported on central $a$ ($|a - t/2| \le k^{2/3}$). Dropping the excess above
$M_0$ and the non-central tail $|a - t/2| > k^{2/3}$ (which has surviving mass
$O(a_s e^{-c k^{1/3}})$) removes total $\ell^1$ mass $O(k^{-12} a_k)$, while
$0 \le \tilde{\mu}_a(v) \le M_0 = O_\delta(1/(k P))$ and
$\sum_{a, v} \tilde{\mu}_a(v) \le p_b$ yield the exact Parseval bound
$$P \sum_{a, v} \tilde{\mu}_a(v)^2 \;\le\; P M_0 \sum_{a, v} \tilde{\mu}_a(v) \;\ll_\delta\; \frac{p_b}{k}.$$
With $\widehat{\tilde{\mu}}_a(\xi) := \sum_{v \bmod P} \tilde{\mu}_a(v) e^{2\pi i \xi v / P}$
(so $\sum_{\xi} |\widehat{\tilde{\mu}}_a(\xi)|^2 = P \sum_v \tilde{\mu}_a(v)^2$)
and $\widehat{F}(\xi) := P^{-1} \sum_{x \bmod P} F(x) e^{-2\pi i \xi x / P}$
($\|\widehat{F}\|_2 \le 1$ for $|F| \le 1$), partition the central $a$-range
into $\sqrt{t}$-shells $S_j = \{a : j\sqrt{t} \le |a - t/2| < (j + 1)\sqrt{t}\}$
($|S_j| \le 2\sqrt{k}$, surviving shell mass $p_{b, j} := \sum_{a \in S_j, v} \tilde{\mu}_a(v) \ll a_s e^{-c j^2}$
by sub-Gaussianity of $A_s - s/2$ on $\{s_s \ne o\}$ and independent $A_{t-s}$).
Applying Cauchy–Schwarz over $a \in S_j$ and Parseval in $\xi$ gives
$$\sum_{a} \left(\sum_{\xi \bmod P} |\widehat{\tilde{\mu}}_a(\xi)|^2\right)^{1/2} \;\le\; \sum_{j \ge 0} \sqrt{|S_j|}\left(P \sum_{a \in S_j, v} \tilde{\mu}_a(v)^2\right)^{1/2} \;\ll_\delta\; \sum_{j \ge 0} \frac{\sqrt{p_{b, j}}}{k^{1/4}} \;\ll_\delta\; \frac{\sqrt{a_s}}{k^{1/4}} \;\asymp_\delta\; a_k$$
(and simultaneously $\sum_{a} \|\widehat{\tilde{\mu}}_a\|_2 \le \sqrt{t + 1}(P \sum_{a, v} \tilde{\mu}_a(v)^2)^{1/2} \ll_\delta \sqrt{p_b}$).
Consequently, the discarded frequencies from Step 1 contribute at most
$O_{\eta, \zeta, \delta}(\theta^{1/4} + o(1)) a_k$, while Step 2's bound
$|D_{2^r}(3^a \xi)| \ll k^{-10}$ bounds all retained nonzero frequencies $\xi$
by $O_\delta(k^{-10}\sqrt{p_b})$ (and $O_\delta(k^{-10} a_k)$).
Letting $k \to \infty$, then $\theta \downarrow 0$, then removing bin/tail
errors proves $\epsilon^{\ne o}_{k, k + m} / a_k \to 0$ and
$|\Gamma_{[M, M+2^k)}(k + m)|^2 \le 2 E_I(k + m)\epsilon^{\ne o}_{k, k + m} \to 0$
uniformly over $M \in \mathbb{Z}$ and $0 \le m \le \lambda k$, with unfiltered
nonbalanced state TV $= o(a_k)$ (and on $I_k$, extra kills up to
$(1 + \lambda) k$ have mass $O_B(k^{-B})$, giving
$U_{k, k+m}/2^k = a_{k+m} + o(a_k)$ and $S_{k, k+m} = o(a_k)$).

---

## Proof of (c): sharp postcritical high-component survival, log-free gradient, and growing pools

### Part (c1): exact sharp high-component survival $k^{-1/2 - C^2/(2 C_*^2)}$

Fix $c = \pm 1$, $C \ge 0$, $\beta := C^2/(2 C_*^2)$, and large fixed
$D = D(C)$ on $I_k = [2^k, 2^{k+1})$.

1. *One-endpoint adaptive comparison:* Freeze $s \in \{\lfloor k/\ln k \rfloor, \lfloor k/\ln^2 k \rfloor\}$,
   put $w = k^{r_0}$ ($0 < r_0 < 1/2$), and set
   $W_j := k + \sigma(u + \operatorname{Bin}_{j - s}) - j$. Running Step 0's
   adaptive restarts while $b \ge w$ couples the actual endpoint and odd count
   at stage starts ($k + \sigma A_T - T = b + \sigma u' + O_A(\log^2 k)$) up
   to $O_A(k^{-A})$. Using the mean-one martingale $2^{W_j}$ (since
   $(1/2 + 3/2)/2 = 1$), the chance of dropping below $3 w$ and returning to
   $6 w$ by $H(C)$ is $\le H(C) 2^{-3 w}$, giving lower comparison
   $\Pr(W_{H(C)} \ge 6 w) - O_A(k^{-A})$. For the upper comparison, hitting
   $2^{3 w}$ by $H(C) - L_0$ ($L_0 = O_D(w)$) and descending to $P_0 = k^D$
   via $h$-step Terras blocks (charged once over $I_k$:
   $O(k^3 P_0^{-(1 - H_2(1/\sigma))} + k^2 2^{3 w}/2^k) = O_A(k^{-A})$ for
   large $D$) gives upper comparison $\Pr(W_{H(C)} \ge -C_D w)$ off an
   $O_A(k^{-A})$ set. Averaging over the prefix gives the one-endpoint tail
   $\Pr(\tau_{k^D} > H(C)) \sim \frac{C_*}{C\sqrt{2\pi\ln k}} k^{-\beta}$
   ($C > 0$, standardized $z = (C/C_*)\sqrt{\ln k} + o(1/\sqrt{\ln k})$).
2. *Upper bound on $U^{\mathrm{high}}_{k, H(C)}(k^D)$ (separating $C = 0$ and $C > 0$):*
   For $C = 0$ ($\beta = 0$), since $H(0) = \lfloor K_* k \rfloor \ge k$,
   survival through step $H(0)$ requires survival through the first $k$ exact
   fair bits, giving directly
   $2^{-k} U^{\mathrm{high}}_{k, H(0)}(k^D) \le 2^{-k} U_{k, k} = a_k = O(k^{-1/2})$.
   For $C > 0$, freeze $s = \lfloor k/\ln k \rfloor$, where fair survival obeys
   $a_s \asymp \sqrt{\ln k / k}$. Splitting the fair prefix into dyadic blocks
   gives $\Pr(s_s \ne o,\ |X| > J\sqrt{s}) \ll a_s e^{-c J^2}$
   ($X = A_s - s/2$). Tilting the remaining $H(C) - s$ fair bits (positive
   deviation $C > 0$) bounds the conditional upper probability by
   $O_C(k^{-\beta}/\sqrt{\ln k})\exp(O_C(|X|/\sqrt{s}))$; integrating against
   $a_s \asymp \sqrt{\ln k / k}$ cancels $\sqrt{\ln k}$ identically, proving
   $2^{-k} U^{\mathrm{high}}_{k, H(C)}(k^D) \ll_C k^{-1/2 - \beta}$.
3. *Lower bound on $U^{\mathrm{high}}_{k, H(C)}(k^D)$ (same-binomial cancellation):*
   Freeze $s = \lfloor k/\ln^2 k \rfloor$. Fair moments ($\mathbb{E}|d_s| \ge 1$,
   $\mathbb{E}[d_s^2] = O(\sqrt{s})$, $a_s = O(1/\sqrt{s})$) yield a prefix
   set of mass $\gg 1/\sqrt{s}$ with $|d_s| \ge c_0\sqrt{s}$ and
   $|A_s - s/2| \le J\sqrt{s}$ at both endpoints. Designating the endpoint
   with larger odd count as high and taking $P_0 = k^D$, $Q_0 = k^E$
   ($E > D + \beta + 7$), subtracting the upper comparison for the low
   endpoint from the lower comparison for the high endpoint on the **same**
   binomial law encloses $\ge |d_s| - O(w) - 2 \gg \sqrt{s}$ integer atoms,
   each of mass $\gg_C k^{-1/2 - \beta}$ by Stirling (since
   $O(\sqrt{s})\cdot\sqrt{\ln k / k} = o(1)$). Multiplying
   $(\gg 1/\sqrt{s})\times(\gg \sqrt{s})\times(\gg_C k^{-1/2 - \beta})$
   cancels $\sqrt{s}$ identically to $\gg_C k^{-1/2 - \beta}$. Any synchronous
   meeting forces the high terminal value into
   $\mathcal{V} = \{T_c^j(z) : z \le P_0,\ j \le H(C)\}$
   ($|\mathcal{V}| \le P_0(H(C) + 1)$), whose preimage contamination above
   $Q_0$ has mass $O(k^{D + 2}/2^k + k^{D + 3 - E}) = o(k^{-1/2 - \beta})$.
   Removing it proves $2^{-k} U^{\mathrm{high}}_{k, H(C)}(k^D) \asymp_C k^{-1/2 - \beta}$.
   Full survival $U_{k, H(C)} \ge U^{\mathrm{high}}_{k, H(C)}(k^D)$ is
   therefore nonsummable through $C = C_*$ (exponent $\ge -1$), whereas
   $U^{\mathrm{high}}$ is summable for every $C > C_*$. For $c = +5$,
   multiples of $5$ stay multiples of $5$ forever while non-multiples never
   become multiples of $5$, so pairs with $5 \mid n(n + 1)$ never fuse and
   never both reach $1$, forcing $2^{-k} U^{(+5)}_{k, H} \ge 2/5 - O(2^{-k})$.

### Parts (c2)–(c3): log-free gradient, TV $= 1$ local wall, and growing verified $+1$ pools

1. *Part (c2):* Under the primitive Haar coupling $(v, v + 1)$, failure $C_u$
   of both coordinate comparisons to balanced-fuse by time $u$ obeys
   $\Pr(C_u) \le \min(1, C\sqrt{(1 + |d|)/(1 + u)})$. For
   $D = |d| - 1 \ge \sqrt{\ell}$, partition $[0, \ell]$ dyadically at
   $u_j = \lfloor \ell 2^{-j} \rfloor$ ($u_J = 0$): some block
   $[u_{j + 1}, u_j]$ has $d$-displacement $\ge (1 - 2^{-1/4}) D 2^{-j/4}$,
   and conditional maximal Azuma sums to
   $\ll \sqrt{(1 + |d|)/\ell}\, e^{-c_1 D^2/\ell} \ll \ell^{-1/4}$ (while
   $D < \sqrt{\ell}$ is immediate from $\Pr(C_\ell) \ll \ell^{-1/4}$).
   Diffusive lower bound $\gg \ell^{-1/2}$ holds along $F_1^j(0, -1) = (j, -1)$
   at $|d| \asymp \sqrt{\ell}$ via maximal Azuma and `L1000` survival bounds.
   For the TV $= 1$ local wall from $(d, 0)$ with $j \ge 1$ and $d \ge 2 j$,
   after $j$ total bits (so $j - 1$ continuation steps from $F_0(d, 0)$ and
   $F_1(d, 0)$), $2^j I_j = c(E(q) - 3^{d_j} E(q^Y))$ with
   $0 \le E(q) \le 3^j - 2^j < 3^j$ and $E(q) \bmod 2 = q_0$, so
   $c^{-1} 2^j I_j \bmod 3^j$ recovers $q_0$ deterministically, making
   $P^{j - 1}(F_0(d, 0), \cdot)$ and $P^{j - 1}(F_1(d, 0), \cdot)$ mutually
   singular (TV $= 1$, all $c \in \{+1, -1, +5\}$; verified for $j = 1..5$ in
   `evidence/main.py`).
2. *Part (c3):* Coupling $v_1 = r_w + 2^j V$ and $v_2 = r_u + 2^j V$ (shared
   upper Haar $V$) burns $b = \lceil C'(1 + j + |d|) \rceil$ steps to yield
   $|h_L(F_w s) - h_{L + j}(s)| \ll j/\sqrt{1 + L} + (\ln(2 + L)/(1 + L))^{1/4}$.
   On a growing verified $+1$ pool $[1, B_k]$ with
   $T_k = \max_{x \le B_k} \tau_1(x)$, telescoping the post-entry signed sum
   from $J = \max(k, \tau_{B_k}(n), \tau_{B_k}(n + 1))$ to the actual
   certificate time $D \le J + T_k \le H - L_k$ gives
   $h_{H - D}(F_w s_J) - h_{H - J}(s_J)$ with $j = D - J \le T_k$ and
   $L = H - D \ge L_k$, yielding $o(a_k)$ whenever $T_k = o(\sqrt{L_k})$.

---

## Proof of (d): arbitrary-schedule kernel and fertile-head moment criteria

1. *Part (d1):* For every $c \in \{+1, -1, +5\}$ and $n = 2^g v \in I_k$
   ($v$ odd), $w$ is odd with $3 \nmid w$, every subsequent iterate remains a
   unit mod $3$, and taking the first minimizer $z = T_c^i w \in R$ of
   $2^{\theta j} T_c^j w$ forces $z$ odd and $T_c^j w > z \ge 1$ for
   $0 \le j < i$ (while the stripped prefix never visits $1$ before $w$), so
   $\tau_1(n) = r + \tau_1(z)$ identically (including $+\infty$) with
   $r < (1 + \theta^{-1})(k + 4)$ (since $2^{g + e} w = 3 n + c \cdot 2^g < 2^{k + 4}$
   when $3 \mid v$). Grouping nonnegative terms proves the exact marginal
   identity $\sum_{k \ge 2} k^{-1/2}\Pr_{I_k}(\tau_1(n) > H_k) = \sum_{z \in R} \Phi_H(z, \tau_1(z))/z$
   (live-checked for $c \in \{+1, -1, +5\}$ in `evidence/main.py`).

   For $c = +1$, fix $C' > C_*$, $D$ large for (c1), $B_k = \lfloor k^D \rfloor$,
   $b_k = H(C') + \lceil \theta^{-1}\log_2 B_k \rceil$, and any schedule
   $H_k \ge b_k$. Because $H(C') > k + 1$, every start in $I_k$ takes an odd
   step by $H(C')$ (hence $3 \nmid T^{H(C')}(n)$), and any low visit
   $x \le B_k$ reaches its head $z \in R$ by $b_k$, so missing $1$ at $H_k$
   forces $\tau_1(z) > t_k := H_k - b_k$. The marked prefix comparison at
   $H(C')$ is unaffected by $H_k \ge b_k$, giving
   $2^{-k} U_{k, H_k} \ll_A 2^{-k} U^{\mathrm{high}}_{k, H(C')}(B_k) + a_k \mu\{\tau_1 > t_k\} + k^{-A}$.
   The first term is summable by (c1) since $C' > C_*$; taking $A > 1$, using
   $a_k \asymp k^{-1/2}$, and applying Tonelli gives
   $\int W_H(\tau_1)\, d\mu < \infty \implies \sum_k 2^{-k} U_{k, H_k} < \infty$.
   Moreover, if any positive integer failed to reach $1$, its orbit would
   assign an infinite-$\tau_1$ head $z \in R$ (or equivalently, by the
   incoming predecessor families, force $\sum_k 2^{-k} U_{k, H_k} = \infty$),
   so finiteness implies universal reaching-one (the hypothesis of the
   equivalence
   [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).
   For polynomial $H_k = \lfloor k^\gamma \rfloor$, exponential
   $H_k = \lfloor 2^{c k} \rfloor$, and
   $H_k = b_k + \max(\{n \ge 1 : \psi(n) \le \sqrt{k}\} \cup \{0\})$,
   disjoint incoming families of mass $\ge c_\theta / z$ in shells
   $k \ge \log_2 z + C_\theta$ match the upper Tonelli weights up to an
   $O_\theta(\sqrt{1 + \log z})$ per-head loss, which is $\mu$-integrable by
   Part (d2).

2. *Part (d2):* For $z \in R \cap [2^h, 2^{h + 1})$, the tilted barrier gives
   $A_j - P_\theta j \ge -1$ for $0 \le j \le h$ ($P_\theta = (1 - \theta)/\sigma > 1/2$).
   Splitting length-$h$ words into thirds under $\mathrm{Bernoulli}(P_\theta)$
   gives protected-walk probability $\ll_\theta (s + 2) h^{-3/2}$ at
   $s = A_h - P_\theta h \ge -1$ (middle third maximal atom $O_\theta(h^{-1/2})$,
   outer thirds $O_\theta(h^{-1/2})$ and $O_\theta((s + 2) h^{-1/2})$ via
   optional stopping on $(-a, \sqrt{h})$). Converting to counts multiplies by
   $2^{h H_2(P_\theta)} ((1 - P_\theta)/P_\theta)^s$, whose geometric sum in
   $s$ yields $\#(R \cap [2^h, 2^{h + 1})) \ll_\theta h^{-3/2} 2^{h H_2(P_\theta)}$
   and $\int z^{\delta_\theta}\, d\mu < \infty$ (with equality in the exponent,
   giving $\int \min(\tau_{b(z)}(z), z^q)^p\, d\mu \le \int z^{q p}\, d\mu < \infty$
   for $q p \le \delta_\theta$). Finally, the disjoint-chain integer map
   $z_n = 2^{2 n} + 1 \mapsto 2^{2^n \cdot 3} \mapsto \dots \mapsto 2^{2^n (2 L_n + 1)} \mapsto 1$
   ($L_n = 2^{n^2}$, all other vertices $\mapsto 1$) has $z_n \in R$, every
   floor equal to $1$, and $O(\log(2 V))$ visits $\le V$ per segment, yet
   $\sum_n (L_n + 1)^p / z_n = \infty$ for every $p > 0$. $\blacksquare$
