---
name: theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent
desc: |
  Generalized L13533-H1 joint-projection engine (fixed-1 block indicator
  moment lifting and two-parameter local estimate) yielding the first explicit
  unconditional H1 residence exponents below L13495's s*: 5728/10000 at b = 1
  and 5719/10000 at b = 16, raising the window-maximum growth exponent to
  10000/5719. Non-effective.
tags: []
sources: []
id: L13611
statement: |
  T is the shortcut map on positive integers (T(x) = x/2 for even x,
  (3x + 1)/2 for odd x). Put alpha = log2 3, p_0 = 1/alpha,
  H2(x) = -x log2 x - (1 - x) log2(1 - x), and
  s* = (3/5) H2((p_0 - 2/5)/(3/5)). A row (B, N) consists of an integer
  B >= 1 and N consecutive pairwise distinct iterates x_b, ..., x_(b+N-1) of
  one T-orbit lying in [1, 2^B). A sequence of rows (B_i, N_i) satisfies the
  depth condition at a in (0, p_0) when for every fixed integer d >= 1,
  liminf_(i -> infinity) (1/N_i) #{t in [b_i, b_i + N_i) : 2^d | (x_t + 1)}
  >= a.
  (a) Generalized block-moment lifting: for integers t >= 0, m >= 1, k >= 1
  and nonnegative functions g_t on Z/2^t Z and g on Z/2^m Z, the function
  G(x) = g_t(x mod 2^t) g(T^t(x) mod 2^m) on Z/2^(t+m) Z satisfies
  A_k[G] <= A_k[g_t] A_k[g], where
  A_k[f] = sum_(d mod 2^r) (sum_(v mod 2^r) f(v) f(v + d))^k. For the fixed
  all-one block indicator g_(one,m)(v) = 1_(v = -1 mod 2^m), A_k[g_(one,m)]
  = 1. Consequently, on any partition of [0, u) into fixed-1 intervals of
  total length f, n_b free blocks of length b, and n_1 single free positions,
  the tilted indicator G_J(x) = z^(a_free(x)) 1_(all-1 on fixed positions)
  satisfies A_k[G_J] <= (1 + z)^(2 k n_1) 2^(2 k (u - f) F_(k,b)(z)).
  (b) Two-parameter joint-projection local estimate: for any fixed block
  length b >= 1, finite rational tilt menu Z subset (0, infinity), finite
  order set K_fin subset Z_(>= 2) (K = {1} union K_fin union {infinity}),
  real L > 1 (g_L = 2(1 - 1/L)), and e in (0, 1), put
  r_0 = b ceil(32/(b e)). There exist D, N, P_0 (depending on b, Z, K, L, e)
  and an ineffective threshold h_0 (from L13533) such that for every h >= h_0
  (q = floor(L h)) and every interval I of 2^h consecutive integers, each
  n in I receives a 2D profile pi(n) = ((n_B/q, a_B, p_B))_B on
  Delta = {(a, p) : 0 <= a <= p <= 1} with sum (n_B/q) a_B = a^(r_0)(n) and
  sum (n_B/q) p_B = a_q(n)/q, and for every set Pi of 2D profiles the count
  of n in I with pi(n) in Pi is at most
  2^(q (sup_(pi in Pi) V_(g_L)(pi) + e)).
  (c) Explicit unconditional H1 row exponents: for every sequence of rows
  (B_i, N_i) satisfying the depth condition at a_0 = 2/5 (no height or
  macroscopic-run hypothesis),
  limsup_(i -> infinity) (log2 N_i)/B_i <= 5728/10000 (via b = 1 closed-form
  moments) and <= 5719/10000 (via exact b = 16 moments, saving more than
  0.00495 below s*).
  (d) Explicit unconditional H1 orbit residence and window-maximum growth:
  for every divergent T-orbit x_t = T^t(n) satisfying H1,
  limsup_(X -> infinity) (log2 R_n(X))/log2 X <= 5719/10000; and for every
  eps > 0 there is an ineffective M_0 (depending on the orbit) such that for
  all integers M >= M_0 and all s >= 0,
  max_(s <= t <= s + M) x_t >= (M + 1)^(1/(5719/10000 + eps)),
  where 10000/5719 lies in (1.74855744, 1.74855745) > 1/s*.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13533
  - L13495
created: 2026-12-07T10:15:00Z
updated: 2026-12-07T10:15:00Z
---

# theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_proof|_proof]]: Complete proof of L13611: generalized fixed-1 and free block-moment lifting,
two-parameter 2D energy increment and L13533-H1 local estimate, single-hyperplane
reverse-Markov reduction for b = 1 and b = 16, and the H1 orbit residence and
window-maximum growth corollary.

[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence/_index|evidence/]]: Exact Python and 133-bit flint.arb interval certification for L13611:
brute-force Lemma 1 lifting checks, exact b = 16 nmod_poly moment table
cross-checked bit-for-bit against L13537, continuous 2D arb certificates for
5728/10000 (b = 1) and 5719/10000 (b = 16), and window-maximum exponent checks.

***

**Every divergent shortcut orbit satisfying `H1` has residence exponent at
most `5719/10000 = 0.5719` (`5728/10000` already from closed-form $b = 1$
moments), replacing the non-explicit compactness saving below `L13495`'s
$s^* \in (0.5768506779, 0.5768506780)$ with a certified explicit bound and
raising the window-maximum growth exponent from $1/s^*$ to `10000/5719`.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $T(x) = (3x + 1)/2$ ($x$ odd)
on $\mathbb{Z}_{\ge 1}$. Put $\alpha = \log_2 3$, $p_0 = 1/\alpha$,
$H_2(x) = -x\log_2 x - (1 - x)\log_2(1 - x)$, and
$s^* = \frac{3}{5} H_2\bigl((p_0 - 2/5)/(3/5)\bigr)$. A **row** $(B, N)$ is
an integer $B \ge 1$ together with $N$ consecutive pairwise distinct iterates
$x_b, \dots, x_{b+N-1} \in [1, 2^B)$ of one $T$-orbit. A sequence of rows
$(B_i, N_i)$ satisfies the **depth condition at $a \in (0, p_0)$** when, for
every fixed integer $d \ge 1$,

$$
\liminf_{i \to \infty} \frac{1}{N_i}
\#\{t \in [b_i, b_i + N_i) : 2^d \mid (x_t + 1)\} \ge a.
$$

For an integer $m \ge 1$, a nonnegative function
$f : \mathbb{Z}/2^m\mathbb{Z} \to \mathbb{R}_{\ge 0}$, and an integer
$k \ge 1$, put
$A_k[f] = \sum_{d \bmod 2^m}\bigl(\sum_{v \bmod 2^m} f(v) f(v + d)\bigr)^k$.
For a free block of length $b \ge 1$ and $z > 0$, let $a_b(v)$ count the odd
terms among $v, T(v), \dots, T^{b-1}(v)$, $A_{k,b}(z) = A_k[z^{a_b}]$, and
$F_{k,b}(z) = \frac{\log_2 A_{k,b}(z)}{2 k b}$.

On $\Delta = \{(a, p) \in [0, 1]^2 : 0 \le a \le p \le 1\}$, define
$H(a, p) = (1 - a) H_2\bigl((p - a)/(1 - a)\bigr)$ ($H(1, 1) = 0$). For a
block length $b \ge 1$, a finite rational tilt menu
$\mathcal{Z} \subset (0, \infty)$, and a finite set of orders
$\mathcal{K}_{\mathrm{fin}} \subset \mathbb{Z}_{\ge 2}$
($\mathcal{K} = \{1\} \cup \mathcal{K}_{\mathrm{fin}} \cup \{\infty\}$), set
$S_1(a, p) = H(a, p)$, $S_\infty(a, p) = \frac{1}{2} H(a, p)$, and for
$k \in \mathcal{K}_{\mathrm{fin}}$,

$$
S_k(a, p) = \min\!\left(\frac{k + 1}{2 k} H(a, p),\;
\min_{z \in \mathcal{Z}} \bigl[(1 - a) F_{k,b}(z) - (p - a)\log_2 z\bigr]\right).
$$

Put $c(p) = \max(1, \alpha p)$, $\omega(p) = \min(1, 2\alpha p)$,
$V_k(a, p) = (1 - \omega(p)) H(a, p) + \omega(p) S_k(a, p)$, and
$W_k(p) = c(p)\omega(p)(1 - 1/k)$ ($1/\infty = 0$). For a finite 2D profile
$\pi = ((m_i, a_i, p_i))_i$ ($\sum m_i = 1$, $(a_i, p_i) \in \Delta$) and
budget $g > 0$, put
$V_g(\pi) = \inf\{\sum_{i,k} m_i \lambda_{i,k} V_k(a_i, p_i) :
\lambda_{i,k} \ge 0,\; \sum_k \lambda_{i,k} = 1,\;
\sum_{i,k} m_i \lambda_{i,k} W_k(p_i) \le g\}$.

For $r_0 = b\lceil 32/(b e) \rceil$, $q = \lfloor L h \rfloor$, and
$J = \lfloor q/r_0 \rfloor$, let $I_{\mathrm{one}}(n)$ be the union of all
aligned macro-cells $M_j = [j r_0, (j+1) r_0)$ ($0 \le j < J$) on which the
length-$q$ parity word $W(n)$ is $1^{r_0}$, and put
$a^{(r_0)}(n) = |I_{\mathrm{one}}(n)|/q$ and $p(n) = a_q(n)/q$.

**Claim.**

- **(a) Generalized block-moment lifting.** For integers $t \ge 0$, $m \ge 1$,
  $k \ge 1$ and nonnegative functions $g_t$ on $\mathbb{Z}/2^t\mathbb{Z}$ and
  $g$ on $\mathbb{Z}/2^m\mathbb{Z}$, the lifted function
  $G(x) = g_t(x \bmod 2^t) g(T^t(x) \bmod 2^m)$ on
  $\mathbb{Z}/2^{t+m}\mathbb{Z}$ satisfies $A_k[G] \le A_k[g_t] A_k[g]$. For
  the fixed all-one indicator $g_{\mathrm{one},m}(v) = \mathbf{1}_{v \equiv -1 \pmod{2^m}}$,
  $A_k[g_{\mathrm{one},m}] = 1$. On any partition of $[0, u)$ into disjoint
  fixed-`1` intervals of total length $f$, $n_b$ free blocks of length $b$,
  and $n_1$ single free positions, the weighted indicator $G_J(x) = z^{a_{\mathrm{free}}(x)}$
  (on residues with $1$ at every fixed-`1` position, and $0$ otherwise)
  satisfies

  $$
  A_k[G_J] \le A_{k,b}(z)^{n_b} A_{k,1}(z)^{n_1}
  \le (1 + z)^{2 k n_1} 2^{2 k (u - f) F_{k,b}(z)}.
  $$

- **(b) Two-parameter joint-projection local estimate.** Fix $b, \mathcal{Z}, \mathcal{K}$,
  real $L > 1$ ($g_L = 2(1 - 1/L)$), and $e \in (0, 1)$, and put
  $r_0 = b\lceil 32/(b e) \rceil$. There exist $D, N, P_0$ (depending only on
  $b, \mathcal{Z}, \mathcal{K}, L, e$) and an ineffective threshold $h_0$
  (from `L13533`) such that for every integer $h \ge h_0$ ($q = \lfloor L h \rfloor$)
  and every set $I$ of $2^h$ consecutive integers: each $n \in I$ is assigned
  a level $l(n) \le N$ and a 2D profile $\pi(n) = ((n_B/q, a_B, p_B))_B$ over
  level-$l(n)$ blocks with $\sum_B (n_B/q) a_B = a^{(r_0)}(n)$ and
  $\sum_B (n_B/q) p_B = p(n)$; and for any set $\Pi$ of 2D profiles on $\Delta$,
  the number of $n \in I$ with $\pi(n) \in \Pi$ is at most

  $$
  2^{q (\sup_{\pi \in \Pi} V_{g_L}(\pi) + e)}.
  $$

- **(c) Explicit unconditional `H1` row exponents.** Every sequence of rows
  $(B_i, N_i)$ satisfying the depth condition at $a_0 = 2/5$ (with no height
  or macroscopic-run hypothesis) satisfies

  $$
  \limsup_{i \to \infty} \frac{\log_2 N_i}{B_i} \le \frac{5728}{10000}
  \quad (b = 1\text{ closed form}),
  \qquad
  \limsup_{i \to \infty} \frac{\log_2 N_i}{B_i} \le \frac{5719}{10000}
  \quad (b = 16\text{ exact table}).
  $$

- **(d) Explicit unconditional `H1` orbit residence and window-maximum growth.**
  Every divergent $T$-orbit $x_t = T^t(n)$ satisfying `H1` has residence
  count $R_n(X) = \#\{t \ge 0 : T^t(n) \le X\}$ satisfying
  $\limsup_{X \to \infty} (\log_2 R_n(X))/\log_2 X \le 5719/10000$. Moreover,
  for every $\varepsilon > 0$ there is an ineffective $M_0$ (depending on the
  orbit) such that for all integers $M \ge M_0$ and all $s \ge 0$,

  $$
  \max_{s \le t \le s + M} x_t \ge (M + 1)^{1 / (5719/10000 + \varepsilon)},
  $$

  where $10000/5719 \in (1.74855744, 1.74855745) > 1/s^* \in (1.73355087, 1.73355088)$.

## What it says

**First explicit unconditional saving below `L13495`'s $s^*$.**
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0)]]
proved $\limsup (\log_2 R_n(X))/\log_2 X \le s^* \in (0.5768506779, 0.5768506780)$
under `H1`, and
[[research/g2_divergence/band_residence/strict_saving_under_h1|the strict-saving report]]
lowered $s^*$ to $s^* - \eta(2/5)$ via a compactness contradiction yielding no
explicit value for $\eta(2/5) > 0$. By observing that the moment-lifting
proof of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
uses only nonnegativity and affine invariance, clause (a) inserts fixed-$1^{r_0}$
indicators at zero moment cost ($A_k[g_{\mathrm{one},m}] = 1$). Tracking both
ones density $p$ and fixed-$1^{r_0}$ density $a$ in a 2D energy-increment
profile (clause (b)) and applying a single-hyperplane reverse-Markov bound
delivers explicit certified exponents `5728/10000` (from $b = 1$ closed-form
moments alone) and `5719/10000` (from exact $b = 16$ moments, saving over
$0.00495$ below $s^*$).

## What it does not give

- **Not effective.** Clauses (b)–(d) inherit the ineffective threshold $h_0$
  of `L13533` Clause (a) (finite-place rational Subspace Theorem at
  $S = \{\infty, 2, 3\}$).
- **Does not reach $1/2$.** The unconditional exponent `5719/10000` remains
  above the quadratic threshold $1/2$ needed for `L527` tower kill.
- **Requires integer distinctness and `H1`.** The proof fails for $2$-adic
  integers $\mathbb{Z}_2$ (no interval $[0, 2^B)$), odd-denominator rationals
  (multiple translates mod $2^q$), cycles (bounded distinct values), and
  non-`H1` divergent orbits ($a_0 = 0$ collapses back to `L13533 (c)`).

## What was on file and what is new

- **On file:** `L13495` proved the exponent $s^*$ under `H1`; `L13533`
  established the one-parameter joint-projection engine for general words;
  `strict_saving_under_h1` reported an unknown positive saving $\eta(2/5) > 0$
  by compactness.
- **New here:** generalized fixed-`1` + free autocorrelation moment lifting
  (clause (a)), the two-parameter `L13533`-`H1` local estimate (clause (b)),
  and the first explicit unconditional `H1` residence exponents `5728/10000`
  ($b = 1$) and `5719/10000` ($b = 16$) with continuous 133-bit `flint.arb`
  interval certificates.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is filed
in the corpus, and no Lean proof covers this claim. An independent second
reader audited the proofs and re-verified the exact `Fraction` lifting
inequalities, the $b = 16$ table against `L13537`, and all continuous ball
certificates independently (`refutation-failed`).

**Dependency roles.**
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
supplies Clause (a), Lemmas 2.2, 4.2, 4.3, 5.1, and Proposition 4.4 for the
joint-projection local estimate in clause (b).
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0)]]
supplies Lemmas 1(a)–(b), 2, and 3(iii) on parity-word residues, all-one
runs, and present-dominated density in clauses (a), (c), and (d).

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence/main.py

## Roadmap

- [ ] File an independent verification record under `docs/verification.md`.
- [ ] Extend the exact moment tables beyond $b = 16$ or couple with
  higher-base spectral bounds to lower the unconditional `H1` exponent further.
