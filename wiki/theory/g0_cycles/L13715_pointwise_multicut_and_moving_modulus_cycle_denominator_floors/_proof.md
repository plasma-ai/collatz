---
name: theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_proof
desc: |
  Proof of L13715: normalized block-state recurrence and multi-cut divisibility
  for equal-weight block tapes, prefix-split binomial tail for moving-modulus
  divisors of Delta, and inductive torus-translate elimination via Cauchy-Binet
  box elimination, Evertse-Schlickewei (2002) Thm 3.1, ESS (2002) Thm 1.1, and L328.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_proof

[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|..]]

***

## Proof of Clause (a): Pointwise multi-cut equal-weight block floor

Let $B_0, B_1, \dots, B_{h - 1}$ be the periodic sequence of shortcut blocks
of common length $l$ and weight $j$, with $1 < P = 3^j < Q = 2^l$, least block
period $h \ge 2$, and $b \ge 2$ distinct blocks. Distinct equal-weight blocks
have distinct numerators $\rho(B)$ because $-\rho(B) P^{-1} \bmod Q$ recovers
all $l$ parity bits of $B$.

Let $x_0, x_1, \dots, x_{h - 1}$ be the periodic rational values at the block
boundaries, satisfying $Q x_{i + 1} = P x_i + \rho(B_i)$. Define the
normalized states and integer digits

$$
z_i := \frac{(Q - P) x_i - c}{g}, \qquad
d_i := \frac{\rho(B_i) - c}{g} \in \{0, 1, \dots, W\}.
$$

Then $Q z_{i + 1} = P z_i + (Q - P) d_i$. Closing the $h$-cycle and cancelling
$Q - P > 0$ gives

$$
z_i = \frac{1}{F_h} \sum_{t = 0}^{h - 1} P^{h - 1 - t} Q^t d_{i + t},
\qquad F_h := \frac{Q^h - P^h}{Q - P},
$$

with $\gcd(F_h, 6) = 1$. Because $b \ge 2$, the sequence $(d_i)$ is
nonconstant, so $0 < z_i < W$ strictly for every $i$. Since the denominator of
$x_i$ is $q(w)$ (coprime to $6$), the reduced denominator $v_i$ of $z_i$ is
coprime to $6$ and divides $g_* q(w)$. From $Q z_{i + 1} = P z_i + (Q - P) d_i$
with $\gcd(P Q, v_i) = 1$, all $z_i = n_i / v$ share a single reduced
denominator $v \mid g_* q(w)$ with $0 < n_i < W v$.

- *Run-length cut:* A cyclic run of $L$ zeros starting at $i$ satisfies
  $Q^L z_{i + L} = P^L z_i$, so $Q^L \mid P^L n_i$, hence $Q^L \mid n_i$ and
  $W v > n_i \ge Q^L$. A cyclic run of $L$ values $W$ similarly gives
  $Q^L \mid (W v - n_i)$ and $W v > Q^L$.
- *Pigeonhole multi-cut:* Put $s := \lfloor \log_b(h - 1) \rfloor$. Since
  $b^s < h$, by the pigeonhole principle two distinct block boundaries
  $i \ne j$ share their next $s$ blocks. Because $h$ is the least block period,
  $z_i \ne z_j$, so $n_i \ne n_j$. Subtracting the $s$-block recurrences gives
  $Q^s (n_{i + s} - n_{j + s}) = P^s (n_i - n_j)$, forcing
  $Q^s \mid (n_i - n_j)$ and hence $W v > |n_i - n_j| \ge Q^s$.

Combining with $v \le g_* q(w)$ yields
$q(w)\, g_*\, W > Q^{\max\{L,\, \lfloor \log_b(h - 1) \rfloor\}}$.

For **(a1)**, if the tape uses **exactly two distinct blocks** ($b = 2$)
differing by a single adjacent swap `01 <-> 10`, then
$|\rho(B_1) - \rho(B_2)| = 2^u 3^v$, so $g = 2^u 3^v$, $g_* = 1$, and
$W = (\max \rho - \min \rho) / g = 1$, forcing $q(w) > Q = 2^l$. (With
$b \ge 3$ distinct blocks, an adjacent swap between two blocks forces only
$g_* = 1$ while $W > 1$ must be retained; e.g. the period-$24$ tape
`10001100 | 10001010 | 00011001` has $l = 8$, numerators $89, 121, 248$,
$g_* = 1, W = 159$, and $q(w) = 169 < 256$, while $q(w) W = 26871 > 256$.)
For **(a2)**, if every block has the form $A V B$ with $|V| = s \ge 2$ and
weight $k \in [1, s - 1]$, then $2^{|A|} 3^{\mathrm{wt}(B)}$ divides $g$, so
$g_* W \le \max \rho(V) - \min \rho(V) \le (2^{s - k} - 1)(3^k - 2^k)$.
Checking cases directly:

- for $k = s - 1$: $3^{s - 1} - 2^{s - 1} < 3^{s - 1}$;
- for $k = s - 2$: $3(3^{s - 2} - 2^{s - 2}) < 3^{s - 1}$;
- for $k \le s - 3$: $2^{s - k} 3^k = 3^{s - 1} \cdot 3 \cdot (2/3)^{s - k} \le \frac{8}{9} 3^{s - 1} < 3^{s - 1}$.

Thus $g_* W < 3^{s - 1}$ in all cases, forcing $q(w) > 2^l / 3^{s - 1}$.

## Proof of Clause (b): Moving-modulus almost-all denominator floor

Fix $n, K$ with $n/3 \le K \le 2 n / 3$ and $\Delta = 2^n - 3^K > 0$, a
divisor $d > 1$ of $\Delta$, and a residue $b \bmod d$. Put
$\ell := \min(\lfloor \log_3 d \rfloor, \lfloor n / 8 \rfloor)$.

Split $w = U V$ with $|U| = \ell$ and $|V| = n - \ell$, and condition on $V$
(which fixes the weight $j = K - \mathrm{wt}(V) \in [0, \ell]$ of $U$). The
congruence

$$
\rho(U V) = 3^{K - j} \rho(U) + 2^\ell \rho(V) \equiv b \pmod d
$$

uniquely pins $\rho(U) \bmod d$ because $\gcd(d, 6) = 1$. Since
$0 \le \rho(U) \le 2^{\ell - j}(3^j - 2^j) < 3^\ell \le d$, this determines
the exact integer $\rho(U)$. Together with $j$, the integer $\rho(U)$ uniquely
recovers $U$ via $-3^{-j} \rho(U) \bmod 2^\ell$. Hence at most
$\sum_{j = 0}^\ell \binom{n - \ell}{K - j}$ words of length $n$ and weight $K$
satisfy $\rho(w) \equiv b \pmod d$.

For $n/3 \le K \le 2n/3$ and $\ell \le n/8$, each of the $\ell$ factors in
$\binom{n - \ell}{K - j} / \binom{n}{K}$ is at most
$\frac{2n / 3}{n - \ell + 1} < \frac{2/3}{7/8} = \frac{16}{21}$, giving

$$
\Pr\bigl(\rho(w) \equiv b \pmod d\bigr)
\le \frac{\sum_{j = 0}^\ell \binom{n - \ell}{K - j}}{\binom{n}{K}}
\le (\ell + 1)\left(\frac{16}{21}\right)^\ell.
$$

If $\log_2 q(w) < \log_2 \Delta - \varepsilon n$, then
$d := \gcd(\Delta, \rho(w)) > 2^{\varepsilon n}$ divides $\Delta$ and
$\rho(w) \equiv 0 \pmod d$. Since $\Delta < 2^n$ has $\tau(\Delta) = 2^{o(n)}$
divisors, summing the bound over all divisors $d > 2^{\varepsilon n}$ of
$\Delta$ gives total probability $\le 2^{o(n)} (n + 1)(16/21)^{\Omega_\varepsilon(n)} = \exp(-\Omega_\varepsilon(n))$
for all $n \ge n_0(\varepsilon)$ (and imprimitive words are exponentially rare
in $[n/3, 2n/3]$).

## Proof of Clause (c): Explicit global exception count for fixed-$r$ motif runs

Lengths $n \le N_*$ contribute at most $N_*^2$ coprime cells $(n, K)$. For
$n > N_*$, [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
bounds $\log_2 \Delta \ge n - O(\log n)$, guaranteeing $g > 2^{e n}$ and
excluding $q \mid D_0$ (cutting within $b$ bits of the cycle minimum
$x_* \le 240 n^{15}$ and iterating the run-length bound
$l_i \le L_i + \log_2[2^{b + 10}(2 + A) q n^{15}]$ over at most $r + 1$ runs
contradicts $n > N_*$).

For each of the $\sum_{i = 1}^r |\mathcal{D}|^i$ ordered motif lists of length
at most $r$, embed the cycle equation into $D = r + 1$ positive $\{2, 3\}$-unit
torus coordinates $U = 2^n 3^{-K}$ and $V_i = 2^{a_i} 3^{-b_i}$, with
$f = U - 1$ and $h = \sum_i D_0(\beta_{i - 1} - \beta_i) V_i = D_0 f(x_0 - \beta_{\mathrm{last}})$,
both divisible by $g$ outside $S = \{\infty, 2, 3\}$.

We prove by induction on $d \ge 0$ that any $d$-dimensional torus translate
(with chart and inverse-chart entries bounded by $R$) contains at most
$J(d, R)$ exceptional coprime cells $(n, K)$ with $n > N_*$.

- *Base case ($d = 0$ or $U$ constant):* Fixing $U = 2^n 3^{-K}$ fixes $(n, K)$
  uniquely, giving at most $1 = J(0, R)$ cell.
- *Inductive step ($d \ge 1$):* Discard lengths $n \le N$ (at most $N^2$ cells)
  and let $n_0 > N$ be the smallest remaining exceptional length on the node.
  Passing to unimodular free coordinates with $U = C_0 Y_1^a$ and absorbing
  quotients of $v_2(C_0), v_3(C_0)$ by $a$ yields $f = C_1 X_1^a - 1$
  ($v_2(C_1), v_3(C_1) \in [0, a)$) and a cleared polynomial $h$, both of
  degree $\le B$, with local log coefficient norms $\le B$ (for $f$) and
  $\le B n_0$ (for $h$), and free-coordinate local log norms $\le B n$.
  Because $\gcd(n, K) = 1$, $f$ is irreducible over $\mathbb{Q}$, and
  $f \mid h$ would force $q \mid D_0$ (already excluded above $N_*$); hence
  $\gcd(f, h) = 1$ in $\mathbb{Q}[X_1, \dots, X_d]$.

  With $P_{\le r}$ denoting polynomials in $\mathbb{Q}[X_1, \dots, X_d]$ of
  total degree $\le r$ and $S(i) := \binom{m - i + d}{d}$, consider the
  bounded-degree span $V_m := f P_{\le m - a} + h P_{\le m - b'} \subset P_{\le m}$.
  Because $f, h$ are coprime in the UFD $\mathbb{Q}[X_1, \dots, X_d]$, the
  kernel of $(p_1, p_2) \mapsto f p_1 + h p_2$ on
  $P_{\le m - a} \times P_{\le m - b'}$ is precisely
  $\{(-h q, f q) : q \in P_{\le m - a - b'}\}$. Taking all $f$-multiples first
  therefore gives a basis of $V_m$ of exact dimension
  $M = S(a) + S(b') - S(a + b') \ge k / 2$, codimension
  $u = k - M \le k d^2 B^2 / [m(m - 1)]$, and $v = M - S(a) \le k d B / m$
  $h$-columns.

  1. *Intermediate regime $n_0 \le n \le C n_0$ (Cauchy–Binet box elimination):*
     Cover $[n_0, C n_0]$ by at most $2 + \lceil \log_2 C \rceil$ dyadic shells
     $\theta \le n \le 2\theta$, and partition the $2$- and $3$-exponents of
     each free coordinate into intervals of width $\theta / T$ (at most $L$
     boxes total). For any $M$ points in one box with anchor $z$, dividing the
     $M \times M$ evaluation determinant by the $S$-unit product of all $k$
     monomials at $z$ gives a rational divisible outside $S$ by
     $\prod g_i \ge 2^{M e \theta}$. Cauchy–Binet bounds its three-place log
     norm divided by $\theta$ by
     $3(2 u m B + v B + 3 M m / T + M[B + 4\log_2(2 k)] / N) < M e$, forcing
     every $M \times M$ determinant to vanish and placing the entire box on
     one nonzero degree-$\le m$ polynomial.
  2. *Large regime $n > C n_0$ (Evertse–Schlickewei 2002 Thm 3.1):* Let $A_0$
     be the $M \times k$ basis coefficient matrix. At each $v \in S$, order
     the $k$ monomials by decreasing local norm (at most $(k!)^3$ total
     orderings), pick greedy pivot columns $I_v$, and form the full-rank
     rational frame $A_{0, I_v}^{-1}$ (entry/determinant heights $\le 2^{W n_0}$,
     row heights $\le 2^{2 W n_0}$). Scaling the evaluation vector to primitive
     $Z \in \mathbb{Z}^M$ gives
     $\log_2 H_2(Z) \in [n/a - 3 B, 10(B + 1)(m + 1) n]$, hence
     $H_2(Z) > \max(M^{4 M / \delta}, 2^{2 W n_0})$, and the determinant-divided
     form product satisfies
     $\log_2 \prod_{v \in S} \bigl(\prod_{i = 1}^M |L_i^{(v)}(Z)|_v / |\det(L_1^{(v)}, \dots, L_M^{(v)})|_v\bigr) \le -M e n + 3 u m B n + 6 M W n_0 < -\delta \log_2 H_2(Z)$.
     Dividing by the product of local vector norms
     $\prod_{v \in S} N_{\mathbb{Q}, v}(Z)^M = H_2(Z)^M$ (since $Z \in \mathbb{Z}^M$
     is primitive, $N_{\mathbb{Q}, \infty}(Z) = \|Z\|_2 = H_2(Z)$ and
     $N_{\mathbb{Q}, 2}(Z) = N_{\mathbb{Q}, 3}(Z) = 1$) yields the exact
     normalized product inequality
     $\prod_{v \in S} \prod_{i = 1}^M (|L_i^{(v)}(Z)|_v / N_{\mathbb{Q}, v}(Z)) \le \Delta H_2(Z)^{-M - \delta}$
     with $\Delta = \prod_{v \in S} |\det(L_1^{(v)}, \dots, L_M^{(v)})|_v$.
     Applying
     [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002) Theorem 3.1]]
     places all remaining solutions in at most $G$ proper $\mathbb{Q}$-subspaces,
     each giving a nonzero degree-$\le m$ polynomial.

  For each of the at most $L + G$ polynomials, pass to a minimal vanishing
  support (at most $2^k$ choices) and divide by one monomial; the monomial
  ratios lie in a multiplicative subgroup of rank at most $2 d$. Applying
  [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse–Schlickewei–Schmidt (2002) Theorem 1.1]]
  gives fewer than $2^{(4 d + 4)(6 k)^{3 k}}$ nondegenerate solutions, each
  fixing a nonzero character of sup norm $\le m$ and (by positivity of torus
  coordinates) uniquely fixing its primitive character to define one connected
  translate of dimension $d - 1$. Completing the primitive row via Bézout
  operations keeps the new chart entries bounded by $R'$, closing the
  induction and proving Clause (c).
