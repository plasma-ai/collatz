---
name: theory/g2_divergence/L13617_parametric_fixed_lag_return/_proof
desc: |
  Proof of L13617: dyadic-shell drift tail bound from occupation exponent
  beta, Markov filtering of uniform drift up to Dirichlet lag D = q_1 J,
  color-and-residue pairing into N^(1 - o(1)) disjoint pairs at one lag
  and halving sum, L13583 instantiation, and L328 / L13504 lag bounds.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13617_parametric_fixed_lag_return/_proof

[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|..]]

***

## Setup and exact logarithmic identity

Let $O(z) = (3z + 1)/2^{e(z)}$ on odd positive integers with
$e(z) = v_2(3z + 1)$, $z_t = O^t(z_0)$, $\alpha = \log_2 3$,
$S(t, h) = \sum_{i=0}^{h-1} e(z_{t+i})$, and
$B(t, h) = \sum_{i=0}^{h-1} \log_2(1 + 1/(3 z_{t+i})) \ge 0$. Taking the
telescoping product of
$z_{i+1}/z_i = 3 \cdot 2^{-e(z_i)}(1 + 1/(3 z_i))$ over
$i = t, \dots, t + h - 1$ yields the exact identity

$$\log_2\!\left(\frac{z_{t+h}}{z_t}\right) = h\alpha - S(t, h) + B(t, h). \tag{1}$$

Fix a divergent orbit $(z_t)$ of $O$ satisfying
$A(V) := \#\{t \ge 0 : z_t \le V\} \le C_0 V^\beta$ for all $V \ge 1$
with fixed $C_0 > 0$ and $\beta \in (0, 1)$, and put
$\omega := 1/(1 + \beta) \in (1/2, 1)$ and
$\tau := 1 - \omega/2 = (1 + 2\beta)/(2(1 + \beta))$. Note the exact
algebraic identity $(1 - \omega)/\beta = \omega$. Since $(z_t)$ is
divergent, all its values are pairwise distinct.

---

## Proof of (a): parametric fixed-lag return

Fix $\omega' \in (0, \omega]$ and a large parameter $X$ of the witness,
with band system $U$ of width $8$ below $X$ and stretch
$z_{i_0}, \dots, z_{i_0 + N - 1}$ in $[1, X]$ of length
$N \ge c \sqrt{X}$, where $D_0 = o(N)$ indices lie outside $U$.

### Step 1: centers and colors

Call an index $t \in [i_0, i_0 + N)$ a **center** if $z_t \in U$ and
$z_t \ge X^{1/4}$. Because the orbit values are pairwise distinct, at
most $X^{1/4} = o(N)$ indices have $z_t < X^{1/4}$, and $D_0 = o(N)$
indices lie outside $U$. Hence $(1 - o(1)) N$ indices in the stretch are
centers. Every center lies in $[X^{1/4}, X]$, so its unique dyadic scale
$Y = 2^m$ with $z_t \in [Y, 2Y)$ satisfies $X^{1/4}/2 < Y \le X$.

Assign each center its **color**: the pair consisting of its dyadic
scale $Y$ and the half ($[Y, \sqrt{2}\,Y)$ or $[\sqrt{2}\,Y, 2Y)$) of
$[Y, 2Y)$ containing $z_t$. The number of possible colors is at most
$C \le 2(\lfloor \log_2 X \rfloor + 2) = O(\log N) = N^{o(1)}$.

### Step 2: uniform small drift on $(1 - o(1)) N$ indices

For any real $V \ge 1$, partitioning the orbit values exceeding $V$ into
dyadic shells $(2^j V, 2^{j+1} V]$ ($j \ge 0$) gives

$$\sum_{t : z_t > V} \frac{1}{z_t} \le \sum_{j=0}^\infty \frac{A(2^{j+1} V)}{2^j V} \le \frac{C_0 2^\beta}{1 - 2^{\beta - 1}} V^{\beta - 1} =: K_1 V^{\beta - 1},$$

where the geometric series converges because $\beta < 1$.

Now take any integer $D$ with $1 \le D \le N / (\log_2 N)^2$, and set
$V := (N/D)^{1/\beta} / \log_2 N \ge 1$ (valid for large $X$). Each
orbit value $z \le V$ occurs at a unique time, so it can appear among
$z_t, \dots, z_{t + D - 1}$ for at most $D$ indices
$t \in [i_0, i_0 + N)$. Thus at most
$D A(V) \le C_0 D V^\beta = C_0 N / (\log_2 N)^\beta = o(N)$ indices $t$
of the stretch satisfy $\min_{0 \le i < D} z_{t+i} \le V$.

For every remaining index $t$, all $D$ values $z_t, \dots, z_{t + D - 1}$
exceed $V$, and $\ln(1 + u) \le u$ gives

$$B(t, D) \le \frac{1}{3\ln 2} \sum_{i=0}^{D-1} \frac{1}{z_{t+i}}.$$

Summing over all remaining indices $t$ counts each distinct orbit value
$z > V$ at most $D$ times, so

$$\sum_{t \text{ remaining}} B(t, D) \le \frac{D}{3\ln 2} \sum_{z > V} \frac{1}{z} \le \frac{K_1}{3\ln 2} D V^{\beta - 1}.$$

By Markov's inequality, at most $N / \log_2 N = o(N)$ remaining indices
exceed the threshold

$$\frac{K_1}{3\ln 2} D V^{\beta - 1} \frac{\log_2 N}{N} = \frac{K_1}{3\ln 2} \left(\frac{D}{N}\right)^{1/\beta} (\log_2 N)^{2 - \beta}.$$

Because $h \mapsto B(t, h)$ is non-decreasing, all but $o(N)$ indices
$t \in [i_0, i_0 + N)$ satisfy

$$B(t, h) \le \left(\frac{D}{N}\right)^{1/\beta} N^{o(1)} \qquad \text{uniformly for } 0 \le h \le D. \tag{2}$$

### Step 3: Dirichlet lag

By Dirichlet's approximation theorem, there exist integers $p_1$ and
$q_1$ with $1 \le q_1 \le \lceil N^{\omega'} \rceil$ and
$|q_1 \alpha - p_1| < N^{-\omega'}$. Put $J := \lceil 400 C \rceil = N^{o(1)}$
and $D := q_1 J \le N^{\omega' + o(1)}$. Because $\omega' \le \omega = 1/(1 + \beta)$
implies $(1 - \omega')/\beta \ge (1 - \omega)/\beta = \omega \ge \omega'$,
we have $(D/N)^{1/\beta} \le N^{-(1 - \omega')/\beta + o(1)} \le N^{-\omega' + o(1)}$,
and $D \le N / (\log_2 N)^2$ for large $X$ since $\omega' < 1$. Applying
(2) and discarding the $o(N)$ exceptional centers leaves $(1 - o(1)) N$
surviving centers, all satisfying $B(t, h) \le N^{-\omega' + o(1)}$ for
every $0 \le h \le q_1 J$.

### Step 4: pairing centers by color and lag

Partition the stretch indices $[i_0, i_0 + N)$ into residue classes
modulo $q_1$ (each an arithmetic progression of step $q_1$), and split
each residue class into consecutive blocks of $J$ terms (with at most
one partial block at the end of each class). The total number of blocks
is at most $N/J + q_1$. Within each block and for each color, pair the
surviving centers of that color greedily in increasing order; at most
one surviving center is left unpaired per block and color. Hence at most

$$C \left(\frac{N}{J} + q_1\right) \le \frac{N}{400} + C q_1 = \frac{N}{400} + o(N)$$

surviving centers remain unpaired (using $\omega' \le \omega < 1$), so
for large $X$ at least $N/3$ disjoint pairs $(t, t + d q_1)$ with
$1 \le d < J$ are formed. Define the **type** of a pair to be its color
together with $d$. Since there are at most $C J = N^{o(1)}$ types, by
the pigeonhole principle some single type holds at least $N^{1 - o(1)}$
disjoint pairs. Because the pairs are disjoint, their starting indices
$t$ — and hence their odd values $z = z_t \in [Y, 2Y)$ — are pairwise
distinct. Set $h := d q_1 \ge 1$ and $s := d p_1$. Then
$h \le q_1 J \le N^{\omega' + o(1)}$ and
$|h\alpha - s| = d |q_1\alpha - p_1| \le J N^{-\omega'} = N^{-\omega' + o(1)}$.

### Step 5: exact common halving sum and return gap

For every chosen pair $(t, t + h)$, both $z_t$ and $z_{t+h} = O^h(z_t)$
lie in the same half of $[Y, 2Y)$, so $|\log_2(z_{t+h}/z_t)| < 1/2$
strictly. By (1),

$$|S(t, h) - s| \le \left|\log_2\!\left(\frac{z_{t+h}}{z_t}\right)\right| + |h\alpha - s| + B(t, h) < \frac{1}{2} + N^{-\omega' + o(1)} < 1$$

for all large $X$. Since $S(t, h)$ and $s$ are integers, $S(t, h) = s$
identically across all chosen pairs. Substituting back into (1) gives
$z_{t+h} = (3^h / 2^s) z_t \cdot 2^{B(t, h)}$. Because $B(t, h) \ge 0$,
$2^B - 1 \le 2 B$ for $0 \le B \le 1$, $3^h / 2^s = 2^{h\alpha - s} = 1 + O(N^{-\omega' + o(1)})$,
and $z_t < 2Y$, we obtain

$$0 \le O^h(z_t) - \frac{3^h}{2^s} z_t = \frac{3^h}{2^s} z_t (2^{B(t, h)} - 1) \le Y N^{-\omega' + o(1)},$$

and by the triangle inequality

$$0 < |O^h(z_t) - z_t| \le \left|O^h(z_t) - \frac{3^h}{2^s} z_t\right| + \left|\frac{3^h}{2^s} - 1\right| z_t \le Y N^{-\omega' + o(1)},$$

where $O^h(z_t) \ne z_t$ because all terms of a divergent orbit are
distinct. Since $Y \le X$ and $N \ge c \sqrt{X} \ge c \sqrt{Y}$, we have
$N^{1 - o(1)} \ge Y^{1/2 - o(1)}$ and
$Y N^{-\omega' + o(1)} \le Y^{1 - \omega'/2 + o(1)}$. Finally,
$Y > X^{1/4}/2 \to \infty$ as $X \to \infty$, so the scales $Y$ are
unbounded. This completes the proof of (a).

---

## Proof of (b): `L13583` instantiation and lag range

Let $(z_t)$ be any divergent orbit of $O$. Its values are precisely the
odd values of the corresponding divergent orbit $(x_k)$ of the shortcut
map $T$, so for every $V \ge 1$,

$$A(V) = \#\{t \ge 0 : z_t \le V\} \le \#\{k \ge 0 : x_k \le V\} \le C V^{9273/10000}$$

by [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 clause (b)]]
(with a non-effective absolute constant $C \ge 1$). Applying clause (a)
with $\beta = 9273/10000$ and $\omega' = \omega$ yields the exact
rational exponents

$$\omega = \frac{1}{1 + 9273/10000} = \frac{10000}{19273} = 0.5188605821\dots, \qquad \tau = 1 - \frac{\omega}{2} = \frac{14273}{19273} = 0.7405697089\dots.$$

For the lag range, restrict the surviving centers in Step 1 to centers
whose window of radius $\lceil K n \rceil$ ($K \ge 2$,
$n = \lceil \log_3(8Y) \rceil$) is a good window (ending an admissible
width-$8$ path as in
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 clause (a)]];
all but $o(N)$ centers have this property, keeping $N^{o(1)}$ colors).

- **Lower lag bound via `L328`:** Since $h \ge 1$ and
  $|h\alpha - s| \le N^{-\omega + o(1)}$, we have $s \le 2h$ for large
  $X$. By
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  ($\kappa = 13.3$, together with irrationality of $\alpha$ to absorb
  finitely many small $h$), there is a constant $c_R > 0$ such that
  $c_R h^{-\kappa} \le |h\alpha - s| \le N^{-\omega + o(1)} \le Y^{-\omega/2 + o(1)}$
  for all $h \ge 1$, giving
  $h \ge Y^{\omega/(2\kappa) - o(1)}$ with
  $\omega/(2\kappa) = \frac{10000}{19273 \cdot 26.6} = \frac{50000}{2563309}$ (`50000/2563309 = 0.0195060369...`).
- **Upper lag bound via `L13504` (a):** Every chosen center lies at
  scale $Y$ and ends an admissible width-$8$ path, so
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 clause (a)]]
  bounds the total number of such centers at scale $Y$ by
  $Y^{d_8 + o(1)}$ with $d_8 = 354/(360\alpha) = 0.6204142576\dots$.
  Hence $N^{1 - o(1)} \le Y^{d_8 + o(1)}$, which gives
  $h \le N^{\omega + o(1)} \le Y^{d_8 \omega + o(1)}$ with
  $d_8 \omega = 0.3219085029\dots$.

Certified 133-bit `flint.arb` verification of all numerical constants
and strict improvements over `L980` is carried out in
[the evidence script](evidence/main.py). $\blacksquare$
