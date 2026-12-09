---
name: theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_proof
desc: |
  Complete proof of L13731: diagonalization of L13588(b) to sublinear
  K(B) -> infinity, exact-integer fixed-pattern Hoeffding/Holder floor,
  Raney cyclic-rotation sharpening for unconditioned hard slices, Minkowski
  Q_k inequality for aligned-cell tilted operators, Base-3 drop-out, and
  1D+ell minimax collapse tightening the Base-2 spectral bracket.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_proof

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|..]]

***

## Setup

Let $T(x) = x/2$ for even $x$ and $T(x) = (3x + 1)/2$ for odd $x$ on
$\mathbb{Z}_{\ge 1}$. Put $\alpha := \log_2 3$, $p_0 := 1/\alpha$,
$H_2(x) := -x\log_2 x - (1 - x)\log_2(1 - x)$,
$q_0(a_0) := (p_0 - a_0)/(1 - a_0)$ for $a_0 \in (0, p_0)$,
$H(a_0) := (1 - a_0) H_2(q_0(a_0))$, and
$s^* := H(2/5) = \frac{3}{5} H_2(q_0(2/5)) = 0.5768506779...$.
For a parity word $w \in \{0, 1\}^u$ with $A$ ones at positions
$0 \le i_1 < \dots < i_A < u$, its integer Collatz offset is
$C(w) = \sum_{j=1}^A 3^{A - j} 2^{i_j}$.

---

## Proof of (a): sublinear growing-$K(B)$ sawtooth Fejér–Parseval bound

Fix $L = \lfloor 10 B / 7 \rfloor$ and $r_B = \lfloor \sqrt{B} \rfloor = o(B)$.
For each fixed integer $M \ge 2$,
[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (b)]]
applied with cell count $M$ and tolerance $\delta = 1/M$ supplies a finite
threshold $B_M$ such that for all $B \ge B_M$, the number of positive starts
$x \in [1, 2^B)$ whose length-$L$ parity word lies in $\mathcal{S}_{B, M}$ is
at most $2^{(\frac{5}{7} s^* + 1/M) B}$. Replacing each $B_M$ recursively by
$\max(B_M, M^4, B_{M-1} + 1)$ (with $B_1 := 1$) yields a strictly increasing
sequence $B_2 < B_3 < \dots$ with $B_M \to \infty$.

Define $K(B) := M$ for $B \in [B_M, B_{M+1})$ (and $K(B) := 2$ for
$B < B_2$). Then $K(B) \to \infty$ as $B \to \infty$, every cell has length
$\ell = \lfloor L / K(B) \rfloor = o(B)$ and initial all-one run length
$\lfloor 2\ell/5 \rfloor = o(B)$, and for all $B \ge B_2$ the start count in
$\mathcal{S}_{B, K(B)}$ is at most
$2^{(\frac{5}{7} s^* + 1/K(B)) B} = 2^{(\frac{5}{7} s^* + o(1)) B}$.
Numerical evaluation gives
$\frac{5}{7} s^* \in (0.4120361985, 0.4120361986) < 1/2$.
Because $\ell = o(B)$, any sawtooth height excursion is $O(\ell) = o(B)$,
removing the fixed-$K$ height obstruction of
[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]]
for this structured start count (an orbit-residence conclusion requires a
separate positive-share hypothesis or theorem).

---

## Proof of (b): exact-integer fixed-pattern and unconditioned hard-slice floors

### Part (b1): fixed-$1^{r_0}$ macro-cell pattern

Fix $a_0 \in (0, p_0)$ and abbreviate $q_0 := q_0(a_0) \in (0, p_0)$ and
$H := H(a_0)$. Partition the free positions $[0, u) \setminus J$ into maximal
contiguous free intervals $I_1, \dots, I_{R'}$ of lengths $L_1, \dots, L_{R'}$
with $\sum_{t=1}^{R'} L_t = (1 - a_0) u$. Because every maximal fixed-$1$ run
in $J$ has length at least $r_0$, we have $R' \le a_0 u / r_0 + 1$.

Set $L_{\min} := \lceil \sqrt{r_0} \rceil$ and $\varepsilon := r_0^{-1/5}$,
calling $I_t$ **long** if $L_t \ge L_{\min}$ and **short** otherwise. Choose
integer one-count targets $k_t \in \{0, \dots, L_t\}$ satisfying
$|k_t - q_0 L_t| \le 1$ and $\sum_{t=1}^{R'} k_t = A - |J|$ (possible since
$A = \lfloor p_0 u \rfloor$ and $\sum q_0 L_t = (p_0 - a_0) u$). Define
$W_{\mathrm{typ}} \subset W_J(p_0)$ to be the set of words $w$ whose
restriction $u_t = w|_{I_t}$ has exact one-count $k_t$ on every $I_t$ and, on
every long $I_t$, obeys the prefix condition
$a_s(u_t) \ge q_0 s - \varepsilon L_t$ for all $1 \le s \le L_t$.

1. *Offset-size bound on $W_{\mathrm{typ}}$.* Write
   $C(u_t) = \sum_{j=1}^{k_t} 3^{k_t - j} 2^{i_j}$ with
   $0 \le i_1 < \dots < i_{k_t} < L_t$. On a long $I_t$,
   $j = a_{i_j + 1}(u_t) \ge q_0 i_j - \varepsilon L_t$. Since
   $1 - \alpha q_0 > 0$ (as $q_0 < p_0 = 1/\alpha$), every summand obeys

   $$
   \alpha(k_t - j) + i_j
   \le \alpha(q_0 L_t + 1 - q_0 i_j + \varepsilon L_t) + i_j
   = \alpha q_0 L_t + (1 - \alpha q_0) i_j + \alpha + \alpha\varepsilon L_t
   \le (1 + \alpha\varepsilon) L_t + \alpha,
   $$

   giving $0 \le C(u_t) \le M_t := 3 L_t 2^{(1 + \alpha\varepsilon) L_t}$. On
   short $I_t$, the trivial bound gives $0 \le C(u_t) \le M_t := 2^{\alpha L_t}$.

2. *Cardinality of $W_{\mathrm{typ}}$.* For a uniformly random word $u_t$ of
   length $L_t$ and weight $k_t$, each prefix sum $a_s(u_t)$ is
   hypergeometric with mean $\mu_s = s k_t / L_t \ge q_0 s - 1$. For
   $L_t \ge 2/\varepsilon$, the deviation is
   $\varepsilon L_t - 1 \ge \frac{1}{2}\varepsilon L_t$. By Hoeffding's
   inequality for sampling without replacement and monotonicity of
   $x \mapsto x\exp(-\frac{1}{2}\varepsilon^2 x)$ for
   $x \ge 2/\varepsilon^2 = 2 r_0^{2/5} \le L_{\min}$ (for all large $r_0$),
   a union bound over $1 \le s \le L_t$ yields

   $$
   \mathbb{P}\bigl(\exists s : a_s(u_t) < q_0 s - \varepsilon L_t\bigr)
   \le L_t \exp\!\left(-\frac{1}{2}\varepsilon^2 L_t\right)
   \le L_{\min} \exp\!\left(-\frac{1}{2} r_0^{1/10}\right)
   \le \frac{1}{2}
   $$

   uniformly over all long $I_t$. Hence
   $|W_{\mathrm{typ}, t}| \ge \frac{1}{2}\binom{L_t}{k_t} \ge \frac{1}{2(L_t+1)} 2^{L_t H_2(k_t/L_t)}$
   on long $I_t$. Multiplying across $t = 1, \dots, R'$, using boundedness of
   $H_2'$ near $q_0 \in (0, p_0)$, Jensen's inequality on
   $\sum \log_2(2(L_t + 1))$, and
   $\sum_{\mathrm{short}} L_t \le L_{\min} R' = O(u / \sqrt{r_0})$, we obtain

   $$
   \frac{\log_2 |W_{\mathrm{typ}}|}{u} \ge H - O_{a_0}\!\left(r_0^{-1/2}\right).
   $$

3. *Difference support and Hölder lower bound.* Because every
   $w \in W_{\mathrm{typ}}$ shares the exact same block one-counts
   $(k_1, \dots, k_{R'})$, the power of $3$ multiplying $C(u_t)$ inside $C(w)$
   is identical across $W_{\mathrm{typ}}$:

   $$
   C(w) - C(w') = \sum_{t=1}^{R'} 3^{K_{> t}} 2^{s_t}\bigl(C(u_t) - C(u_t')\bigr).
   $$

   Each $C(u_t) - C(u_t')$ lies in $[-M_t, M_t]$, so the number of distinct
   integer differences over $W_{\mathrm{typ}}^2$ is at most
   $D_{\mathrm{typ}} = \prod_{t=1}^{R'} (2 M_t + 1)$, which obeys
   $u^{-1}\log_2 D_{\mathrm{typ}} \le (1 - a_0)(1 + \alpha r_0^{-1/5}) + O_{a_0}(r_0^{-1/2})$.
   Since $c_J(d) \ge c_{\mathrm{typ}}(d)$ pointwise, Hölder's inequality and
   the diagonal term $d = 0$ give
   $\|c_J\|_k^k \ge |W_{\mathrm{typ}}|^{2k} / D_{\mathrm{typ}}^{k-1}$ and
   $\|c_J\|_k^k \ge |W_{\mathrm{typ}}|^k$. Taking $\frac{\log_2(\cdot)}{2 k u}$
   yields the stated lower bound. Minimizing
   $\frac{2\max(H - \frac{1-a_0}{2}\omega, H/2)}{2 - \omega}$ over
   $\omega \in [0, 1]$ attains the minimum
   $\mathrm{Floor}_{\mathbb{Z}}(a_0) = \frac{(1 - a_0) H_2(q_0)}{2 - H_2(q_0)}$
   at $\omega^* = H_2(q_0)$, which is the unique minimizer whenever
   $q_0 \ne 1/2$ (at $a_0 = 2 p_0 - 1$, $q_0 = 1/2$, $H_2(1/2) = 1$, and
   every $\omega \in [0, 1]$ gives the constant value $1 - a_0$).

### Part (b2): unconditioned hard-slice floor at $a_0 = 2/5$

For arbitrary large $r \ge 7$ and $u$ with $u/r \to \infty$, set $t := r$
and decompose $u = 5 r n + b$ with $n := \lfloor u / (5 r) \rfloor - 1 \to \infty$
and tail length $b := u - 5 r n \in [5 r, 10 r)$ (so $b = O(r) = o(u)$).
On the first $5 r n$ coordinates, plant the periodic tile pattern $J_0$
consisting of $n$ tiles $1^{2 r} v_j 0$ ($|v_j| = 3 r - 1$), assigning
free-block one-counts by successive floor differences
$k_j := \lfloor 5 p_0 r j \rfloor - \lfloor 5 p_0 r (j - 1) \rfloor - 2 r \in \{\lfloor 3 q_0 r \rfloor, \lceil 3 q_0 r \rceil\}$.
For every $r \ge 2$, $3 q_0 r < 1.155 r \le 3 r - 1$, so
$0 \le k_j \le 3 r - 1$, $\sum_{j=1}^n (2 r + k_j) = \lfloor 5 p_0 r n \rfloor$,
and prefix discrepancy is at most $1$ at every tile boundary. On the
length-$b$ tail $[5 r n, u)$, plant $m_{\mathrm{tail}} := \lceil 2 b / (5 r) \rceil$
aligned all-one $r$-cells $1^r$ at the start of the tail and fix the
remaining $b - m_{\mathrm{tail}} r$ tail coordinates to one deterministic
word with $A_{\mathrm{tail}} - m_{\mathrm{tail}} r$ ones, where
$A_{\mathrm{tail}} := \lfloor p_0 u \rfloor - \lfloor 5 p_0 r n \rfloor \in \{\lfloor p_0 b \rfloor, \lceil p_0 b \rceil\}$.
Since $b \in [5 r, 10 r)$ and $p_0 = 0.630929...$, every $r \ge 7$ satisfies
$m_{\mathrm{tail}} r \le \lfloor p_0 b \rfloor \le A_{\mathrm{tail}} < b$
(worst case $b = 5 r + 1$ gives $3 r < 3.1546 r$, and $b = 10 r - 1$ gives
$m_{\mathrm{tail}} = 4$, $4 r < 5 r \le b$), so the tail word is valid,
the total one-count is exact ($\lfloor p_0 u \rfloor$), and total aligned
$1^r$-cell coverage is $2 r n + m_{\mathrm{tail}} r \ge 2 r n + \frac{2}{5} b = \frac{2}{5} u$.
Every resulting word has longest run $\le 10 r = o(u)$ and
$\max_{s \le u} |a_s - p_0 s| = O(r) = o(u)$, so
$W_{J_0} \subset W_{\mathrm{union}}(u; r)$.

Since $c_{\mathrm{union}}(d) \ge c_{J_0}(d)$ pointwise (and reducing from
$\mathbb{Z}$ to $\mathbb{Z}/2^u\mathbb{Z}$ only merges bins and permutes by
the odd unit $-3^{\lfloor p_0 u \rfloor}$), it suffices to bound
$\|c_{J_0}\|_k$. Fixing the tail word leaves its offset contribution
identical across $W_{J_0}$, so it cancels completely in $C(w) - C(w')$,
while costing only $O(r) = o(u)$ in total length. On each free block of
length $\ell = 3 r - 1$ and weight $k_j$, rotating any word to a minimum
of its centered prefix sum $a_s - (k_j/\ell) s$ produces a word satisfying
$a_s \ge (k_j/\ell) s$ for all $1 \le s \le \ell$ (Raney's lemma),
retaining at least $\binom{\ell}{k_j}/\ell$ words per block. Because
$\alpha k_j / \ell = \alpha q_0 + O(1/r) < 1$ for large $r$, every summand
$3^{k_j - m} 2^{i_m}$ of $C(v_j)$ is at most $2^\ell$, giving
$0 \le C(v_j) \le \ell 2^\ell$ and at most $2\ell 2^\ell + 1$ integer
differences per block. Across all $n$ tiles with common counts
$(k_1, \dots, k_n)$, this produces $2^{(s^* - o(1)) u}$ words and at most
$2^{(3/5 + o(1)) u}$ integer differences; Hölder's inequality and $d = 0$
complete the proof.

---

## Proof of (c): aligned-cell tilted transfer operator limit

Fix $r \ge 1$, $z > 0$, $\lambda \ge 1$, and $k \ge 1$. On one $r$-cell
$\mathbb{Z}/2^r\mathbb{Z}$, the bit-normalized aligned-cell weight
$g = z^{a_r} \lambda^{r\mathbf{1}_{\{1^r\}}}$ equals $f + t\delta_{-1}$
with $f = z^{a_r}$ and $t = z^r(\lambda^r - 1) \ge 0$ (so the $M$-cell
product weight is $z^{a_{M r}} \lambda^{r R_r}$). Expanding the
autocorrelation gives

$$
c_g(d) = c_f(d) + t\bigl(f(-1 + d) + f(-1 - d)\bigr) + t^2\delta_0(d).
$$

For $k = 1$, $Q_1(g) = \sum g = Q_1(f) + t$ is exact. For $k \ge 2$,
Minkowski's inequality in $\ell^k(\mathbb{Z}/2^r\mathbb{Z})$ gives
$\|c_g\|_k \le \|c_f\|_k + 2 t \|f\|_k + t^2$. Because $f \ge 0$ and
$k \ge 2$, we have $\|f\|_k \le \|f\|_2 = c_f(0)^{1/2} \le \|c_f\|_k^{1/2} = Q_k(f)$,
whence $\|c_g\|_k \le (Q_k(f) + t)^2$, i.e. $Q_k(g) \le Q_k(f) + t$.

By [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611 (a)]]
generalized block lifting across $M$ aligned $r$-cells,
$Q_k(g^{\otimes M}) \le Q_k(g)^M \le (Q_k(f) + (z\lambda)^r)^M$. Taking
$(M r)^{-1}\log_2$ and letting $r \to \infty$ gives
$\limsup_{r \to \infty} P_{k, r}(z, \lambda) \le \max(P_k(z), \log_2(z\lambda))$.
Conversely, $g \ge f$ gives $P_{k, r}(z, \lambda) \ge P_k(z)$, and the single
all-one word $1^{M r}$ contributes $(z\lambda)^{2 M r}$ to $c(0)$, giving
$P_{k, r}(z, \lambda) \ge \log_2(z\lambda)$. Finally, since
$Q_k(z^{a_u}) \ge (1 + z^2)^{u/2}$ gives $P_k(z) \ge \frac{1}{2}\log_2(1 + z^2) > \log_2 z$,
minimizing $\max(P_k(z), \log_2(z\lambda)) - p_0\log_2 z - a_0\log_2\lambda$
over $\lambda \ge 1$ attains its minimum at $\log_2(z\lambda) = P_k(z)$,
yielding $(1 - a_0) P_k(z) - (p_0 - a_0)\log_2 z$, which is identically the
[[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]] Base-2
tilted objective.

---

## Proof of (d): Base-3 drop-out and tightened Base-2 spectral bracket

### Part (d1): algebraic Base-3 drop-out

In the separated Base-3 branch ($\omega = 1 - 1/k$), minimizing the Base-3
rate bound gives $\ge H_2(d) - \frac{1}{2}\alpha d\omega$. On the whole
piece ($d = p_0$),
$H_2(p_0) - \omega/2 = 0.94995552... - \omega/2 > (1 - \omega/2) H(a_0)$ for
all $a_0 \ge 2/5$ and all $k \ge 1$. On the free letters
($d = q_0 \le q_0(2/5) = 0.384883... < 1/2$), concavity of $H_2$ forces
$H_2(q_0) \ge 2 q_0 > \alpha q_0$, so
$H(a_0) - \frac{1}{2}(1 - a_0)\alpha q_0\omega > (1 - \omega/2) H(a_0)$ for
every $k > 1$ ($\omega > 0$, with equality at $k = 1$, $\omega = 0$). Both
branches are strictly dominated by `L13611`'s combinatorial bound (strictly
for all $k \ge 1$ on the whole piece and for all $k > 1$ on free letters).

### Part (d2): 1D+$\ell$ minimax collapse and uniform-in-$L$ primal lower bound

For any certified pair $(k, z)$ in `L13633`'s 420-pair Base-2 spectral menu,
define its affine upper-bound function
$A_{k, z}(a) := (1 - a)\overline{F}_k(z) - (p_0 - a)\log_2 z$ with slope
$-\gamma$, where $\gamma := \overline{F}_k(z) - \log_2 z$. Whenever
$\gamma \ge 0$ (verified $\gamma > 0$ across the winning pairs
$(10, 29/50)$ and $(14, 16/25)$), setting $L = 2k/(k + 1)$ gives
$g_L := 2(1 - 1/L) = 1 - 1/k$, so the $\ell$-multiplier in `L13633`
Clause (c)'s 1D dual minimax vanishes identically:

$$
V_{g_L}(a, p_0)
\le \sup_{\ell \ge 0}\bigl[S_k(a, p_0) + \ell(1 - 1/k - g_L)\bigr]
= S_k(a, p_0)
\le A_{k, z}(a)
= A_{k, z}(a_0) - \gamma(a - a_0)
\le A_{k, z}(a_0)
$$

for all $a \ge a_0$, yielding $L V_{g_L}(a, p_0) \le \frac{2 A_{k, z}(a_0)}{1 + 1/k}$.
Evaluating this bound across all 420 retained menu records (verified live
in `evidence/main.py`) achieves its exact minimum
$a_{\mathrm{menu}}^* \in (0.4327130022, 0.4327130023)$ at $(10, 29/50)$,
$L = 20/11$, and $0.55697115638...$ at $a_0 = 2/5$ via $(14, 16/25)$,
$L = 28/15$.

Conversely, for any $L > 1$, set
$t_0 := \inf_{k \in \mathbb{Z}_{\ge 1}} \frac{2(1 - a_0)\Phi(q_0; 1 - 1/k)}{1 + 1/k}$
(where $\Phi$ is the `L13634` infinite-$b$ Base-2 lower bound) and choose
$\ell := t_0 / 2$ in `L13634`'s dual: for every integer $k \ge 1$,

$$
S_k(a_0, p_0) + \ell(1 - 1/k) - \ell g_L
\ge (1 - a_0)\Phi(q_0; 1 - 1/k) + \frac{t_0}{2}(1 - 1/k) - t_0(1 - 1/L)
\ge \frac{t_0}{L},
$$

certifying $L V_{g_L}(a_0, p_0) \ge t_0$ uniformly in $L > 1$. Because
$\Phi(q; \omega) \ge H_2(q)/2$ for all $\omega \in [0, 1]$, every integer
order $k \ge 40$ satisfies the analytic tail lower bound

$$
\frac{2(1 - a_0)\Phi(q_0; 1 - 1/k)}{1 + 1/k}
\ge \frac{k}{k + 1} H(a_0)
\ge \frac{40}{41} H(a_0),
$$

which exceeds $0.5627 > 0.55673402785$ at $a_0 = 2/5$ and exceeds
$0.5169 > 0.5$ throughout the root bracket $[0.4325111055, 0.4325111056]$.
Consequently the infinite infimum over $k \in \mathbb{Z}_{\ge 1}$ is
attained on $1 \le k \le 39$ (checked explicitly through $k = 60$ plus the
analytic tail bound in `evidence/main.py`). Solving $t_0(a_0) = 1/2$ in
60-digit interval arithmetic yields
$a_{\mathrm{int}}^* \in (0.4325111055, 0.4325111056)$ (and
$0.55673402784...$ at $a_0 = 2/5$, attained at $k = 15$). $\blacksquare$
