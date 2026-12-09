---
name: theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_proof
desc: |
  Complete proof of L13725: exact affine-line parameterization of
  unconstrained W-hop anchor chains, two-way place-3 Subspace descent on
  T = {2, 3} with L13499 feedback closure for wild-prime W-hop returns, and
  backward-endpoint toll cancellation plus minimum-height window splitting
  for two-sided H1 rigidity.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_proof

[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|..]]

***

## Setup

Let $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on $\mathbb{Z}_{\ge 1}$,
and put $\alpha := \log_2 3 = 1.584962500721...$. Every anchor $c$ starts a
maximal odd run of depth $d = v_2(x_c + 1) \ge 1$ and odd bank
$m = (x_c + 1)/2^d \ge 1$, obeying the consecutive-anchor hop law

$$
2^{g + d'} m' = 3^d m + 2^g - 1, \qquad g = v_2(3^d m - 1) \ge 1. \tag{1}
$$

---

## Proof of (a): affine-line obstruction

Fix $W \ge 1$ and positive integers $(d_0, g_0, \dots, g_{W-1}, d_W)$. Set
$a_i := g_i + d_{i+1}$, $A_i := \sum_{j < i} a_j$ ($A_0 = 0$), and
$A_W := \sum_{i=0}^{W-1} a_i$. Iterating (1) fixes $m_0 \bmod 2^{A_W + 1}$
uniquely to an odd residue $m_0^{\min} \in [1, 2^{A_W + 1})$. Setting
$m_0(t) := m_0^{\min} + 2^{A_W + 1} t$ ($t \in \mathbb{Z}_{\ge 0}$) and
propagating through (1) yields by induction on $i$:

$$
m_i(t) = m_i^{\min} + 3^{d_0 + \dots + d_{i-1}} 2^{A_W + 1 - A_i} t
\qquad (0 \le i \le W).
$$

Since $A_W + 1 - A_i \ge 1$ for every $0 \le i \le W$, each $m_i(t)$ stays
odd; for each $0 \le i < W$,
$A_W + 1 - A_i = g_i + d_{i+1} + \dots + 1 \ge g_i + 1$, so
$3^{d_i} m_i(t) - 1 \equiv 3^{d_i} m_i^{\min} - 1 \pmod{2^{g_i + 1}}$,
preserving $v_2(3^{d_i} m_i(t) - 1) = g_i$ and
$v_2(x_{c_{i+1}}(t) + 1) = d_{i+1}$ identically for all $t \ge 0$. Because these realizations form a rational curve $\mathbb{A}^1_t$, any
algebraic morphism from the moduli of unconstrained fixed-$W$ chains into
a target admitting no nonconstant algebraic morphism from $\mathbb{A}^1$
(in particular, any smooth proper curve of genus $\ge 1$, abelian variety,
Brody-hyperbolic variety, or neat/torsion-free Shimura variety) contracts
$\mathbb{A}^1_t$ to a point.

---

## Proof of (b): wild-prime $W$-hop return finiteness

Write $m := \gcd(m_0, m_W)$ (odd positive integer), so $m_0 = u m$ and
$m_W = v m$. Set $U := \log_2 u \ge 0$, $V := \log_2 v \ge 0$
($U + V \le c_0 d_0$), $a_i := g_i + d_{i+1}$, $A_i := \sum_{j < i} a_j$,
and $D_i := \sum_{j=i}^{W-1} d_j$ ($D_W = 0$, $D_0 = d_0 + D_1$). Iterating
(1) across $0 \le i < W$ yields
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]]'s exact
bridge identity:

$$
m_W \cdot 2^{A_W} = m_0 \cdot 3^{D_0} + \sum_{i=0}^{W-1} (2^{g_i} - 1)\, 2^{A_i} 3^{D_{i+1}}, \tag{2}
$$

which after substituting $m_0 = u m, m_W = v m$ becomes

$$
m\cdot\bigl(v\cdot 2^{A_W} - u\cdot 3^{D_0}\bigr)
= \sum_{i=0}^{W-1} (2^{g_i} - 1)\, 2^{A_i} 3^{D_{i+1}} > 0. \tag{3}
$$

### Step 1: upper bound on $\log_2 m + d_W$

For every $0 \le i < W$,
$A_W - (A_i + g_i) = D_{i+1} + d_W + \sum_{j=i+1}^{W-1} g_j \ge D_{i+1} + d_W$,
and $D_{i+1} \le D_1$, so

$$
\mathrm{RHS}_{(3)} < \sum_{i=0}^{W-1} 2^{A_i + g_i} 3^{D_{i+1}}
\le W \cdot 2^{A_W - d_W} (3/2)^{D_1}. \tag{4}
$$

Split on the gap $v\cdot 2^{A_W} - u\cdot 3^{D_0} > 0$:

- *Case 1 ($v\cdot 2^{A_W} \ge 2 u\cdot 3^{D_0}$):* Then
  $v\cdot 2^{A_W} - u\cdot 3^{D_0} \ge \frac{1}{2} v\cdot 2^{A_W}$, so (4)
  gives $\log_2 m + d_W \le (\alpha - 1) D_1 + \log_2(2 W)$.
- *Case 2 ($u\cdot 3^{D_0} < v\cdot 2^{A_W} < 2 u\cdot 3^{D_0}$):* Then
  $\log_2(v\cdot 2^{A_W}) < \alpha D_0 + U + 1$. For any fixed
  $\varepsilon_1 \in (0, 1/10)$,
  [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2]]
  applied to the nondegenerate integer pair $(v\cdot 2^{A_W}, -u\cdot 3^{D_0})$
  with place set $S = \{\infty, 2, 3\}$ and target subset $T = \{\infty\}$
  (where the coordinate $S$-product is
  $\prod_{w \in S} |v 2^{A_W}|_w |-u 3^{D_0}|_w \le u v$) gives
  $v\cdot 2^{A_W} - u\cdot 3^{D_0} \ge \frac{C_1(\varepsilon_1)}{u v}\cdot (v\cdot 2^{A_W}) (v\cdot 2^{A_W})^{-\varepsilon_1} \ge \frac{C_1(\varepsilon_1)}{u v}\cdot 2^{A_W} (v\cdot 2^{A_W})^{-\varepsilon_1}$
  (and when $u = v = 1$,
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives an
  effective lower bound with zero $\varepsilon_1 D_0$ loss).

Combining both cases yields, for a constant $c_1(W, \varepsilon_1)$,

$$
\log_2 m + d_W \le (\alpha - 1) D_1 + (U + V) + \varepsilon_1(\alpha D_0 + U + 1) + c_1(W, \varepsilon_1). \tag{5}
$$

### Step 2: feedback closure with `L13499(i)`

For $W = 1$, $D_1 = 0$. For $W \ge 2$, applying
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (i)]]
to the $W$ consecutive runs starting at $x_0 = 2^{d_0} m_0 - 1$ gives, for
any fixed $\varepsilon_2 \in (0, 1/10)$,

$$
d_0 + D_1 = D_0 \le (1 + \varepsilon_2)(d_0 + \log_2 m + U) + c_2(W, \varepsilon_2). \tag{6}
$$

Subtracting $d_0$ from (6) and substituting (5) (dropping $d_W \ge 1$) gives

$$
\bigl(1 - (1 + \varepsilon_2)(\alpha - 1 + \varepsilon_1\alpha)\bigr) D_1
\le (1 + \varepsilon_2)\bigl((2 + \varepsilon_1) U + V\bigr) + \bigl(\varepsilon_2 + (1 + \varepsilon_2)\varepsilon_1\alpha\bigr) d_0 + c_3(W, \varepsilon_1, \varepsilon_2).
$$

Put $\eta := \frac{2 - \alpha - c_0}{10} > 0$. In the
$\varepsilon_1, \varepsilon_2 \downarrow 0$ limit, this $2 \times 2$ linear
system yields $D_1 \le \frac{2 U + V}{2 - \alpha}$,
$\log_2 m \le \frac{\alpha U + V}{2 - \alpha}$, and
$\log_2 m_W = \log_2 m + V \le \frac{\alpha U + (3 - \alpha) V}{2 - \alpha} \le \frac{\alpha c_0}{2 - \alpha} d_0$
(since $3 - \alpha = 1.415037... < \alpha$). Choosing
$\varepsilon_1 = \varepsilon_2 = \frac{\eta(2 - \alpha)}{200}$ produces a
threshold $d_{\mathrm{init}}(W, c_0)$ such that for all
$d_0 > d_{\mathrm{init}}(W, c_0)$,

$$
D_1 \le \left(\frac{2 c_0}{2 - \alpha} + \eta\right) d_0, \qquad
\log_2 m_0 \le \left(\frac{2 c_0}{2 - \alpha} + \eta\right) d_0, \qquad
\log_2 m_W \le (\alpha - \alpha\eta)\, d_0, \qquad
d_W \le \frac{2 d_0}{2 - \alpha}. \tag{7}
$$

In particular, $\alpha d_0 - \log_2 m_W \ge \alpha\eta\, d_0 > 0$.

### Step 3: linear height ceiling and bridge vector

From (1), $2^{g_i} < 3^{d_i} m_i$ and $m_{i+1} < 3^{d_i} m_i$, so inductively
$m_i < 3^{D_0 - d_i} m_0$ and $g_i < \alpha D_0 + \log_2 m_0$, whence
$A_W = \sum_{i=0}^{W-1} g_i + D_1 + d_W < W(\alpha D_0 + \log_2 m_0) + D_1 + d_W$.
Define the $(2W + 1)$-tuple

$$
\mathbf{z} := (z_0, z_1, \dots, z_{2W})
:= \bigl(m_W\cdot 2^{A_W},\; P_0,\; N_0,\; \dots,\; P_{W-1},\; N_{W-1}\bigr),
$$

with pure $\{2, 3\}$-units $P_i := 2^{A_i} 3^{D_{i+1}}$ and
$N_i := -2^{A_i + g_i} 3^{D_{i+1}}$ ($0 \le i < W$). Then
$z_0 + \sum_{j=1}^{2W} z_j = m_0\cdot 3^{D_0} > 0$, every $z_j$
($1 \le j \le 2W$) has $v_3(z_j) \le D_1 = D_0 - d_0$, and by (4) and (7),
$\log_2 \|\mathbf{z}\|_\infty \le M_W d_0$ for an explicit constant
$M_W = M_W(W, c_0)$ whenever $d_0 > d_{\mathrm{init}}(W, c_0)$.

### Step 4: two-way place-$3$ hyperplane descent on $T = \{2, 3\}$

Assume $d_0 > d_{\mathrm{init}}(W, c_0)$. We bound $d_0$ by two nested finite
descents using Schlickewei (1977, *Arch. Math.* 29, 267–270) (subsumed by
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002)]])
strictly on $T = \{2, 3\}$ (no wild primes enter $T$).

**Inner descent (pure $\{2, 3\}$-unit $3^{D_0}$-congruences).** Suppose a
nonempty $J \subseteq \{1, \dots, 2W\}$ ($s := |J| \ge 1$) and nonzero
integers $|b_j| \le B$ satisfy $W_{\mathrm{pure}} := \sum_{j \in J} b_j z_j \ne 0$
and $3^{D_0} \mid W_{\mathrm{pure}}$. If $s = 1$, then $v_3(z_j) \le D_1$
forces $3^{d_0} \mid b_j$, so $d_0 \le (\ln B)/\ln 3$. For $s \ge 2$, let
$g_J := \gcd_{j \in J} |z_j|$ (a pure $\{2, 3\}$-unit with $v_3(g_J) \le D_1$)
and $\mathbf{x}_J := (z_j / g_J)_{j \in J} \in \mathbb{Z}^s$ (primitive,
$H(\mathbf{x}_J) \le 2^{M_W d_0}$). Pick $j_1 \in J$, set
$L_b := (b_j)_{j \in J}$, and replace coordinate $e_{j_1}$ by $L_b$ at
$v = 3$ (identity frames at $\infty, 2$). Because $z_{j_1}/g_J$ is a pure
$\{2, 3\}$-unit, $v_3(g_J)$ cancels identically:

$$
\prod_{v \in \{\infty, 2, 3\}} \prod_{i=1}^s |L_{f(v, i)}(\mathbf{x}_J)|_v
= 3^{v_3(z_{j_1}) - v_3(g_J)} \cdot |W_{\mathrm{pure}}/g_J|_3
\le 3^{v_3(z_{j_1}) - D_0} \le 3^{-d_0} \le H(\mathbf{x}_J)^{-\alpha / M_W}.
$$

Schlickewei's $p$-adic Subspace Theorem forces $\mathbf{x}_J$ into finitely
many nonzero hyperplanes $\sum_{j \in J} c_j z_j = 0$ (each with fixed
integer coefficients). Picking $j^* \in J$ with $c_{j^*} \ne 0$, the
eliminated sum $c_{j^*} W_{\mathrm{pure}} - b_{j^*} \sum c_j z_j = c_{j^*} W_{\mathrm{pure}} \ne 0$
is still divisible by $3^{D_0}$ with strictly smaller support of size
$\le s - 1$; finite induction on $s$ bounds $d_0$.

**Outer descent (place-$3$ substitution at $z_0 = m_W 2^{A_W}$).** Suppose
$I \subseteq \{1, \dots, 2W\}$ ($s := |I| \ge 0$) and nonzero integers
$|a_0|, |a_j| \le A$ satisfy $\Sigma_I := a_0 z_0 + \sum_{j \in I} a_j z_j \ne 0$
and $3^{D_0} \mid \Sigma_I$ (top level: $I = \{1, \dots, 2W\}$, $A = 1$,
$\Sigma_I = m_0 3^{D_0}$). If $s = 0$, $3^{D_0} \mid a_0 m_W 2^{A_W}$ gives
$\alpha d_0 \le \log_2 A + \log_2 m_W \le \log_2 A + (\alpha - \alpha\eta) d_0$,
so $d_0 \le (\log_2 A)/(\alpha\eta)$. For $s \ge 1$ ($r := s + 1 \ge 2$), put
$g_I := \gcd(z_0, (z_j)_{j \in I}) = 2^{e_2} 3^{e_3}$ (with $e_3 \le D_1$,
$3^{e_3} \mid m_W$), $\mathbf{x}_I := (z_0/g_I, (z_j/g_I)_{j \in I}) \in \mathbb{Z}^r$
(primitive, $H(\mathbf{x}_I) \le 2^{M_W d_0}$), and replace $e_0$ by
$L_{\mathrm{sum}} = (a_0, (a_j)_{j \in I})$ at $v = 3$ (valid since
$a_0 \ne 0$). Every pure $\{2, 3\}$-unit coordinate contributes $1$, while
$2^{A_W - e_2}$ cancels identically in coordinate $0$:

$$
|z_0 / g_I|_\infty \cdot |z_0 / g_I|_2 \cdot |\Sigma_I / g_I|_3
= (m_W / 3^{e_3}) \cdot |\Sigma_I / g_I|_3
\le m_W \cdot 3^{-(D_0 - e_3)} \le m_W \cdot 3^{-d_0}
\le 2^{-\alpha\eta d_0} \le H(\mathbf{x}_I)^{-\alpha\eta / M_W}.
$$

Schlickewei's Subspace Theorem places $\mathbf{x}_I$ in finitely many
hyperplanes $y_0 z_0 + \sum_{j \in I} y_j z_j = 0$. If $y_0 = 0$, eliminating
some $j^* \in I$ with $y_{j^*} \ne 0$ preserves $a_0 \ne 0$ and reduces $s$
to $\le s - 1$; if $y_0 \ne 0$, eliminating $z_0$ produces a nonvanishing
pure $\{2, 3\}$-unit $3^{D_0}$-congruence handled by the inner descent.
Induction from $s = 2W$ down to $0$ bounds $d_0$ finitely, and then (5), (6),
$u v \le 2^{c_0 d_0}$, and Step 3 bound all $(d_0, g_0, \dots, d_W, m_0, \dots, m_W)$.

---

## Proof of (c): two-sided `H1` absolute-variation rigidity

First note that $a_0 = 2/5$ holds unconditionally on every `H1` orbit:
by [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] Parts
(B) and (E), between consecutive pd anchors $c_r < c_{r+1}$ the clearance
at $e_r = c_r + d_r$ obeys $Q_{c_r} = 3 d_{r+1} - 2 G_r \to \infty$ as
$r \to \infty$, so eventually $3 d_{r+1} > 2 G_r$, i.e.
$G_r / K_r = G_r / (G_r + d_{r+1}) < 3/5 = 1 - 2/5$.

Fix $\varepsilon \in (0, \min(q_0(a_0), f_0(a_0)/\alpha))$ and an arbitrarily
small $\delta_0 > 0$; choose $r_0$ so that $G_i \le (1 - a_0 + \delta_0) K_i$
for all $i \ge r_0$ (below we write $a_0$ and send $\delta_0 \downarrow 0$ at
the end). On any late window $[a, b]$ ($r_0 \le a < b$, $m := b - a \ge 1$),
put $G := \sum_{i=a}^{b-1} G_i$, $F := \sum_{i=a}^{b-1} d_{i+1}$,
$N := G + F = \sum_{i=a}^{b-1} K_i$, and let $O := \sum_{i=a}^{b-1} o_i \ge 0$
be the odd-step count inside stretches. Then $D := \sum_{i=a}^{b-1}(d_i + o_i) = F + d_a - d_b + O$,
$G \le (1 - a_0) N$, and $F \ge a_0 N$.

By [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]], the
composed identity is $2^N m_b = 3^D m_a + E$ where
$E = \sum_{l=0}^{m-1} 3^{\alpha_l} 2^{\beta_l} A_l > 0$ has $m$ positive
summands (giving $m + 1$ total positive summands in $3^D m_a + E$, with
zero vanishing subsums), and the stretch $y$-map yields the sharp
toll bound

$$
\sum_{l=0}^{m-1} \log_2 A_l \le G + (\alpha - 1) O. \tag{8}
$$

Applying [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2]]
to the $(m + 1)$-term nondegenerate integer vector
$(3^D m_a, 3^{\alpha_0} 2^{\beta_0} A_0, \dots, 3^{\alpha_{m-1}} 2^{\beta_{m-1}} A_{m-1})$
with $S = \{\infty, 2, 3\}$ and $T = \{2\}$ gives

$$
N \le \log_2 m_a + \sum_{l=0}^{m-1} \log_2 A_l + \varepsilon\log_2(2^N m_b) + c(m, \varepsilon). \tag{9}
$$

1. *Forward-endpoint bound (charging to $h_a$):* Using
   $\sum \log_2 A_l \le \alpha G$ and $\log_2(2^N m_b) \le \log_2 m_a + \alpha(N + d_a)$
   in (9) yields

   $$
   \bigl(f_0(a_0) - \varepsilon\alpha\bigr) N
   \le (1 + \varepsilon)\log_2 m_a + \varepsilon\alpha d_a + c(m, \varepsilon). \tag{10}
   $$

2. *Backward-endpoint bound (charging to $h_b$):* Positivity
   $3^D m_a < 2^N m_b$ gives $\log_2 m_a < N + \log_2 m_b - \alpha D$.
   Substituting this and (8) into (9) cancels $N$ on both sides and produces
   $-\alpha O + (\alpha - 1) O = -O \le 0$:

   $$
   \alpha(F + d_a - d_b) - G + O < (1 + \varepsilon)\log_2 m_b + \varepsilon N + c(m, \varepsilon).
   $$

   Since $\alpha F - G \ge q_0(a_0) N$ and $O \ge 0$,

   $$
   \bigl(q_0(a_0) - \varepsilon\bigr) N + \alpha d_a
   \le (1 + \varepsilon)\log_2 m_b + \alpha d_b + c(m, \varepsilon). \tag{11}
   $$

3. *Window-minimum splitting:* Given $[r, r + k]$ ($r \ge r_0$), choose
   $t \in \{r, \dots, r + k\}$ with $h_t = \min_{r \le j \le r+k} h_j$. Apply
   (11) to $[r, t]$ and (10) to $[t, r + k]$ (each trivial if degenerate).
   Putting $c^*(k, \varepsilon) := \max_{1 \le m \le k} c(m, \varepsilon)$,
   dividing (11) by $q_0 - \varepsilon$ and (10) by $f_0 - \varepsilon\alpha$,
   and adding gives

   $$
   d_r + \sum_{i=r}^{r+k-1} K_i
   \le A_\varepsilon \log_2 m_t + B_\varepsilon d_t + \left(\frac{1}{q_0 - \varepsilon} + \frac{1}{f_0 - \varepsilon\alpha}\right) c^*(k, \varepsilon),
   $$

   where
   $A_\varepsilon = (1 + \varepsilon)(\frac{1}{q_0 - \varepsilon} + \frac{1}{f_0 - \varepsilon\alpha})$
   and $B_\varepsilon = \frac{\alpha}{q_0 - \varepsilon} + \frac{\varepsilon\alpha}{f_0 - \varepsilon\alpha}$.
   Because $(\alpha - 1) f_0(a_0) < q_0(a_0)$ on $[2/5, 1/\alpha)$ (at
   $a_0 = 2/5$: $0.028676... < 0.033985...$, giving
   $B_0 = 46.6371189427... < 49.8235426128... = A_0$), we have
   $B_\varepsilon \le A_\varepsilon$ for all small $\varepsilon > 0$, hence
   $A_\varepsilon \log_2 m_t + B_\varepsilon d_t \le A_\varepsilon h_t$.
   Dividing by $h_t \to \infty$, letting $r \to \infty$, and then sending
   $\varepsilon, \delta_0 \downarrow 0$ establishes the main inequality.

Finally, each shortcut step changes $h$ by at most $1$ bit, so
$|h_{i+1} - h_i| \le d_i + G_i$ and
$\sum_{i=r}^{r+k-1} |h_{i+1} - h_i| \le N + d_r - d_{r+k} < d_r + N$. Hence
$\sum_{i=r}^{r+k-1} K_i / h_i$,
$\sum_{i=r}^{r+k} d_i / h_i \le (d_r + \sum_{i=r}^{r+k-1} d_{i+1}) / h_t \le (d_r + N) / h_t$,
and $\sum_{i=r}^{r+k-1} |\ln(h_{i+1}/h_i)| \le \sum_{i=r}^{r+k-1} |h_{i+1} - h_i| / h_t \le (d_r + N)/h_t$
all have $\limsup_{r \to \infty} \le C_{\mathrm{rig}}(a_0)$. Dividing by $k$
and letting $k \to \infty$ gives vanishing uniform mean unsigned log-height
variation and upper Banach density zero for both $\{i : K_i \ge \xi h_i\}$
and $\{i : d_i \ge \xi h_i\}$. $\blacksquare$
