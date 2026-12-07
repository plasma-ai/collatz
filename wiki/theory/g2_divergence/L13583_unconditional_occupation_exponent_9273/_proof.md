---
name: theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_proof
desc: |
  Proof of L13583: block-divisor lifting to b = 80 = lcm(8, 16, 20),
  Lagrangian dual convexity upper bounds over 2765 multiplier intervals
  and 4000 density cells certifying R_(87/50)(63092/100000) <=
  0.532916705751, orbit-charging recurrence and strong induction giving
  C V^(9273/10000), and consequences for divergent orbits, window
  maxima, reciprocal sums, positive cycles, and L12950 excursion slopes.
tags: []
sources: []
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T08:47:43Z
---

# theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_proof

[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|..]]

***

This page proves
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]].
It consumes clauses (b) and (c) of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
together with the dual representation of $R_L(p_0)$ (Corollary 5.2 of
[[theory/spine_potential/L13533_joint_projection_half_floor/_proof|the proof page of L13533]]),
and, for clause (f) only, the excursion deduction of
[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]].
No new invocation of the Subspace theorem is made. All orbit-charging,
Lagrangian-convexity, and finite-certificate steps are proved directly
below.

## Setting

Let $T : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ be the shortcut map:

$$
T(x) = \begin{cases} x / 2 & \text{if } x \text{ is even,} \\ (3x + 1) / 2 & \text{if } x \text{ is odd.} \end{cases}
$$

For $q \ge 1$ and $n \in \mathbb{Z}$, let $a_q(n)$ be the number of odd
terms among $n, T(n), \dots, T^{q-1}(n)$. Put

$$
\alpha = \log_2 3 = 1.584962500721156..., \qquad \theta = \frac{1}{\alpha} = \log_3 2 = 0.630929753571457...,
$$

$$
H_2(p) = -p\log_2 p - (1-p)\log_2(1-p), \qquad h = H_2(\theta) = 0.949955527188330..., \qquad \eta^* = 1 - h = 0.050044472811669...,
$$

and set $\beta = 9273/10000 = 0.9273$ and $\eta = 1 - \beta = 727/10000 = 0.0727$.

## 1. Certified dual upper bound on $R_L(p_0)$

Apply `L13533` clauses (b) and (c) with the fixed finite parameter set:

- Block length $b = 80 = \operatorname{lcm}(8, 16, 20)$.
- Finite order set $\mathcal{K} = \{2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32\}$
  (so the full order set of `L13533` is $\{1\} \cup \mathcal{K} \cup \{\infty\}$).
- Horizon $L = 87/50 = 1.74$, with budget $g_L = 2(1 - 1/L) = 74/87$ and
  $1/g_L = 87/74 < 6/5$.
- Threshold density $p_0 = 63092/100000 = 15773/25000 = 0.63092$.
- Reserve margin $e = 10^{-6} > 0$.
- Finite tilt menu $\mathcal{Z} = \mathcal{Z}_8 \cup \mathcal{Z}_{16} \cup \mathcal{Z}_{20} \subset \mathbb{Q}_{>0}$,
  where:
  - $\mathcal{Z}_8$ is the 329-tilt menu of `L13533`, consisting of
    $t/128$ for $64 \le t \le 384$ and $1/8, 1/4, 3/8, 4, 6, 8, 12, 16$;
  - $\mathcal{Z}_{16}$ is the 61-tilt menu consisting of $i/16$ for odd
    $3 \le i \le 55$, the integers $1, 4, 5, 7$, and their reciprocals;
  - $\mathcal{Z}_{20} = \{13/10, 4/3, 27/20, 19/10, 31/16, 2\}$.

Recall the notation of `L13533`: for integers $b', k \ge 1$ and $z > 0$,

$$
A_{k, b'}(z) = \sum_{d \bmod 2^{b'}} \left(\sum_{x \bmod 2^{b'}} z^{a_{b'}(x) + a_{b'}(x + d)}\right)^k, \qquad F_{k, b'}(z) = \frac{\log_2 A_{k, b'}(z)}{2 k b'}.
$$

For $p \in [0, 1]$, put $c(p) = \max(1, \alpha p)$,
$\omega(p) = \min(1, 2\alpha p)$, $S_1(p) = H_2(p)$,
$S_\infty(p) = H_2(p)/2$, and for $k \in \mathcal{K}$,

$$
S_k(p) = \min\!\left(\frac{k + 1}{2k} H_2(p),\; \min_{z \in \mathcal{Z}} \bigl[F_{k, 80}(z) - p \log_2 z\bigr]\right),
$$

$$
V_k(p) = (1 - \omega(p)) H_2(p) + \omega(p) S_k(p), \qquad W_k(p) = c(p)\,\omega(p)\left(1 - \frac{1}{k}\right),
$$

with $1/\infty = 0$. For a dual multiplier $l \ge 0$, set
$\psi_l(p) = \min_{k \in \{1\} \cup \mathcal{K} \cup \{\infty\}} [V_k(p) + l W_k(p)]$.

**Lemma 1.1 (block-divisor monotonicity).** *For every $b' \in \{8, 16, 20\}$, every $k \in \mathcal{K}$, and every $z > 0$,*

$$
F_{k, 80}(z) \le F_{k, b'}(z).
$$

*Proof.* Each $b' \in \{8, 16, 20\}$ divides $80$ (with quotients
$10, 5, 4$). Repeated application of `L13533` clause (b)
($A_{k, b_1 + b_2}(z) \le A_{k, b_1}(z) A_{k, b_2}(z)$) yields
$A_{k, 80}(z) \le A_{k, b'}(z)^{80 / b'}$. Taking $\log_2$ and dividing
by $2 k \cdot 80$ gives $F_{k, 80}(z) \le F_{k, b'}(z)$. $\blacksquare$

In particular, for every $k \in \mathcal{K}$, every $b' \in \{8, 16, 20\}$,
every $z \in \mathcal{Z}_{b'}$, and every $p \in [0, 1]$, we have
$S_k(p) \le F_{k, b'}(z) - p\log_2 z$. In the finite certificate, $b' = 16$
is evaluated on the 10 orders $\{2, 3, 4, 5, 6, 8, 10, 12, 16, 24\}$ and
$b' \in \{8, 20\}$ on all 12 orders of $\mathcal{K}$; omitting any valid
$(b', z)$ candidate from a minimum only makes the upper bound larger.

**Lemma 1.2 (Lagrangian dual bound on a multiplier interval).** *Let
$0 \le l_- < l_+$ and $\mu \ge 0$ be real. For every $l \in [l_-, l_+]$
and every profile $\pi = \{(m_i, p_i)\}$ ($m_i > 0$, $\sum_i m_i = 1$,
$p_i \in [0, 1]$) with $\sum_i m_i p_i \ge p_0$,*

$$
\sum_i m_i \psi_l(p_i) - l g_L \le \sup_{p \in [0, 1]} \bigl(\psi_{l_+}(p) + \mu p\bigr) - \mu p_0 - l_- g_L.
$$

*Proof.* Because $W_k(p) \ge 0$ and $l \le l_+$, $\psi_l(p) \le \psi_{l_+}(p)$
for all $p \in [0, 1]$. Since $\mu \ge 0$ and $\sum_i m_i p_i \ge p_0$,

$$
\sum_i m_i \psi_l(p_i) \le \sum_i m_i \psi_{l_+}(p_i) + \mu\left(\sum_i m_i p_i - p_0\right) = \sum_i m_i\bigl(\psi_{l_+}(p_i) + \mu p_i\bigr) - \mu p_0 \le \sup_{p \in [0, 1]}\bigl(\psi_{l_+}(p) + \mu p\bigr) - \mu p_0.
$$

Subtracting $l g_L \ge l_- g_L$ (as $g_L > 0$) gives the bound.
$\blacksquare$

**Lemma 1.3 (cellwise upper bounds via convexity).** *Let
$\underline{\alpha} = 1584962500721 / 10^{12}$ and
$\bar\alpha = 1584962500722 / 10^{12}$ satisfy
$\underline{\alpha} < \alpha < \bar\alpha$. Fix $l_+ > 0$, $\mu \ge 0$,
and any closed subinterval $[a, b] \subset [0, 1]$.*

1. *Low-density regime $[a, b] \subset [0, 8/25]$.* Since $8/25 < 1/2$
   and $\bar\alpha \cdot (8/25) = 0.50718800023104 < 1$, every
   $p \in [a, b]$ satisfies $H_2(p) \le H_2(b)$, $c(p) = 1$, and
   $\underline{\omega}(a) \le \omega(p) \le \overline{\omega}(b)$, where
   $\underline{\omega}(a) = \min(1, 2\underline{\alpha} a)$ and
   $\overline{\omega}(b) = \min(1, 2\bar\alpha b)$. Hence

$$
\sup_{p \in [a, b]} \bigl(\psi_{l_+}(p) + \mu p\bigr) \le \min\!\left(H_2(b) + \mu b,\;\; H_2(b)\left(1 - \frac{\underline{\omega}(a)}{2}\right) + l_+ \overline{\omega}(b) + \mu b\right).
$$

2. *Unit-$\omega$ regime $[a, b] \subset [8/25, 1]$.* Since
   $2\underline{\alpha} \cdot (8/25) = 1.01437600046144 > 1$, we have
   $\omega(p) = 1$ identically on $[a, b]$, so $V_k(p) = S_k(p)$ and
   $W_k(p) = c(p)(1 - 1/k)$ for all $p \in [a, b]$. Put
   $\bar H_2([a, b]) = \max_{p \in [a, b]} H_2(p)$ (attained at $1/2$ if
   $1/2 \in [a, b]$, at $b$ if $b < 1/2$, and at $a$ if $a > 1/2$), and
   $\bar c(p) = \max(1, \bar\alpha p)$. Then on $[a, b]$:
   - for $k = 1$: $\psi_{l_+}(p) + \mu p \le \bar H_2([a, b]) + \mu b$;
   - for $k = \infty$:
     $\psi_{l_+}(p) + \mu p \le \frac{1}{2}\bar H_2([a, b]) + \max_{p \in \{a, b\}} \bigl(l_+ \bar c(p) + \mu p\bigr)$;
   - for every finite order $k \in \mathcal{K}$, divisor
     $b' \in \{8, 16, 20\}$, tilt $z \in \mathcal{Z}_{b'}$, and
     certified enclosures $\bar F > F_{k, b'}(z)$ and
     $\underline{\ell} < \log_2 z$,

$$
\sup_{p \in [a, b]} \bigl(\psi_{l_+}(p) + \mu p\bigr) \le \max_{p \in \{a, b\}} \left[\bar F + (\mu - \underline{\ell})\,p + l_+\!\left(1 - \frac{1}{k}\right)\bar c(p)\right].
$$

*Proof.* Part 1 follows from the monotonicity of $H_2$, $\mu p$, and
$\omega$ on $[0, 8/25] \subset [0, 1/2]$, choosing $k = 1$ and
$k = \infty$ in $\psi_{l_+}$. For Part 2, $2\alpha p > 2\underline{\alpha}(8/25) > 1$
forces $\omega(p) = 1$. For $k = 1$,
$V_1(p) + \mu p = H_2(p) + \mu p \le \bar H_2([a, b]) + \mu b$. For
$k = \infty$, $p \mapsto l_+ \bar c(p) + \mu p$ is convex on $[a, b]$
(a nonnegative multiple of $\max(1, \bar\alpha p)$ plus a linear term),
so its maximum on $[a, b]$ occurs at an endpoint $p \in \{a, b\}$, and
$c(p) \le \bar c(p)$. For $k \in \mathcal{K}$, Lemma 1.1 together with
$p \ge 0$, $\bar F > F_{k, b'}(z)$, $\underline{\ell} < \log_2 z$, and
$\bar c(p) \ge c(p)$ gives, for every $p \in [a, b]$,

$$
V_k(p) + l_+ W_k(p) + \mu p \le F_{k, b'}(z) + (\mu - \log_2 z)\,p + l_+\!\left(1 - \frac{1}{k}\right)c(p) \le \bar F + (\mu - \underline{\ell})\,p + l_+\!\left(1 - \frac{1}{k}\right)\bar c(p).
$$

Since $l_+(1 - 1/k) > 0$, the right-hand side is convex in $p$ on
$[a, b]$, hence attains its maximum over $[a, b]$ at one of the two
endpoints $p \in \{a, b\}$. $\blacksquare$

**Proposition 1.4 (certified rate bound at $L = 87/50$, $p_0 = 63092/100000$).**
*With the parameters above,*

$$
R_{87/50}\!\left(\frac{63092}{100000}\right) \le \bar R = \frac{532916705751}{10^{12}} = 0.532916705751,
$$

*and with $e = 10^{-6}$,*

$$
\nu = L(\bar R + e) = \frac{46363840400337}{50000000000000} = 0.92727680800674 < \frac{9273}{10000}.
$$

*Proof (computer-certified by [evidence/main.py](evidence/main.py)).*

1. **Constants (256-bit `flint.arb`):** The program certifies
   $\underline{\alpha} < \log_2 3 < \bar\alpha$,
   $\bar\alpha p_0 = 0.99998454095552424 < 1$,
   $2\underline{\alpha}(8/25) = 1.01437600046144 > 1$, and
   $\bar\alpha(8/25) = 0.50718800023104 < 1$.
2. **Exact correlation tables:** For each $b' \in \{8, 16, 20\}$, the
   table
   $T_{b'}[d, m] = \#\{0 \le x < 2^{b'} : a_{b'}(x) + a_{b'}((x+d) \bmod 2^{b'}) = m\}$
   is computed by exact polynomial multiplication in
   $(\mathbb{Z}/P\mathbb{Z})[X]$ via `flint.nmod_poly` with prime
   $P = 998244353$. Because $0 \le T_{b'}[d, m] \le 2^{b'} \le 2^{20} = 1048576 < P$,
   modular reduction recovers every integer entry without rounding
   error. The program verifies nonnegativity, exact symmetry
   $T_{b'}[d, \cdot] = T_{b'}[(-d) \bmod 2^{b'}, \cdot]$, exact column
   sums $\sum_d T_{b'}[d, m] = \binom{2b'}{m}$, direct $O(2^{b'})$
   counts on all 256 shifts at $b' = 8$ and 53 shifts at $b' = 16, 20$,
   and exact-integer `L13533` clause (b) lifting
   $A_{k, 16}(z) \le A_{k, 8}(z)^2$ at $z \in \{1, 4, 1/4\}$.
3. **Exact moments and ball enclosures:** Using the verified symmetry
   $T_{b'}[d] = T_{b'}[2^{b'} - d]$, the program computes exact Python
   arbitrary-precision integers $v^{2kb'} A_{k, b'}(u/v)$ for every
   $z = u/v \in \mathcal{Z}_{b'}$ and $k$, then certifies
   $F_{k, b'}(z) < \bar F_{k, b'}(z) / 10^{12}$ and
   $\underline{\ell}(z) / 10^{12} < \log_2 z$ in 256-bit `flint.arb`
   ball arithmetic. All 610 shared $(z, k)$ entries at $b' = 16$ match
   `L13537`'s retained `assets/moment_rates_16.txt` identically, and the
   72 entries at $b' = 20$ match `assets/moment_rates_20.txt`.
4. **Exact integer dual certification:** By Corollary 5.2 of `L13533`,
   $R_L(p_0) = \sup_{0 \le l \le 1/g_L} [\Psi_l(p_0) - l g_L]$, and
   $1/g_L = 87/74 < 6/5$. The program partitions $[0, 6/5]$ contiguously
   into $2765$ exact rational intervals $[l_-, l_+]$ (widths $1/500$ on
   $[0, 7/20]$ and $[13/25, 6/5]$, $1/5000$ on $[7/20, 11/25]$ and
   $[12/25, 13/25]$, and $1/40000$ on $[11/25, 12/25]$) and partitions
   $[0, 1]$ into $4000$ cells $[i/4000, (i+1)/4000]$ (splitting at the
   exact grid point $1280/4000 = 8/25$). For each multiplier interval
   $[l_-, l_+]$, it chooses a nonnegative rational slope
   $\mu = m_\mu / 10^5 \ge 0$ and evaluates Lemma 1.3 in exact 64-bit
   integer arithmetic in units of $10^{-12}$, rounding every additive
   upper-bound division strictly upward, rounding
   $(\mu p_0 + l_- g_L) \cdot 10^{12}$ strictly downward, and enforcing
   pre-operation bounds keeping every `int64` intermediate below
   $8 \cdot 10^{17} < 2^{63} - 1$ (actual maximum $30429695051361678$).
   Taking the maximum over all $2765$ intervals certifies
   $R_L(p_0) \le 532916705751 / 10^{12}$, attained on
   $[1851/4000, 18511/40000]$ at $\mu = 39787/100000$. Multiplying
   $\bar R + 10^{-6}$ by $L = 87/50$ yields
   $\nu = 46363840400337 / 50000000000000 < 9273/10000$ with margin
   $\beta - \nu = 1159599663 / 50000000000000 = 0.00002319199326 > 0$.
   $\blacksquare$

## 2. Proof of clause (a)

Fix the parameters of Section 1: $b = 80$, $\mathcal{K}$, $\mathcal{Z}$,
$L = 87/50$, $p_0 = 63092/100000$, $e = 10^{-6}$,
$\bar R = 532916705751/10^{12}$,
$\nu = L(\bar R + e) = 46363840400337 / 50000000000000$, and
$\beta = 9273/10000 > \nu$. Put

$$
\rho_0 = 1 - L(1 - \bar\alpha p_0) = \frac{624983188289132611}{625000000000000000} = 0.999973101262612... \in \left(\frac{9}{10}, 1\right).
$$

**Step 1 (local high-density count from `L13533` clause (c)).** By
`L13533` clause (c) applied to $(b, \mathcal{Z}, \mathcal{K}, L, e)$,
there exists a non-effective threshold integer $h_0 \ge 1$ depending
only on $(b, \mathcal{Z}, \mathcal{K}, L, e)$ such that for every
integer $h \ge h_0$, putting $q = \lfloor L h \rfloor$ and
$I = \{0, 1, \dots, 2^h - 1\}$,

$$
\#\{n \in [0, 2^h) : a_q(n) \ge p_0 q\} \le 2^{q(R_L(p_0) + e)}.
$$

Since $0 \le R_L(p_0) \le \bar R$ (by `L13533` and Proposition 1.4),
$R_L(p_0) + e > 0$, and $q = \lfloor L h \rfloor \le L h$,

$$
\#\{n \in [0, 2^h) : a_q(n) \ge p_0 q\} \le 2^{L h (\bar R + e)} = 2^{\nu h} \qquad \text{for every } h \ge h_0. \tag{2.1}
$$

**Step 2 (product bound above the $2^{9h/10}$ floor).** For every
integer $h \ge 1$, putting $q = \lfloor L h \rfloor$, if a positive
integer $x < 2^h$ satisfies $a_q(x) < p_0 q$ and every odd term among
$T^0(x), T^1(x), \dots, T^{q-1}(x)$ is at least $2^{9h/10}$, then

$$
T^q(x) < 2^{\rho_0 h + 2}. \tag{2.2}
$$

Indeed, write $a = a_q(x) < p_0 q$. At each step $0 \le r < q$,
$T^{r+1}(x) = \frac{1}{2} T^r(x)$ if $T^r(x)$ is even, and

$$
T^{r+1}(x) = \frac{3 T^r(x) + 1}{2} = \frac{3}{2} T^r(x)\!\left(1 + \frac{1}{3 T^r(x)}\right) \le \frac{3}{2} T^r(x)\!\left(1 + \frac{1}{3 \cdot 2^{9h/10}}\right)
$$

if $T^r(x)$ is odd, by the floor $T^r(x) \ge 2^{9h/10}$. Multiplying
over $r = 0, \dots, q - 1$ and using $1 + u \le e^u$ and $a \le q$ gives

$$
T^q(x) \le x \cdot 3^a 2^{-q} \left(1 + \frac{1}{3 \cdot 2^{9h/10}}\right)^a < 2^h \cdot 2^{(\alpha p_0 - 1) q} \cdot \exp\!\left(\frac{q}{3 \cdot 2^{9h/10}}\right).
$$

Next, $2^{9h/10} > h$ for every integer $h \ge 1$: for $h = 1$ and
$h = 2$, $2^9 = 512 > 1 = 1^{10}$ and $2^{18} = 262144 > 1024 = 2^{10}$;
for $h \ge 2$, $(h + 1)/h \le 3/2$ and $2^{9/10} > 3/2$ (since
$2^{19} = 524288 > 59049 = 3^{10}$), so induction gives
$2^{9(h+1)/10} = 2^{9/10} \cdot 2^{9h/10} > \frac{3}{2} h \ge h + 1$.
Since $q \le L h < 2 h$,

$$
\frac{q}{3 \cdot 2^{9h/10}} < \frac{2 h}{3 h} = \frac{2}{3}, \qquad \exp\!\left(\frac{q}{3 \cdot 2^{9h/10}}\right) < e^{2/3} < 2
$$

because $e^2 = 7.389056... < 8 = 2^3$. Since $\alpha < \bar\alpha$ and
$\bar\alpha p_0 < 1$, we have $\alpha p_0 - 1 < \bar\alpha p_0 - 1 < 0$.
Multiplying this negative quantity by $q = \lfloor L h \rfloor > L h - 1$
gives

$$
(\alpha p_0 - 1) q < (\bar\alpha p_0 - 1)(L h - 1) = -L(1 - \bar\alpha p_0) h + (1 - \bar\alpha p_0) < -L(1 - \bar\alpha p_0) h + 1.
$$

Adding $h$ and the $+1$ from $\exp(\cdot) < 2$ yields
$T^q(x) < 2^{h - L(1 - \bar\alpha p_0) h + 2} = 2^{\rho_0 h + 2}$,
proving (2.2).

**Step 3 (orbit-charging recurrence).** Let $x_0, x_1, \dots, x_M$ be
any finite list of pairwise distinct positive integers with
$x_{i+1} = T(x_i)$ for $0 \le i < M$. For every integer $h \ge 0$, put

$$
\mathcal{N}(h) = \#\{0 \le i \le M : x_i < 2^h\}.
$$

Because the terms $x_i$ are pairwise distinct positive integers,
$\mathcal{N}(h) \le 2^h - 1 < 2^h$ for all $h \ge 0$ (and
$\mathcal{N}(0) = 0$).

Fix any integer $h \ge h_0$, and put $q = \lfloor L h \rfloor$ and
$h' = \lceil \rho_0 h \rceil + 2$. Partition the indices
$i \in \{0, \dots, M\}$ with $x_i < 2^h$ into three classes:

1. *Tail indices ($i > M - q$):* The integers in
   $[\max(0, M - q + 1), M]$ number at most $q$.
2. *High-density indices ($i \le M - q$ and $a_q(x_i) \ge p_0 q$):*
   Since $x_0, \dots, x_M$ are pairwise distinct integers in
   $[1, 2^h) \subset [0, 2^h)$, the map $i \mapsto x_i$ injects this
   class into $\{n \in [0, 2^h) : a_q(n) \ge p_0 q\}$. By (2.1), this
   class has size at most $2^{\nu h}$.
3. *Low-density indices ($i \le M - q$ and $a_q(x_i) < p_0 q$):* For
   each such $i$, the terms $x_i, x_{i+1}, \dots, x_{i+q}$ lie in the
   list and satisfy $x_{i+r} = T^r(x_i)$. If some odd term among
   $x_i, \dots, x_{i+q-1}$ is strictly below $2^{9h/10}$, select the
   least such index $j \in \{i, \dots, i + q - 1\}$; then
   $x_j < 2^{9h/10} < 2^{\rho_0 h} \le 2^{h'}$ (as $9/10 < \rho_0$).
   Otherwise every odd term among $x_i, \dots, x_{i+q-1}$ is at least
   $2^{9h/10}$, so (2.2) gives $x_{i+q} = T^q(x_i) < 2^{\rho_0 h + 2} \le 2^{h'}$,
   and we select $j = i + q$. In either case, $i \le j \le i + q$ and
   $x_j < 2^{h'}$. For any fixed $j$ counted by $\mathcal{N}(h')$, any
   $i$ selecting $j$ lies in $\{j - q, \dots, j\}$, so $j$ is selected
   at most $q + 1$ times. Thus the low-density class has size at most
   $(q + 1)\,\mathcal{N}(h')$.

Combining all three classes gives, for every integer $h \ge h_0$,

$$
\mathcal{N}(h) \le (q + 1)\,\mathcal{N}(h') + q + 2^{\nu h}. \tag{2.3}
$$

**Step 4 (strong induction and extension to real $V \ge 1$).** Because
$\rho_0 < 1$, $h' - h = \lceil \rho_0 h \rceil + 2 - h < -(1 - \rho_0) h + 3$,
so $h' < h$ for all $h \ge 3 / (1 - \rho_0)$. Moreover, since
$\beta > \nu > 0$ and $1 - \rho_0 > 0$, as $h \to \infty$ both

$$
(q + 1)\,2^{\beta(h' - h)} \le (L h + 1)\,2^{\beta(3 - (1 - \rho_0) h)} \longrightarrow 0
\qquad\text{and}\qquad
\frac{q + 2^{\nu h}}{2^{\beta h}} \le \frac{L h + 2^{\nu h}}{2^{\beta h}} \longrightarrow 0.
$$

Choose an integer $h_1 \ge \max(h_0, 1)$ (depending only on
$h_0, L, \rho_0, \beta, \nu$, independent of the list $x_0, \dots, x_M$)
such that for every integer $h \ge h_1$,

$$
h' < h, \qquad (q + 1)\,2^{\beta(h' - h)} \le \frac{1}{2}, \qquad q + 2^{\nu h} \le \frac{1}{2}\,2^{\beta h}. \tag{2.4}
$$

Put $C_0 = 2^{(1 - \beta) h_1} \ge 1$. Strong induction on $h \ge 0$
gives $\mathcal{N}(h) \le C_0 2^{\beta h}$ for every integer $h \ge 0$:

- *Base cases ($0 \le h < h_1$):*
  $\mathcal{N}(h) \le 2^h = 2^{(1 - \beta) h}\, 2^{\beta h} \le 2^{(1 - \beta) h_1}\, 2^{\beta h} = C_0 2^{\beta h}$
  since $1 - \beta > 0$.
- *Inductive step ($h \ge h_1$):* Because $h \ge h_1 \ge h_0$, (2.3)
  holds, and because $0 \le h' < h$, the induction hypothesis gives
  $\mathcal{N}(h') \le C_0 2^{\beta h'}$. Applying (2.4) and $C_0 \ge 1$,

$$
\mathcal{N}(h) \le (q + 1) C_0 2^{\beta h'} + q + 2^{\nu h} = C_0 2^{\beta h}\cdot(q + 1) 2^{\beta(h' - h)} + (q + 2^{\nu h}) \le \frac{1}{2} C_0 2^{\beta h} + \frac{1}{2} 2^{\beta h} \le C_0 2^{\beta h}.
$$

Finally, for any real $V \ge 1$, set $h = \lfloor \log_2 V \rfloor + 1 \ge 1$.
Then $2^{h - 1} \le V < 2^h$, so every integer $x_i \le V$ satisfies
$x_i < 2^h$, and $2^h \le 2 V$. Setting $C = 2^\beta C_0 \ge 1$ (an
absolute, non-effective constant) yields

$$
\#\{0 \le i \le M : x_i \le V\} \le \mathcal{N}(h) \le C_0 2^{\beta h} \le C_0 (2 V)^\beta = C \, V^\beta. \qquad \blacksquare
$$

## 3. Proof of clauses (b) to (f)

Let $C \ge 1$ be the absolute constant of clause (a).

- **Clause (b) (divergent orbits).** If $(x_t)_{t \ge 0}$ is a divergent
  positive $T$-orbit, its terms are pairwise distinct: if $x_i = x_j$
  for some $i < j$, determinism of $T$ makes $(x_t)$ eventually periodic
  and bounded, contradicting $x_t \to \infty$. Because $x_t \to \infty$,
  the set $\{t \ge 0 : x_t \le V\}$ is finite, hence contained in
  $\{0, \dots, M\}$ for some $M \ge 0$. Applying clause (a) to
  $x_0, \dots, x_M$ yields $A(V) \le C V^\beta = C V^{1 - \eta}$.
- **Clause (c) (window and running maxima).** Put
  $V = \max_{s \le t \le s + N} x_t \ge 1$. Applying clause (a) to the
  pairwise-distinct $T$-segment $x_s, x_{s+1}, \dots, x_{s+N}$ gives
  $N + 1 \le C V^\beta$, whence $V \ge ((N + 1)/C)^{1/\beta}$. Here
  $1/\beta = 10000/9273 > 14/13$ since $13 \cdot 10000 = 130000 > 129822 = 14 \cdot 9273$.
- **Clause (d) (reciprocal power sums).** Partitioning $\{t \ge 0\}$
  into dyadic shells $2^k \le x_t < 2^{k+1}$ ($k \ge 0$) and applying
  clause (b) gives, for every real $s > \beta = 9273/10000$,

$$
\sum_{t=0}^\infty x_t^{-s} \le \sum_{k=0}^\infty A(2^{k+1})\,2^{-s k} \le C \sum_{k=0}^\infty 2^{\beta(k+1) - s k} = \frac{C \, 2^\beta}{1 - 2^{-(s - \beta)}} < \infty.
$$

  In particular, $13/14 > 9273/10000$ since
  $13 \cdot 10000 = 130000 > 129822 = 14 \cdot 9273$.

- **Clause (e) (positive cycles).** A positive $T$-cycle of least
  period $P \ge 1$ forms a finite pairwise-distinct $T$-segment
  $x_0, \dots, x_{P-1}$, so clauses (a) and (c) apply directly.
- **Clause (f) (paid-excursion slope).** In
  [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_proof|the proof of L12950]],
  on a positive coefficient survivor under `L6000` and `L6001`, the only
  visit-count input to $H + 1 \le C_\theta ((27/8) B_m \Lambda_H)^\theta$
  is the bound $\#\{u \le H : x_u \le V\} \le C_\theta V^\theta$ for
  pairwise-distinct $T$-segments. Substituting clause (a) with
  $\theta = \beta = 9273/10000$ gives
  $\Lambda_H \ge \frac{8}{27 B_m}((H + 1)/C)^{1/\beta}$, hence

$$
\Pi_m(H) = \max_{4n \le H} \log\!\left(\frac{\lambda_{4n}}{4n + 1}\right) \ge \log\!\left(\frac{\Lambda_H}{H + 1}\right) \ge \left(\frac{1}{\beta} - 1\right)\log(H + 1) - c_m,
$$

  with $1/\beta - 1 = 727/9273 > 1/13$ (since
  $13 \cdot 727 = 9451 > 9273$) and non-effective source constant
  $c_m = \log((27/8) B_m C^{1/\beta})$. $\blacksquare$

## 4. What the proof does not give

1. The threshold $h_0$ of `L13533` clause (c) comes from the
   finite-place rational Subspace theorem and is not effective; hence
   $h_1$, $C$, and $c_m$ are not effective.
2. The argument bounds visit counts and growth rates without ruling out
   divergent orbits or nontrivial cycles.
3. Because `L13533` relies on two-group Cauchy-Schwarz projections whose
   infinite-order floor is $S_\infty(p) = H_2(p)/2$, its idealized
   flat-difference ceiling sits below $\eta = 0.0777$ across all
   horizons $L > 1$. Reaching exponents much larger than $727/10000$
   requires an input beyond this architecture.
