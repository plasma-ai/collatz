---
name: theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof
desc: |
  Proof of L13709: endpoint-uniform barrier descent at X = B + 1, single-barrier
  equivalence via L5432 and fertile sibling-parent selection, annular boxed floor
  and liminf B e_log(B) = 0 exclusion of divergence via author-recorded
  entropy_route sections, and multi-window critically-tilted dyadic-shell bounds.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T14:34:51Z
---

# theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|..]]

***

## Proof of Clause (a): Endpoint-uniform threshold $\gamma > 1$

Assume $E(X, B) \le K X B^{-\gamma}$ for all $X \ge 1$ and $B \ge 1$, with
$K > 0$ and $\gamma > 1$. Set
$B_0 := \max\!\bigl(2, \lceil (2 K)^{1/(\gamma - 1)} \rceil + 1\bigr)$.
For every integer $B \ge B_0$, we have $B + 1 \le 2 B$ and
$B^{\gamma - 1} > 2 K$, so evaluating at $X = B + 1$ gives

$$
E(B + 1, B) \le K (B + 1) B^{-\gamma} \le 2 K B^{-(\gamma - 1)} < 1.
$$

Because $E(B + 1, B)$ is a nonnegative integer, $E(B + 1, B) = 0$. Therefore
every integer $n = B + 1 > B_0$ satisfies $\min_{r \ge 0} C^r(n) \le B = n - 1$.
By strong induction on $n$, every positive integer orbit eventually enters
$[1, B_0]$. Consequently no positive orbit diverges, and every positive cycle
$Z$ has basin minimum $m_Z := \min(\mathrm{Basin}(Z)) \le B_0$.

For any integer $m > 1$:

- if $m$ is even, then $C(m) = m/2 < m$;
- if $m \equiv 1 \pmod 4$, then $3m + 1 \equiv 4 \pmod 8$, so
  $S(m) \le (3m + 1)/4 < m$.

Hence every basin minimum $m_Z > 1$ satisfies $m_Z \equiv 3 \pmod 4$. Since
distinct cycles have disjoint basins, their basin minima are pairwise distinct
elements of $\{1\} \cup \{m \in [2, B_0] : m \equiv 3 \pmod 4\}$, whose
cardinality is $1 + \lfloor (B_0 + 1)/4 \rfloor$.

For the dyadic-shell bound $E(2^{L+1} - 1, 2^L) \le C_1 2^L (L + 1)^2 e^{-c_B L}$
with $c_B > \ln 2$, the right-hand side tends to $0$ as $L \to \infty$ and is
strictly less than $1$ for all $L \ge L_0$. Thus $E(2^{L+1} - 1, 2^L) = 0$ for
all $L \ge L_0$, so every $n \in [2^L, 2^{L+1})$ drops to $[1, 2^L]$; by
induction on $L$, every positive orbit enters $[1, 2^{L_0}]$, giving the same
conclusions.

## Proof of Clause (b): Exact single-barrier equivalence via `L5432`

Fix an integer $B \ge 1$.

**($\Rightarrow$)** If every positive $C$-orbit visits $[1, B]$, then
$E(X, B) = 0$ for every $X \ge 1$, so $\liminf_{X \to \infty} E(X, B)/X^{21/32} = 0$.

**($\Leftarrow$)** Suppose toward a contradiction that some positive orbit
satisfies $\min_{r \ge 0} C^r(n_0) > B$. Passing to the first odd term after
an odd step along this orbit gives an odd integer $q > B$ with $3 \nmid q$
such that $\min_{r \ge 0} C^r(q) > B$.

Let $a_0 \in \{1, 2\}$ satisfy $2^{a_0} q \equiv 1 \pmod 3$, and for $m \ge 1$
define $v_m := (2^{a_0 + 2m} q - 1)/3$. Since $a_0 + 2m \ge 3$, every $v_m$ is
odd, $v_m > q > B$, and $S(v_m) = q$. Because $\operatorname{ord}_9(2) = 6$,
two of every three consecutive indices $m \ge 1$ satisfy $3 \nmid v_m$ (fertile
odd parents of $q$).

At most one $v_m$ can be periodic, because $q$ lies on at most one cycle and a
cycle contains at most one odd predecessor of $q$. Moreover, each low start
$u \in [1, B]$ can visit at most one non-periodic parent $v_m$: if
$C^{r_1}(u) = v_{m_1}$ and $C^{r_2}(u) = v_{m_2}$ with $r_1 < r_2$, then
$C^{r_1 + 1 + j}(u) = 2^{a_1 - j} q$ is even for $0 \le j < a_1$ and equals $q$
at $j = a_1$. Because $v_{m_2}$ is odd, $r_2 \ge r_1 + 1 + a_1$, which forces
$C^{r_2 + 1 + a_2}(u) = q = C^{r_1 + 1 + a_1}(u)$ and places $v_{m_2}$ on the
cycle of $q$, contradicting non-periodicity.

Since there are infinitely many fertile odd parents $v_m$ and only $B$ integers
in $[1, B]$, there exists a fertile odd parent $v > B$ ($3 \nmid v$) that is
not reached from any $u \in [1, B]$. Every predecessor $n$ of $v$ therefore
stays strictly above $B$ prior to hitting $v$, and stays strictly above $B$
thereafter because $S(v) = q$ and $\min_{r \ge 0} C^r(q) > B$. Applying
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
to fertile odd $v$ gives

$$
E(X, B) \ge \#\{1 \le n \le X : n \text{ reaches } v\} \ge 2^{-46} (X / v)^{21/32}
\qquad \text{for all } X \ge 64 v,
$$

contradicting $\liminf_{X \to \infty} E(X, B)/X^{21/32} = 0$. Hence every
positive orbit enters $[1, B]$, and the basin-minimum congruence from Clause
(a) bounds the number of positive cycles by $1 + \lfloor (B + 1)/4 \rfloor$.

## Proof of Clause (c): Annular boxed floor and $\liminf B e_{\log}(B) = 0$

### Part (c1): Annular floor $[a, X]$

Fix a fertile integer $a \ge 1$ ($3 \nmid a$) and $X \ge a$. The author-recorded
inverse-word transport and joint information density sections
([[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]])
produce a linear boxed predecessor floor $\gg X / t$ for fertile odd targets
$t$ using selected inverse Syracuse words whose fractional offsets satisfy
$Y_i < Y < 1$ and whose partial contraction factors satisfy
$3^{i - 1} 2^{-A_i} < 1$, hence $2^{A_i}/3^i > 1/3$. Consequently every odd
intermediate vertex along a selected inverse path obeys

$$
x_i = (t - Y_i) \frac{2^{A_i}}{3^i} > \frac{t - 1}{3}.
$$

Choosing a fertile odd parent of $a$ with halving exponent $e \in [2, 7]$ (at
least two fertile odd parents $\ge a$ exist since $\operatorname{ord}_9(2) = 6$,
and shifting the primitive-root lift by one period if needed) yields a fertile
odd target $t \asymp a$ with $t > 3 a + 1$ whose connecting step to $a$ stays
in $[a, X]$. Then $x_i > (t - 1)/3 > a$ at every intermediate odd vertex, and
all intermediate even vertices exceed their following odd vertices. Thus the
entire ordinary Collatz path from each counted start $n \le X$ to $a$ lies in
$[a, X]$, proving (c1) with an absolute constant $c_{\mathrm{ann}} > 0$.

### Part (c2): Additive unions

Let $A(a, X)$ denote the set of $n \le X$ reaching $a$ with entire ordinary
Collatz path in $[a, X]$.

- If $S$ consists of pairwise orbit-disjoint fertile targets, the sets
  $A(a, X)$ ($a \in S$) are pairwise disjoint, giving
  $\#\bigcup_{a \in S} A(a, X) \ge c_{\mathrm{ann}} X \sum_{a \in S} 1/a$.
- If $a_1 < a_2 < \dots < a_m$ appear in chronological order along a single
  nonrepeating orbit, then any $n \in A(a_i, X) \cap A(a_j, X)$ with $i < j$
  must reach $a_i$ before $a_j$ (since the orbit is nonrepeating), contradicting
  that the path to $a_j$ stays $\ge a_j > a_i$. Thus the sets $A(a_i, X)$ are
  pairwise disjoint.
- For arbitrary-order odd targets $a \in S$ along a single nonrepeating orbit,
  the exponents $1 \le e \le 6$ supply two fertile odd parents of $a$ (since
  $\operatorname{ord}_9(2) = 6$), at most one of which can lie on the
  nonrepeating orbit; choosing an off-orbit fertile parent $p_a \le 64 a$ makes
  the basins $A(p_a, X)$ pairwise disjoint and gives coefficient
  $c_{\mathrm{ann}}/64$. If the orbit may enter a cycle, widening to
  $1 \le e \le 12$ yields $4$ fertile odd parents of which at most $2$ can be
  orbit predecessors (one on the cycle and one off-cycle entry), so an
  off-orbit fertile parent $p_a \le 4096 a$ exists and gives coefficient
  $c_{\mathrm{ann}}/4096$.

### Part (c3): Weak permanent roots and $\liminf B e_{\log}(B) = 0$

A positive integer $a$ is a weak permanent root if $\min_{r \ge 0} C^r(a) = a$.
For any start $n \in A(a, X)$ of a fertile weak permanent root $a > B$, the
path stays $\ge a$ until hitting $a$ and stays $\ge a$ thereafter, so
$\min_{r \ge 0} C^r(n) = a$ exactly. Hence the sets $A(a, X)$ are pairwise
disjoint across all distinct fertile weak permanent roots $a > B$, even those
on the same orbit. Summing (c1) over any finite subset of such roots and using
Abel summation ($\underline{d}_{\log} \ge \underline{d}$) yields

$$
e_{\log}(B) \ge c_{\mathrm{ann}} \sum_{\substack{a > B \\ a\text{ fertile weak perm. root}}} \frac{1}{a}.
$$

Now suppose $x_0, x_1, \dots \to \infty$ is a divergent $C$-orbit. After the
first odd step, every odd term $(3x + 1)/2^g$ is coprime to $3$ (fertile).
Every strict tail minimum $r_j := \min\{x_t : t \ge t_j\}$ is odd (otherwise
$r_j/2$ would be a smaller tail term), so all sufficiently large tail minima
$r_1 < r_2 < \dots$ are fertile weak permanent roots. Moreover, if $r_j = x_t$
is a strict tail minimum, then $x_{t+1} = 3 r_j + 1$ and $x_{t+2} = (3 r_j + 1)/2$,
so the next strict tail minimum $r_{j+1}$ satisfies
$r_{j+1} \le (3 r_j + 1)/2$, i.e., $r_{j+1} + 1 \le \frac{3}{2}(r_j + 1)$.

For any $B$ larger than the first fertile tail minimum, let $r_m$ be the
smallest tail minimum $> B$. Then $r_{m-1} \le B$ gives
$r_m + 1 \le \frac{3}{2}(B + 1)$, and by induction
$r_{m+k} + 1 \le (\frac{3}{2})^{k+1}(B + 1)$ for all $k \ge 0$. Hence

$$
\sum_{r_j > B} \frac{1}{r_j}
> \sum_{k=0}^{\infty} \frac{1}{(3/2)^{k+1}(B + 1)}
= \frac{2}{B + 1},
$$

so $e_{\log}(B) \ge 2 c_{\mathrm{ann}} / (B + 1)$ for all sufficiently large
$B$, contradicting $\liminf_{B \to \infty} B e_{\log}(B) = 0$.

## Proof of Clause (d): Multi-window critically-tilted dyadic-shell inequalities

Set $B = 2^L$, $I = [B, 2B) \cap \mathbb{Z}$, $p = 1/\log_2 3$, and
$\eta = 1 - H_2(p) = 0.050044472811669...$. Note that $p/(1 - p) > 1$ and

$$
\log_2 F_t(n)
= s_t(n)\log_2(2p) + (t - s_t(n))\log_2(2(1 - p))
= \eta t + (s_t(n) - p t)\log_2\!\left(\frac{p}{1 - p}\right),
$$

because $p \log_2(2p) + (1 - p)\log_2(2(1 - p)) = 1 - H_2(p) = \eta$.

### Part (d1): Survivor bound and $k = 2, 20$ thresholds

Let $n \in I$ stay strictly above $B$ through step $k L$, with $k L \le B$. At
each odd step $x_t > B$ we have $T(x_t) = \frac{3}{2} x_t (1 + \frac{1}{3 x_t}) < \frac{3}{2} x_t \exp(\frac{1}{3 B})$,
while each even step multiplies by $1/2$. Multiplying over $0 \le t < k L$
gives

$$
B < x_{k L} < 2 B \cdot 3^{s_{k L}(n)} 2^{-k L} \exp\!\left(\frac{k L}{3 B}\right).
$$

Taking base-$2$ logarithms and dividing by $\log_2 3 = 1/p$ yields

$$
s_{k L}(n) > p k L - p - \frac{p k L}{3 B \ln 2} > p k L - 1 - \frac{k L}{3 B \ln 2}.
$$

Substituting into $\log_2 F_{k L}(n)$ (using $p/(1-p) > 1$) gives, for every
survivor $n$,

$$
F_{k L}(n) \ge \frac{1 - p}{p} \exp\!\left(-\frac{k L}{3 B}\log_2\frac{p}{1 - p}\right) 2^{k \eta L}.
$$

Applying Markov's inequality over $n \in I$ (where
$B^{-1}\sum_{n \in I} F_{k L}(n) = 2^{L \Delta_{k, L}}$) gives the stated
bound on $N_{k, L}$.

For $k = 2$, `L13632` yields global shell saving
$1 - \nu = 1 - 5761472256199/6250000000000 = 0.07816443900816$, so
$2\eta - \Delta_{2, L} > 1 - \nu$ holds whenever
$\limsup_L \Delta_{2, L} < 2\eta - (1 - \nu) = 0.0219245066151...$.
For $k = 20$, $20\eta = 1.0008894562333... > 1$, so
$\limsup_L \Delta_{20, L} < 20\eta - 1 = 0.0008894562333...$ makes
$1 - 20\eta + \Delta_{20, L} < -\delta < 0$ for all large $L$, forcing
$N_{20, L} < 1$, hence $N_{20, L} = 0$, for all sufficiently large $L$. Every
start in $[2^L, 2^{L+1})$ then drops to $[1, 2^L]$ within $20 L$ steps, which
by induction excludes divergent orbits and leaves finitely many cycles.

### Part (d2): Exact $j$-averaged lift identity

Write $n = j B + r$ with $0 \le r < B$. By the Terras parity bijection
([[theory/g0_cycles/L118_joint_local_blindness/_index|L118]],
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), the first $L$
shortcut parities depend only on $r = n \bmod 2^L$, and
$T^L(j B + r) = T^L(r) + j \cdot 3^{s_L(r)}$. Hence
$F_{2 L}(j B + r) = F_L(r) F_L(T^L(r) + j \cdot 3^{s_L(r)})$. For each fixed
$r$, $3^{s_L(r)}$ is odd and thus invertible modulo $B = 2^L$, so as $j$ runs
over $\mathbb{Z}/B\mathbb{Z}$ the residue $(T^L(r) + j \cdot 3^{s_L(r)}) \bmod B$
runs uniformly over $\mathbb{Z}/B\mathbb{Z}$. Using the Terras bijection again,
$\frac{1}{B}\sum_{x \bmod B} F_L(x) = (p + (1 - p))^L = 1$, and therefore

$$
\frac{1}{B}\sum_{j \in \mathbb{Z}/B\mathbb{Z}} 2^{L \Delta_{2, L}^{(j)}}
= \frac{1}{B}\sum_{r = 0}^{B - 1} F_L(r) \cdot 1
= 1.
$$

### Part (d3): Weighted parity-bias criterion

For each $t \ge L$, splitting $F_{t+1}(n) = F_t(n) \cdot (2p)$ when $T^t(n)$ is
odd and $F_t(n) \cdot 2(1 - p)$ when $T^t(n)$ is even gives

$$
\frac{Z_{t+1}}{Z_t} = 2(1 - p) + (4p - 2)\pi_t.
$$

Because $Z_L = \frac{1}{B}\sum_{r=0}^{B-1} F_L(r) = 1$, telescoping from
$t = L$ to $2L - 1$ and applying Jensen's inequality to the concave function
$\log_2$ yields

$$
\Delta_{2, L}
= \frac{1}{L}\sum_{t = L}^{2 L - 1} \log_2\!\bigl(2(1 - p) + (4p - 2)\pi_t\bigr)
\le \log_2\!\bigl(2(1 - p) + (4p - 2)\bar\pi_L\bigr).
$$

Solving $2(1 - p) + (4p - 2)\bar\pi < 2^{2\eta - (1 - \nu)}$ gives
$\bar\pi < 0.5292389043...$.

### Part (d4): Cycle-density separation at $p_c$

Solving $(2p)^{p_c} (2(1 - p))^{1 - p_c} = 1$ gives
$p_c = -\log_2(2(1 - p)) / \log_2(p/(1 - p)) = 0.5662380382...$. Along any
cycle of period $N$ with $K$ odd steps, $F_{kL}(n)$ scales as
$((2p)^{K/N}(2(1 - p))^{1 - K/N})^{kL}$, which decays exponentially when
$K/N < p_c$ (e.g. $1 \leftrightarrow 2$ has $K/N = 1/2 < p_c$) and grows
exponentially when $K/N > p_c$ (e.g. $3x + 5$ cycle $K/N = 3/5 = 0.6 > p_c$,
or any nontrivial $3x + 1$ cycle where $K/N > 1/\log_2 3 = 0.6309... > p_c$).
On $3x - 1$, the single start $n = 2^L \in I$ takes $L$ even steps to $1$ and
then stays at the fixed point $1 \mapsto 1$ for the remaining $19 L$ steps,
contributing

$$
\Delta_{20, L}
\ge \frac{1}{L}\log_2\!\left(\frac{1}{2^L} (2(1 - p))^L (2p)^{19 L}\right)
= \log_2(1 - p) + 19\log_2(2p)
= 4.93744189...
$$

for every $L \ge 1$.
