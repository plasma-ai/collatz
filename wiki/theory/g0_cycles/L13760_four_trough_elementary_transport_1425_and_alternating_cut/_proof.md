---
name: theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_proof
desc: |
  Proof of L13760: four-trough a_1-canceling elimination and nonvanishing,
  exact disjunctive certificate reconstruction over 3,920 nodes and 3,187
  leaves yielding uniform 57/40 transport and exact spectral rate
  D_*^(1/16) = 1.424623323407... on arbitrary positive integer orbits, and
  the scoped 62->138->62 alternating pair cut.
tags: []
sources: []
created: 2026-12-10T07:18:42Z
updated: 2026-12-10T07:18:42Z
---

# theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_proof

[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|..]]

***

This proof is completely self-contained and uses no other corpus claims or
external literature results. All exact rational inequalities and decision-tree
reconstructions are verified in [evidence/main.py](evidence/main.py) against
[evidence/transport1425.json](evidence/transport1425.json).

## Setup: Ordinary circuit heads and true troughs

Let $x_0 \ge 1$ be any positive odd integer (no cyclicity or height floor is
assumed). Put $\theta := \log_2 3$, $\beta := \theta - 1$, $s_0 := 9906/6250$,
and $s_1 := 317/200$; certified 2500-bit `flint.arb` arithmetic verifies
$s_0 < \theta < s_1$ (equivalently $2^{9906} < 3^{6250}$ and $3^{200} < 2^{317}$).

At an ordinary circuit head $x_i$ ($x_i \ge 1$ odd), write
$H_i := \log_2(x_i + 1)$, $d_i := v_2(x_i + 1) \ge 1$,
$x_i + 1 = 2^{d_i} u_i$ ($u_i \ge 1$ odd), and $A_i := \log_2 u_i = H_i - d_i$.
Applying $d_i$ odd shortcut steps sends $x_i$ to the peak
$3^{d_i} u_i - 1$, which is even because $u_i$ is odd. Letting
$b_i := v_2(3^{d_i} u_i - 1) \ge 1$, the next ordinary circuit head is
$x_{i + 1} = (3^{d_i} u_i - 1) / 2^{b_i}$. Setting $L_i := b_i + d_{i + 1}$
yields the ordinary-head master identity

$$
3^{d_i} u_i + 2^{b_i} - 1 = 2^{L_i} u_{i + 1}, \qquad
R_i := \frac{2^{L_i} u_{i + 1}}{3^{d_i} u_i}
= 1 + \frac{1 - 2^{-b_i}}{x_{i + 1} + 2^{-b_i}}.
$$

Putting $E_i := R_i - 1$ and $\epsilon_i := \log_2 R_i > 0$, since $b_i \ge 1$
and $x_{i + 1} \ge 1$ we have

$$
\frac{1}{2(x_{i + 1} + 1)} \le E_i < \min\!\left(1, \frac{1}{x_{i + 1}}\right) \le 2 \cdot 2^{-H_{i + 1}},
\qquad
0 < \epsilon_i < 1.
$$

Taking base-$2$ logarithms of the master equation gives
$b_i = H_i + \beta d_i - H_{i + 1} + \epsilon_i$. Because every even step
strictly decreases $x + 1$, $x_{i + 1} + 1 \le (3/2)^{d_i}(x_i + 1)$, so
$H_{i + 1} \le H_i + \beta d_i \le H_i + (s_1 - 1) d_i \le s_1 H_i$ and
$0 \le d_i \le H_i$ hold at every head $x_i \ge 1$.

## Proof of Clause (a): Four-trough $a_1$-canceling elimination and nonvanishing

Consider a true trough $x_i \equiv 3 \pmod 4$, so $r_i := v_2(x_i + 1) \ge 2$
and $x_i + 1 = 2^{r_i} a_i$ ($a_i$ odd). The first $r_i - 1 \ge 1$ rising odd
shortcut steps map $x_i + 1$ to $(3/2)^{r_i - 1}(x_i + 1) = 2 \cdot 3^{r_i - 1} a_i$,
landing at peak $P_i = 2 \cdot 3^{r_i - 1} a_i - 1 \equiv 1 \pmod 4$. Each
subsequent contracting odd-to-odd step $x \mapsto (3 x + 1)/2^e$ ($e \ge 2$)
acts in $y := x + 1$ coordinates as

$$
y \longmapsto \frac{3}{2^e} y + \left(1 - \frac{2}{2^e}\right).
$$

For every $e \ge 2$, $2(1 - 3/2^e) - (1 - 2/2^e) = 1 - 4/2^e \ge 0$, so
$1 - 2/2^e \le 2(1 - 3/2^e)$ while $1 - 2/2^e \ge 1/2$. Telescoping $v_i \ge 1$
consecutive contracting steps of valuations $e_1, \dots, e_{v_i} \ge 2$ (total
drop $S_i := \sum_{k = 1}^{v_i} e_k$) until the next true trough $x_{i + 1}$
yields $x_{i + 1} + 1 = (3^{v_i} / 2^{S_i})(P_i + 1) + E_i$ with total additive
error

$$
E_i = \sum_{k = 1}^{v_i} \left(1 - \frac{2}{2^{e_k}}\right) \prod_{t = k + 1}^{v_i} \frac{3}{2^{e_t}}
\in \left[\frac{1}{2},\; 2\left(1 - \frac{3^{v_i}}{2^{S_i}}\right)\right)
\subset \left[\frac{1}{2},\; 2\right).
$$

Multiplying by $2^{S_i - 1}$ clears all denominators: the $k = 1$ term
$(2^{e_1 - 1} - 1) 3^{v_i - 1}$ is odd, whereas every term with $k \ge 2$ carries
a factor $2^{\sum_{t < k} e_t - 1}$ and is even. Hence $c_i := 2^{S_i - 1} E_i$
is a positive odd integer strictly less than $2^{S_i}$. Putting
$M_i := r_i - 1 + v_i$ and $L_i := S_i + r_{i + 1} - 1$ gives the complete
true-trough equation

$$
3^{M_i} a_i + c_i = 2^{L_i} a_{i + 1}, \qquad
R_i := \frac{2^{L_i} a_{i + 1}}{3^{M_i} a_i} = 1 + \frac{E_i}{x_{i + 1} + 1 - E_i}.
$$

Since $x_{i + 1} \ge 3$ at a true trough and $1/2 \le E_i < 2$, we have
$x_{i + 1} + 1 - E_i > 0$ and

$$
\frac{1}{2(x_{i + 1} + 1)} < R_i - 1 < \frac{2}{x_{i + 1} - 1}.
$$

Now take three consecutive complete true-trough runs $x_0 \to x_1 \to x_2 \to x_3$.
Forming the three-run product

$$
\frac{R_0 R_1}{R_2}
= \frac{2^{L_0} a_1}{3^{M_0} a_0} \cdot \frac{2^{L_1} a_2}{3^{M_1} a_1} \cdot \frac{3^{M_2} a_2}{2^{L_2} a_3}
= \frac{2^{L_0 + L_1 - L_2} a_2^2}{3^{M_0 + M_1 - M_2} a_0 a_3}
$$

cancels the middle cofactor $a_1$ identically. Setting $U := L_0 + L_1 - L_2$
and $V := M_0 + M_1 - M_2$ and clearing common powers of $2$ and $3$ yields the
integer

$$
D := 2^{U_+} 3^{(-V)_+} a_2^2 - 2^{(-U)_+} 3^{V_+} a_0 a_3,
$$

which satisfies $\operatorname{sgn}(D) = \operatorname{sgn}(R_0 R_1 - R_2)$ and
has no $(1 - 2\alpha_1)$ factor at $\alpha_1 = 1/2$. Finally, if
$H_3 \ge H_1 + 4$, then $x_3 + 1 \ge 16(x_1 + 1)$, so
$x_3 - 1 \ge 16 x_1 + 14 > 4(x_1 + 1)$ and therefore
$R_2 - 1 < 2/(x_3 - 1) < 1/(2(x_1 + 1)) < R_0 - 1$. Since $R_1 > 1$, this gives
$R_0 R_1 > R_0 > R_2$, proving $D > 0$.

On the saturated limiting stress point $\alpha = (0, 5/8, 1/40, 0)$ (where pure
two-run determinants hit their continuous floor), normalized coordinates
$H_0 = 1$, $H_{j + 1} = (1 + \beta(1 - \alpha_j)) H_j$,
$M_j = (1 - \alpha_j) H_j$, $L_j = (1 - \alpha_{j + 1}) H_{j + 1}$ give
base-$2$ log denominator strictly below $0.351 H_1$ (verified in
`evidence/main.py`), whereas separated ratios force $H_1 - O(1)$.

## Proof of Clause (b): Certified elementary four-circuit transport

Work on any four consecutive ordinary circuits $x_0 \to x_1 \to x_2 \to x_3 \to x_4$
starting from any odd integer $x_0 \ge 1$. Let $w : [0, 1] \to [1, 1416187/10^6]$
be the piecewise-linear function interpolating the exact rational ordinates
$10^{-6}(1000000, 1147328, 1234043, 1242072, 1297683, 1351582, 1385948, 1385714, 1416187)$
on the $9$-node grid $t = (0, 25, 40, 50, 60, 70, 80, 90, 100)/100$, and put
$P_i := H_i w(d_i / H_i)$. Note $\min w = 1$, $\max w = 1416187/10^6$, and
$t / w(t)$ is monotone on each linear piece so
$\max_{t \in [0, 1]} t / w(t) = 10^6 / 1416187$ (attained at $t = 1$).

Normalize the block by $X := \max(P_0, 20000) \ge 20000$, and write
$h_j := H_j / X$, $r_j := d_j / X$ ($0 \le j \le 4$), and $e := 1/20000$.
Because $P_0 / X \le 1$, $\min w = 1$ gives $h_0 \le P_0 / X \le 1$. By
induction from $0 \le r_j \le h_j$ and $h_{j + 1} \le h_j + (s_1 - 1) r_j \le s_1 h_j < 2 h_j$,
all normalized coordinates satisfy $0 \le r_j \le h_j \le 2^j$ ($0 \le j \le 4$),
and $0 < \epsilon_j / X < 1/X \le e$.

**Step 1. Proved affine disjunctions on every four-circuit block.**
Every genuine four-circuit trajectory satisfies the nine base inequalities
$r_j - h_j \le 0$ ($0 \le j \le 4$) and
$h_{j + 1} - h_j - (s_1 - 1) r_j \le 0$ ($0 \le j \le 3$), plus two families of
disjunctions:

1. *Two-run cross-products ($0 \le i < j < 4$, $j - i \le 2$).* Either
   $h_{j + 1} - h_{i + 1} \le 2 e$, or else $H_{j + 1} - H_{i + 1} > 2$. In the
   latter case $x_{j + 1} + 1 > 4(x_{i + 1} + 1)$, so
   $x_{j + 1} > 4 x_{i + 1} + 3 > 2(x_{i + 1} + 1)$ and hence
   $E_j < 1/x_{j + 1} < 1/(2(x_{i + 1} + 1)) \le E_i$, giving $R_i > R_j$.
   Clearing the common power of $3$ in the ordinary-head equations yields the
   positive integer
   $D_{i j} := u_j (2^{b_i} - 1) 3^{(d_j - d_i)_+} - u_i (2^{b_j} - 1) 3^{(d_i - d_j)_+} = u_j u_{i + 1} 2^{L_i} 3^{(d_j - d_i)_+} - u_i u_{j + 1} 2^{L_j} 3^{(d_i - d_j)_+}$.
   Because $2^{\min(L_i, L_j)} \mid D_{i j}$ and
   $0 < D_{i j} < u_j 2^{b_i} 3^{(d_j - d_i)_+}$, taking $\log_2$ gives
   $\min(b_i + d_{i + 1}, b_j + d_{j + 1}) < H_j - d_j + b_i + \theta(d_j - d_i)_+$.
   Dividing by $X$, using $\theta(r_j - r_i)_+ \le \max(0, s_1(r_j - r_i))$, and
   substituting $b_j / X \ge h_j - h_{j + 1} + (s_0 - 1) r_j$ and
   $b_i / X \le h_i - h_{i + 1} + (s_1 - 1) r_i + e$ in the second branch of
   the minimum, at least one of the five forms
   $h_{j + 1} - h_{i + 1} - 2 e$, $f$, $f - W$, $s$, $s - W$ is nonpositive,
   where $W := s_1(r_j - r_i)$, $f := r_{i + 1} - h_j + r_j$, and
   $s := h_{i + 1} - h_{j + 1} - h_i + s_0 r_j - (s_1 - 1) r_i + r_{j + 1} - e$.

2. *Multi-run signed products (width $m_w \in \{2, 3\}$, start $0 \le i \le 4 - m_w$).*
   Take any integer exponent tuple $z = (z_0, \dots, z_{m_w - 1}) \in \{-2, -1, 0, 1, 2\}^{m_w}$
   with $z_0 \ge 1$, $z_{m_w - 1} \ne 0$, $\min z < 0$, and $\sum |z_j| \le 4$,
   and form the positive rational $Y := \prod_{j = 0}^{m_w - 1} R_{i + j}^{z_j}$.
   If $h_{i + j + 1} \le h_{i + 1} + 6 e$ holds for some $j \ge 1$ with $z_j \ne 0$,
   that height branch holds. Otherwise $H_{i + j + 1} > H + 6$ for every used
   $j \ge 1$, where $H := H_{i + 1}$. Using $\ln(1 + E) \ge E/(1 + E)$ and
   $E_i \in [\frac{1}{2} 2^{-H}, 1)$ gives
   $z_0 \ln R_i \ge \ln(1 + E_i) > \frac{1}{4} 2^{-H}$, while every negative
   exponent satisfies $|z_j| \ln R_{i + j} < |z_j| E_{i + j} \le 2 |z_j| 2^{-H - 6}$;
   since $\sum_{z_j < 0} |z_j| \le 3$, the sum of negative logs is at most
   $6 \cdot 2^{-H - 6} = \frac{3}{32} 2^{-H} < \frac{1}{4} 2^{-H}$, forcing
   $Y > 1$ strictly (even when $x_{i + 1} = 1$). Moreover, since
   $\sum_{z_j > 0} z_j \le 3$ and $E_{i + j} \le 2 \cdot 2^{-H}$ for all used
   indices, $Y - 1 < (1 + E_{\max})^3 - 1 < 7 E_{\max} \le 14 \cdot 2^{-H} < 64 \cdot 2^{-H}$.
   Writing $Y = N_Y / Q_Y$ in any unreduced positive integer representation
   gives $Y - 1 \ge 1/Q_Y$, hence $H < \log_2 Q_Y + 6$ and
   $h_{i + 1} < X^{-1} \log_2 Q_Y + 12 e$.

   In $Y = \prod_{j = 0}^{m_w - 1} \bigl(2^{L_{i + j}} u_{i + j + 1} / (3^{d_{i + j}} u_{i + j})\bigr)^{z_j}$,
   the net denominator exponent of each cofactor $u_{i + j}$ ($0 \le j \le m_w$,
   with $z_{-1} := z_{m_w} := 0$) is $(z_j - z_{j - 1})_+$, the net denominator
   exponent of $3$ is $(\sum_j z_j d_{i + j})_+$, and the net denominator
   exponent of $2$ is $(-\sum_j z_j L_{i + j})_+$. Bounding $\theta$ by $s_1$ on
   positive terms and $s_0$ on negative terms gives an upper bound $e_3$ on
   $X^{-1} \theta \sum_j z_j d_{i + j}$, and substituting
   $L_k = H_k - H_{k + 1} + d_{k + 1} + (\theta - 1) d_k + \epsilon_k$ (using
   the lower bound with $s_0$ when $z_j > 0$ and the upper bound with $s_1$ and
   $+ e$ when $z_j < 0$) gives an upper bound $e_2$ on
   $-X^{-1} \sum_j z_j L_{i + j}$. Exhausting $(s_m, s_l) \in \{0, 1\}^2$ for
   the two positive-part truncations yields four affine branches
   $h_{i + 1} - C - s_m e_3 - s_l e_2 - 12 e \le 0$ (where
   $C := \sum_j (z_j - z_{j - 1})_+ (h_{i + j} - r_{i + j})$), at least one of
   which must hold whenever all height branches fail.

**Step 2. Exact decision-tree certification (`(b1)`).**
The $9$-node grid partitions $[0, 1]$ into $8$ closed bins $[t_a, t_{a + 1}]$
($0 \le a \le 7$). When $d_0 / H_0 \in [t_a, t_{a + 1}]$ and
$d_4 / H_4 \in [t_b, t_{b + 1}]$, the trajectory satisfies the four bin slacks
$t_a h_0 - r_0 \le 0$, $r_0 - t_{a + 1} h_0 \le 0$, $t_b h_4 - r_4 \le 0$, and
$r_4 - t_{b + 1} h_4 \le 0$, and the potentials are exact linear forms
$P_0 / X = (w(t_a)(t_{a + 1} h_0 - r_0) + w(t_{a + 1})(r_0 - t_a h_0)) / (t_{a + 1} - t_a) \le 1$
and similarly for $P_4 / X$.

For each of the $64$ bin pairs $(a, b)$, `evidence/transport1425.json` stores a
finite decision tree. At each internal node, `evidence/main.py` checks that the
disjunction index is valid and that every branch of the reconstructed
disjunction has a child. At each leaf, it verifies nonnegative rational
multipliers $y_j \in 10^{-8} \mathbb{Z}_{\ge 0}$ attached to active proved
inequalities $F_j \le 0$, forms the residual affine form
$G := P_4 / X - \sum_j y_j F_j$, and bounds $G$ above by its constant term plus
$\sum_{k = 0}^4 (\max(0, c_{h_k}) + \max(0, c_{r_k})) \cdot 2^k$ (valid since
$0 \le h_k, r_k \le 2^k$ and $F_j \le 0 \implies P_4 / X \le G$). Exact rational
arithmetic across all $3{,}920$ nodes and $3{,}187$ leaves confirms that the
maximum leaf bound $Q_{a b}$ in every tree is strictly below $(57/40)^4$
(overall maximum $< 4.122946 < 4.123437890625$). Thus
$P_{i + 4} \le Q_{a b} \max(P_i, 20000) < (57/40)^4 \max(P_i, 20000)$ for every
ordinary circuit head $x_i$ ($i \ge 0$).

**Step 3. Exact spectral rate and rational fourth-power Lyapunov weights (`(b2)`).**
Every closed walk on the $8$-vertex weighted directed graph $(Q_{a b})$
decomposes into simple cycles of length at most $8$, so computing maximum walk
products from each vertex $s \in \{0, \dots, 7\}$ for lengths $1 \le \ell \le 8$
finds the exact maximum cycle geometric mean. Exact `Fraction` dynamic
programming establishes that the unique optimal cycle length and product are
$\ell = 4$ on $1 \to 5 \to 6 \to 7 \to 1$ with exact product

$$
D_* = \frac{57574582645565077747524970940200479161623072449957}{2 \cdot 10^{47}},
$$

giving per-circuit spectral rate $D_*^{1/16} = 1.424623323407...$. Initializing
$Y_a^{(0)} := 1$ and iterating
$Y_a^{(s + 1)} := \max\bigl(1, \max_{0 \le b \le 7} Q_{a b}^4 Y_b^{(s)} / D_*\bigr)$
for $7$ steps produces exact rational weights $Y_0, \dots, Y_7 \ge 1$ (any walk
of length $\ge 8$ repeats a vertex, and deleting that cycle divides the
normalized product by at most $1$). Direct exact rational verification confirms
$Q_{a b}^4 Y_b \le D_* Y_a$ for all $64$ pairs $(a, b)$. Setting
$Z_a := Y_a^{1/4} \ge 1$ yields $Z_b P_{i + 4} \le D_*^{1/4} \max(Z_a P_i, 20000 Z_a)$,
and 2500-bit `flint.arb` certifies
$20000 \max_a Z_a = 20000 Z_6 = 20018.770012... < 20018.77002$.

**Step 4. All-distance height envelope (`(b3)`).**
Write $d = 4 t + s$ with $t \ge 0$ and $0 \le s \le 3$. Taking $s$ elementary
steps first gives $H_{i + s} \le s_1^s H_i$, hence
$P_{i + s} \le (\max w) s_1^s H_i$ and
$\max(P_{i + s}, 20000) \le (\max w) s_1^s \max(H_i, 20000)$ (as
$(\max w) s_1^s \ge 1$). Iterating `(b1)` $t$ times (using $\min w = 1$ and
$(57/40)^4 > 1$) yields

$$
H_{i + d} \le P_{i + d} \le (57/40)^{4 t} \max(P_{i + s}, 20000)
\le (\max w) \left(\frac{s_1}{57/40}\right)^s (57/40)^d \max(H_i, 20000).
$$

Since $s_1 / (57/40) > 1$ and $s \le 3$, replacing $s$ by $3$ gives the exact
rational prefactor
$(1416187/10^6) \bigl(\frac{317/200}{57/40}\bigr)^3 = 45112655295431 / 23149125000000 = 1.948784470... < 1.94878448$.

## Proof of Clause (c): Scoped alternating pair cut (`62 -> 138 -> 62`)

Let $x_0 \to x_1 \to x_2$ be three consecutive true troughs satisfying
$H_0 \ge 5 \cdot 10^8$, $1 \le v_0, v_1 \le 199$,
$\alpha_0, \alpha_2 \in [19/160, 3/25]$, and $\alpha_1 \in [99/200, 1/2]$. Put
$q := 69979/50000 = 1.39958$, $u := 1/(5 \cdot 10^8)$,
$G := 1 + (s_1 - 1)(1 - 19/160)$, and
$h := q^2 / (1 + (s_1 - 1)(1 - 99/200))$. Suppose for contradiction that
$H_2 / H_0 \ge q^2$.

From $H_{i + 1} \le (1 + (s_1 - 1)(1 - \alpha_i)) H_i$ we have
$H_1 / H_0 \le G$, $H_2 / H_1 \le 1 + (s_1 - 1)(1 - 99/200)$ (whence
$H_1 / H_0 \ge h$), and $H_2 / H_0 \le s_1^2$. Exact `Fraction` arithmetic in
`evidence/main.py` certifies three strict inequalities:

1. *Separation:* $q^2 - G > 4 u$, so $H_2 - H_1 \ge (q^2 - G) H_0 > 4$. By
   Clause `(a)`'s true-trough error bounds, $R_1 - 1 < 2/(x_2 - 1) < 1/(2(x_1 + 1)) < R_0 - 1$,
   so $R_0 > R_1$ and the two-run determinant
   $D_2 := a_1 c_0 3^{(M_1 - M_0)_+} - a_0 c_1 3^{(M_0 - M_1)_+} = a_1^2 3^{(M_1 - M_0)_+} 2^{L_0} - a_0 a_2 3^{(M_0 - M_1)_+} 2^{L_1}$
   is strictly positive.
2. *Ternary sign:* $1 - 3/25 > (1 - 99/200) G + 199 u$. Since $v_0 \ge 1$,
   $M_0 = r_0 - 1 + v_0 \ge r_0 = (1 - \alpha_0) H_0 \ge (1 - 3/25) H_0$, while
   $M_1 = r_1 - 1 + v_1 < (1 - \alpha_1) H_1 + 199 \le ((1 - 99/200) G + 199 u) H_0$,
   forcing $M_0 > M_1$.
3. *Binary sign:* Using $L_i = \theta M_i + \log_2 a_i - \log_2 a_{i + 1} + \log_2 R_i$
   with $0 < \log_2 R_i < 1$, we have
   $L_0 / H_0 \le s_1(1 - 19/160 + 199 u) + 3/25 - (99/200) h + u$ and
   $L_1 / H_0 \ge s_0 (1 - 1/2) h + (99/200) h - (3/25) s_1^2$. Exact rational
   arithmetic certifies the former is strictly below the latter, so $L_0 < L_1$.

Because $D_2 > 0$, $M_0 > M_1$, and $L_0 < L_1$, we have $2^{L_0} \mid D_2$ and
$D_2 < a_1 c_0 < a_1 2^{S_0}$. Recalling $L_0 = S_0 + r_1 - 1$, canceling
$2^{S_0}$ yields $2^{r_1 - 1} < a_1$, i.e. $r_1 - 1 < \log_2 a_1 = H_1 - r_1$,
so $r_1 < (H_1 + 1)/2$. Substituting this sharpened bound on $r_1$ into the
second peak inequality gives

$$
\frac{H_2}{H_0}
\le \frac{H_1 + (s_1 - 1) r_1}{H_0}
< \frac{H_1}{H_0}\left(1 + \frac{s_1 - 1}{2}\right) + \frac{s_1 - 1}{2} u
\le G\left(1 + \frac{s_1 - 1}{2}\right) + \frac{s_1 - 1}{2} u
< q^2,
$$

whose right-hand side has square root $1.399579987... < 1.39958 = q$, a
contradiction. Therefore $H_2 / H_0 < (1.39958)^2$.
