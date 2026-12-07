---
name: theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_proof
desc: |
  Proof of L13593: fixed-point centering recurrence giving the unified
  2-adic series identity for expanding two-block pairs, shift past
  finite defects reducing eventually quadratic schedules to T_q(u),
  application of L13592 for irrationality and linear height floors, and
  explicit specialization to L1206, L9960, and L9400.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_proof

[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|..]]

***

This page proves
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]].
Clause (a) is self-contained; clauses (b) and (c) consume
[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]].

## 1. General expanding two-block setup

Let $B_0, B_1 \in \{0, 1\}^+$ be two nonempty shortcut-$T$ parity words
of lengths $L_a = |B_a| \ge 1$ and odd counts $O_a \ge 1$
($a \in \{0, 1\}$), with affine block maps

$$
B_a(x) = \frac{3^{O_a} x + C_a}{2^{L_a}}, \qquad D_a = 3^{O_a} - 2^{L_a} > 0, \qquad r_a = \frac{2^{L_a}}{3^{O_a}} \in (0, 1),
$$

distinct fixed points $x^*_a = -C_a / D_a \in \mathbb{Q}$ satisfying
$x^*_0 \ne x^*_1$, and $K_\Delta = D_1 C_0 - D_0 C_1 = D_0 D_1 (x^*_1 - x^*_0) \ne 0$
with $v_* = v_2(K_\Delta) \ge 0$. For the three canonical pairs:

| Target | $B_0, B_1$ | $(L_0, O_0)$, $(L_1, O_1)$ | $x^*_0, x^*_1$ | $K_\Delta$, $v_*$ |
| --- | --- | --- | --- | --- |
| `L1206` | $(110)^5 10$, $(110)^6 10$ | $(17, 11)$, $(20, 13)$ | $-426983/46075$, $-4301599/545747$ | $34828517376$, $16$ |
| `L9960` | $110$, $101$ | $(3, 2)$, $(3, 2)$ | $-5$, $-7$ | $-2$, $1$ |
| `L9400` | $1110110$, $1101110$ | $(7, 5)$, $(7, 5)$ | $-251/115$, $-287/115$ | $-4140$, $2$ |

## 2. Proof of clause (a): unified fixed-point $2$-adic series identity

Let $c = (a_0, a_1, \dots) \in \{0, 1\}^{\mathbb{N}}$ have infinitely
many ones at $0 \le I_0 < I_1 < \dots$, and let $x(c) \in \mathbb{Z}_2$
be the unique $2$-adic integer whose shortcut-$T$ parity word is
$B_{a_0} B_{a_1} \cdots$. Let $x_i \in \mathbb{Z}_2$ be the state before
block $i$ ($x_0 = x(c)$, $x_{i+1} = B_{a_i}(x_i)$), and set
$z_i = x_i - x^*_0$. Because $D_0 = 3^{O_0} - 2^{L_0}$ is odd,
$x^*_0 \in \mathbb{Z}_{(2)}$, so $z_i \in \mathbb{Z}_2$ for all $i$.

From $B_a(x) - x^*_a = r_a^{-1}(x - x^*_a)$, we obtain
$z_{i+1} = r_{a_i}^{-1} z_i + a_i(r_1^{-1} - 1)(x^*_0 - x^*_1)$,
equivalently

$$
z_i = r_{a_i} z_{i+1} - a_i(1 - r_1)(x^*_0 - x^*_1).
$$

Put $\Pi_i = \prod_{m=0}^{i-1} r_{a_m}$ ($\Pi_0 = 1$). Inducting on
$N \ge 1$ gives

$$
z_0 = \Pi_N z_N - (1 - r_1)(x^*_0 - x^*_1) \sum_{\substack{0 \le i < N \\ a_i = 1}} \Pi_i.
$$

Because $z_N \in \mathbb{Z}_2$ and
$v_2(\Pi_N) = \sum_{m=0}^{N-1} L_{a_m} \ge N \min(L_0, L_1) \to \infty$,
we have $\Pi_N z_N \to 0$ in $\mathbb{Q}_2$. Since among
$\{0, \dots, I_k - 1\}$ exactly $k$ indices have $a_m = 1$ and
$I_k - k$ have $a_m = 0$, we have $\Pi_{I_k} = r_0^{I_k - k} r_1^k$.
Letting $N \to \infty$ in $\mathbb{Q}_2$ establishes

$$
x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) \sum_{k=0}^{\infty} r_0^{I_k - k} r_1^k. \tag{2.1}
$$

## 3. Proof of clauses (b) and (c)

Assume $\phi L_0 > O_0 \log_2 3$ and $\{i \ge 0 : a_i = 1\}$ agrees,
outside a finite set, with $\{f(j) : j \ge j_0\}$ where
$f(j) = A\binom{j}{2} + B j + C_0$ ($A \ge 1$, $B, C_0 \in \mathbb{Z}$).
Because $A \ge 1$, $f(j) \to +\infty$ and $f(j + 1) - f(j) = A j + B$
is strictly positive once $A j + B \ge 1$. Choose $j_1 \ge j_0$
sufficiently large that:

1. $B' = A j_1 + B \ge 1$;
2. $N_0 = f(j_1) \ge 0$ strictly exceeds every index in the finite
   symmetric difference between $\{i \ge 0 : a_i = 1\}$ and
   $\{f(j) : j \ge j_0\}$;
3. $f(j) < f(j_1)$ for all $j_0 \le j < j_1$.

Advancing past the first $N_0$ blocks replaces $x_0$ by an invertible
rational affine image $x' \in \mathbb{Z}_{(2)}$ (so
$x_0 \in \mathbb{Q} \iff x' \in \mathbb{Q}$ and
$\log_2 H(x') = \log_2 H(x_0) + O(1)$) whose shifted block sequence
$c'_t = a_{N_0 + t}$ has ones exactly at

$$
I_k = f(j_1 + k) - f(j_1) = A\binom{k}{2} + B' k \qquad (k \ge 0),
$$

with $0 = I_0 < I_1 < I_2 < \dots$. By (2.1),

$$
x(c') = x^*_0 + \lambda \, T_q(u), \qquad \lambda = -(1 - r_1)(x^*_0 - x^*_1) \in \mathbb{Q}^\times,
$$

with $q = r_0^A = 2^{A L_0}/3^{A O_0} \in (0, 1)$ and
$u = r_0^{B' - 1} r_1 = 2^{(B'-1)L_0 + L_1}/3^{(B'-1)O_0 + O_1}$ (here
the exponents $e = (B' - 1)L_0 + L_1 \ge 1$ and
$f = (B' - 1)O_0 + O_1 \ge 1$ are positive because $B' \ge 1$). Because
$\phi (A L_0) > (A O_0)\log_2 3 \iff \phi L_0 > O_0 \log_2 3$,
`L13592` clause (c) yields $T_q(u) \notin \mathbb{Q}$, hence
$x(c') \notin \mathbb{Q}$ and $x(c) \notin \mathbb{Q}$.

Now let $x_0 \in \mathbb{Q}$ be a reduced odd-denominator rational
following the first $N$ blocks of $c$, with total bit length
$W_N = \sum_{m=0}^{N-1} L_{a_m}$. Then $v_2(x_0 - x(c)) \ge W_N$, so
$v_2(x' - x(c')) = v_2(x_0 - x(c)) - W_{N_0} \ge W_N - W_{N_0}$.
Setting $Y = (x' - x^*_0)/\lambda$, since $v_2(1 - r_1) = 0$ and
$v_2(x^*_0 - x^*_1) = v_*$, we obtain
$v_2(Y - T_q(u)) \ge W_N - W_{N_0} - v_*$. For $W_N > W_{N_0} + v_*$,
$v_2(T_q(u)) = 0$ forces $v_2(Y) = 0$ (so $Y$ has odd denominator) and
$\log_2 H(Y) \le \log_2 H(x_0) + O(1)$. Applying `L13592` clause (b)
with $(A L_0, A O_0)$ (whose ratio is $(A O_0)/(A L_0) = O_0 / L_0$)
yields, for any $p \ge s \ge 1$ with $\Delta(p, s; L_0, O_0) > 0$,

$$
\log_2 H(x_0) \ge \left(1 - \frac{p^2 + s^2}{p^2 + 2ps} \frac{O_0 \log_2 3}{L_0}\right) W_N - O(\sqrt{W_N}),
$$

with $W_N \le W_{N_0} + v_*$ absorbed into $-O(\sqrt{W_N})$. This
proves clause (b).

For clause (c), swapping $B_0$ and $B_1$ gives the identical result
when $\{i \ge 0 : a_i = 0\}$ is eventually quadratic and
$\phi L_1 > O_1 \log_2 3$. In all three canonical targets, $L_a > O_a$
holds for both $a \in \{0, 1\}$, so $(p, s) = (2, 1)$ (ratio
$(p^2 + s^2)/(p^2 + 2 p s) = 5/8$) applies in both directions, giving
height-floor slopes $1 - \frac{5}{8}(O_a \log_2 3)/L_a$:

- `L1206` ($B_0$: $L_0 = 17, O_0 = 11$): $0.359022... > 0.359$;
- `L1206` ($B_1$: $L_1 = 20, O_1 = 13$): $0.356108... > 0.356$;
- `L9960` ($L_0 = L_1 = 3, O_0 = O_1 = 2$): $0.339598... > 0.339$;
- `L9400` ($L_0 = L_1 = 7, O_0 = O_1 = 5$): $0.292427... > 0.292$.
$\blacksquare$
