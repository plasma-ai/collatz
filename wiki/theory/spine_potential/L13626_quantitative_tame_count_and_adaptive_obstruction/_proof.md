---
name: theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_proof
desc: |
  Proof of L13626: exact step-product coupling of L13583 with L13595
  base-invariance for #T_(r,W)(n) = O(2^(0.9273 W)), excess floor
  10000/9273 log_2 N and L528 <=> PF-H2-minus(9273/10000), and zero-import
  inductive strip proof for the greedy adaptive word w^(beta).
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_proof

[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|..]]

***

## Proof of (a) and (b): coupling `L13583` with `L13595`

Let $n \ge 1$ have a divergent shortcut-$T$ orbit $(x_k)_{k \ge 0}$, and
put $\beta_0 := 9273/10000$. By
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 clauses (b) and (d)]],
there exists an absolute constant $C \ge 1$ (not effective) such that

$$\#\{k \ge 0 : x_k \le V\} \le C V^{\beta_0} \quad (\forall\, V \ge 1), \qquad \sum_{k=0}^\infty x_k^{-s} < \infty \quad (\forall\, s > \beta_0).$$

In particular, setting $s = 1 > \beta_0$ gives
$\sum_{p \ge 0} 1/x_p^{\mathrm{odd}} \le \sum_{k=0}^\infty 1/x_k < \infty$
(property `(F)(n)`). Put
$P_\infty := \exp(\frac{1}{3} \sum_{p \ge 0} 1/x_p^{\mathrm{odd}}) < \infty$.
From the exact step product
$x_k = n \cdot 2^{E(k)} \prod_{0 \le t < k,\, x_t \text{ odd}} (1 + 1/(3 x_t))$
and $1 + y \le e^y$, every $k \ge 0$ satisfies

$$x_k \le n P_\infty \cdot 2^{E(k)}. \tag{1}$$

### Clause (a)

For any real $W'$, every $k \in T_{0, W'}(n)$ satisfies $E(k) \le W'$,
so $x_k \le n P_\infty 2^{W'}$ by (1). If $n P_\infty 2^{W'} < 1$, then
$T_{0, W'}(n) = \emptyset$; otherwise
$\# T_{0, W'}(n) \le \#\{k \ge 0 : x_k \le n P_\infty 2^{W'}\} \le C (n P_\infty 2^{W'})^{\beta_0}$.
In both cases,
$\# T_{0, W'}(n) \le C_n 2^{\beta_0 W'}$ with
$C_n := C (n P_\infty)^{\beta_0}$. By the multiplicative base-invariance
of tameness in
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595 clause (a)]],
for every $r \ge 0$ and $W \in \mathbb{R}$,
$N \in T_{r, W}(n) \iff r + N \in T_{0, W'}(n)$ with
$W' = W - r + O(r)\log_2 3$. Therefore

$$\# T_{r, W}(n) \le \# T_{0, W'}(n) \le C_n 2^{\beta_0(W - r + O(r)\log_2 3)} = O_{n, r}\!\left(2^{0.9273\, W}\right).$$

### Clause (b)

By (1), $2^{-s E(k)} \le (n P_\infty)^s x_k^{-s}$, so
$\sum_{k=0}^\infty 2^{-s E(k)} < \infty$ for every $s > \beta_0$. Next,
for any $N \ge 1$, put $M_N := \max_{0 \le k \le N} E(k)$. All $N + 1$
indices $k \in \{0, \dots, N\}$ satisfy
$x_k \le n P_\infty 2^{M_N}$ by (1), with $n P_\infty 2^{M_N} \ge x_0 \ge 1$,
so $N + 1 \le C (n P_\infty 2^{M_N})^{\beta_0}$. Taking base-2 logarithms
gives

$$\max_{0 \le k \le N} E(k) = M_N \ge \frac{1}{\beta_0} \log_2\!\left(\frac{N + 1}{C}\right) - \log_2(n P_\infty) = \frac{10000}{9273} \log_2 N - O_n(1),$$

where `10000/9273 = 1.07839965...`.

Finally, for the equivalence `L528 <=> PF-H2-minus(9273/10000)`:

- `L528 => PF-H2-minus(9273/10000)` is immediate because `L528` asserts
  that no $n \ge 1$ satisfies $\mathrm{Div}(n) \land \mathrm{H2}(n)$.
- Conversely, suppose `PF-H2-minus(9273/10000)` holds, and suppose for
  contradiction that some $n \ge 1$ satisfies
  $\mathrm{Div}(n) \land \mathrm{H2}_V(n)$ for some $V \ge 0$. By
  `L13583` clause (d), $\sum_{k=0}^\infty x_k^{-s} < \infty$ for all
  $s > 9273/10000$, which in particular yields `(F)(n)`. By
  `L13595` clause (a), $\mathrm{Div}(n) \land \mathrm{(F)}(n) \implies \mathrm{NT}(n)$.
  Thus $n$ witnesses $\mathrm{Div}(n) \land \mathrm{H2}_V(n) \land \mathrm{NT}(n) \land (\forall s > 9273/10000,\, \sum_k x_k^{-s} < \infty)$,
  contradicting `PF-H2-minus(9273/10000)`. Hence `L528` holds.

---

## Proof of (c): zero-import adaptive-word obstruction

Fix any real $\beta \in (0, 1)$. Put
$\Delta_1 := \log_2 3 - 2 = -0.41503749\dots$,
$\Delta_2 := 2\log_2 3 - 3 = +0.16992500\dots$, and
$f(j) := \frac{2}{\beta}\log_2(j + 2)$ for $j \ge 0$. Note that
$\Delta_1 + \Delta_2 = 3\log_2 3 - 5 < 0$ (since $3^3 = 27 < 32 = 2^5$)
and $\Delta_1 - \Delta_2 = 1 - \log_2 3 = -0.58496250\dots > -1$.

Recall the greedy `(d, g)`-word $w^{(\beta)} = 1^{d_0} 0 1^{d_1} 0 \dots$
($g_j = 1$ for all $j \ge 0$): starting from $R_0 = 0$, at each block
$j \ge 0$ set $d_j = 2$ if $R_j \le f(j)$ and $d_j = 1$ if $R_j > f(j)$,
and update $R_{j+1} = R_j + \Delta_{d_j}$.

### Step 1: global upper bound and strip trapping

First, induction on $j \ge 0$ from $R_0 = 0 < f(0)$ establishes
$R_j \le f(j) + \Delta_2$ for **all** $j \ge 0$:

- if $R_j \le f(j)$, then $R_{j+1} = R_j + \Delta_2 \le f(j) + \Delta_2 < f(j + 1) + \Delta_2$;
- if $R_j > f(j)$, then $R_{j+1} = R_j + \Delta_1 < R_j \le f(j) + \Delta_2 < f(j + 1) + \Delta_2$.

Put $j_0 := \lceil \frac{2}{\beta \Delta_2 \ln 2} \rceil \ge 1$. For
every $j \ge j_0$, the mean value theorem gives

$$0 < f(j + 1) - f(j) = \frac{2}{\beta \ln 2} \ln\!\left(1 + \frac{1}{j + 2}\right) < \frac{2}{\beta \ln 2 \cdot (j + 2)} < \Delta_2.$$

Because $f(j) = O(\log j) = o(\Delta_2 j)$, $R_j$ cannot stay $\le f(j)$
forever past $j_0$: there is a first index $j_1 \ge j_0$ at which
$R_{j_1} > f(j_1)$. By the global upper bound, we automatically have
$f(j_1) < R_{j_1} \le f(j_1) + \Delta_2$ (including when $j_1 = j_0$).

We now verify by induction on $j \ge j_1$ that

$$f(j) + \Delta_1 - \Delta_2 < R_j \le f(j) + \Delta_2. \tag{2}$$

The base $j = j_1$ holds since $\Delta_1 - \Delta_2 < 0$. Assume (2)
holds at $j \ge j_1$, and use $0 < f(j + 1) - f(j) < \Delta_2$:

- If $R_j \le f(j)$, then $d_j = 2$ and
  $R_{j+1} = R_j + \Delta_2 > f(j) + \Delta_1 = f(j + 1) + \Delta_1 - (f(j + 1) - f(j)) > f(j + 1) + \Delta_1 - \Delta_2$,
  while $R_{j+1} \le f(j) + \Delta_2 < f(j + 1) + \Delta_2$.
- If $R_j > f(j)$, then $d_j = 1$ and
  $R_{j+1} = R_j + \Delta_1 > f(j) + \Delta_1 > f(j + 1) + \Delta_1 - \Delta_2$,
  while $R_{j+1} \le f(j) + \Delta_1 + \Delta_2 < f(j) < f(j + 1) + \Delta_2$
  (using $\Delta_1 + \Delta_2 < 0$).

This proves (2) for all $j \ge j_1$.

### Step 2: `NT`, `H2_1`, and convergent power sum

For any block $j \ge j_1$, let $t_j$ be the start bit index of block
$j$ (of length $d_j + 1 \in \{2, 3\}$). Inside block $j$, the bit-level
excess $H(t) := O(t)\log_2 3 - t$ takes the values $R_j$ (at $t_j$),
$R_j + \log_2 3 - 1 > R_j$ (at $t_j + 1$), and when $d_j = 2$,
$R_j + 2\log_2 3 - 2 > R_j$ (at $t_j + 2$). Thus at every bit $t$ in
block $j$ ($t_j \le t < t_{j+1}$),

$$H(t) \ge R_j > f(j) + \Delta_1 - \Delta_2 > f(j) - 1 = \frac{2}{\beta}\log_2(j + 2) - 1.$$

Consequently:

1. **$NT(w^{(\beta)})$:** $H(t) \to +\infty$ as $t \to \infty$, so every
   tame set $T_{0, W}(w^{(\beta)}) = \{t \ge 1 : H(t) \le W\}$ is finite.
2. **Convergent $\beta$-power sum:** Each block has length
   $d_j + 1 \le 3$, so
   $$\sum_{t \ge t_{j_1}} 2^{-\beta H(t)} \le \sum_{j \ge j_1} 3 \cdot 2^{-\beta(f(j) - 1)} = 3 \cdot 2^\beta \sum_{j \ge j_1} \frac{1}{(j + 2)^2} < \infty.$$
3. **$H2_1(w^{(\beta)})$:** Since $d_j \in \{1, 2\}$ and $g_j = 1$,
   consecutive anchors sit at distance $r_{j+1} - r_j = d_j + 1 \ge 2$.
   For every later anchor $r_i > r_j$,
   $3 a_{r_i} - 2(r_i - r_j) \le 3(2) - 2(2) = 2 < 3 \le 3 a_{r_j}$, so
   every anchor is present-dominated (with clearance at its exit equal to
   $3 a_{r_{j+1}} - 2(1) \le 4$). Finally, if $d_j = 2$ held for all
   $j \ge J$, then $R_j = R_J + (j - J)\Delta_2$ would grow linearly in
   $j$, contradicting $R_j \le f(j) + \Delta_2 = O(\log j)$. Hence
   $d_j = 1$ occurs infinitely often, giving $\mathrm{H2}_1(w^{(\beta)})$.
   $\blacksquare$
