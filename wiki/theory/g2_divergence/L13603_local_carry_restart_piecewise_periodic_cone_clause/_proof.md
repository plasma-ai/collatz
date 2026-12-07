---
name: theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_proof
desc: |
  Proof of L13603: Local Carry-Restart shift with automatic cone
  preservation via L13602(a),(c), and exact induction for general and
  critical-boundary piecewise-periodic s-block height floors.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_proof

[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|..]]

***

Keep $q = 2/3$, $\alpha = \log_2 3$, $\delta = \alpha - 1$, the certified
rational brackets $\alpha_- = 1054/665 < \alpha < 485/306 = \alpha_+$
and $\delta_- = 389/665 < \delta < 179/306 = \delta_+$, and the
parameters $0 < w \le 1/10$, $d, d', M \ge 100$ with $M \le 5 d' \le w d$,
$\beta = w d \le d/10$, $P = d M \ge 500{,}000$, and
$B' = \beta + 2 + \log_2(M + 1)$ (so $B'/P < 11/10000$).

Let $(Z, S)$ be any cone-clause candidate without height. Remove all
terms of weight $\ge P$ from $S$, and number the remaining columns
$1, \dots, R$ ($R \le M + 1$) with first exponents $l_1 < \dots < l_R$,
$A_i = d l_i$ ($A_0 = 0$), least weights $W_i = A_i + d' u_{\min}(i)$,
partial sums $\Sigma_i$ ($\Sigma_0 = Z$), and positive integer carries
$H_0 = Z / 2^{W_1}$ and $H_i = 3^{A_i} \Sigma_i / 2^{W_{i+1}}$
($1 \le i < R$) given by
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602(a)]].

## Proof of (a) (Local Carry-Restart)

Suppose columns $i_0, \dots, i_1$ ($1 \le i_0 \le i_1 \le R$) form
$r \ge 5$ shifted copies of a nonempty block $\mathcal{B}$ as in
`L13602(c)` (with the last copy nonempty). Set
$W_{\mathrm{after}} := W_{i_1 + 1}$ if $i_1 < R$ and
$W_{\mathrm{after}} := P$ if $i_1 = R$, and set
$\Delta := W_{\mathrm{after}} - W_{i_0} \ge 1$.

By `L13602(a)`, $H_{i_0 - 1} = 3^{A_{i_0 - 1}} \Sigma_{i_0 - 1} / 2^{W_{i_0}}$
is a positive integer (with $A_0 = 0$ and $\Sigma_0 = Z$ when
$i_0 = 1$), so

$$\widetilde{Z} := 3^{A_{i_0} - A_{i_0 - 1}} H_{i_0 - 1} = \frac{3^{A_{i_0}} \Sigma_{i_0 - 1}}{2^{W_{i_0}}} \in \mathbb{Z}_{\ge 1}.$$

Since every term after column $i_1$ has weight $\ge W_{\mathrm{after}}$
and $Z + S(q^d, 2^{d'}) \in 2^P \mathbb{Z}_{(2)}$ with
$W_{\mathrm{after}} \le P$, the partial sum
$\Sigma_{i_1} = \Sigma_{i_0 - 1} + (\text{columns } i_0 \dots i_1)$
belongs to $2^{W_{\mathrm{after}}} \mathbb{Z}_{(2)}$. Multiplying by
$3^{A_{i_0}} / 2^{W_{i_0}}$ yields

$$\widetilde{Z} + \widetilde{S}(q^d, 2^{d'}) = \frac{3^{A_{i_0}}}{2^{W_{i_0}}} \Sigma_{i_1} \in 2^{W_{\mathrm{after}} - W_{i_0}} \mathbb{Z}_{(2)} = 2^{\Delta} \mathbb{Z}_{(2)},$$

where $\widetilde{S}$ shifts every term $(l, u)$ of columns
$i_0, \dots, i_1$ to $(l', u') = (l - l_{i_0}, u - u_{\min}(i_0)) \ge (0, 0)$
without changing any coefficient $c_i \in (0, 2^\beta]$. In particular:

- all shifted first exponents lie in $[0, M]$ and are nondecreasing,
  and all shifted second exponents are strictly increasing;
- the minimum first and second exponents of the shifted first block are
  $a' = 0$ and $u' = 0$, so $A' = s' = 0$;
- every term kept in columns $i_0, \dots, i_1$ had weight
  $< W_{\mathrm{after}}$, so its shifted weight satisfies
  $d l' + d' u' < \Delta$, and in particular every term of copy
  $r - 1$ has first exponent $l' < \Delta / d$.

**Automatic cone preservation.** Because every column has positive
value $< 2^{\beta + 1} Z$ and $i_0 - 1 \le M$, we have

$$Z \le \Sigma_{i_0 - 1} < i_0 \cdot 2^{\beta + 1} Z \le (M + 1) 2^{\beta + 1} Z < 2^{B'} Z.$$

Writing
$\widetilde{Z} = 3^{A_{i_0}} \Sigma_{i_0 - 1} / 2^{A_{i_0} + d' u_{\min}(i_0)} = 2^{\delta A_{i_0} - d' u_{\min}(i_0)} \Sigma_{i_0 - 1}$
and taking $\log_2$ gives both sides of

$$z + \delta A_{i_0} - d' u_{\min}(i_0) \le \log_2 \widetilde{Z} < z + \delta A_{i_0} - d' u_{\min}(i_0) + B'. \tag{1}$$

Every term $(l, u)$ of columns $i_0, \dots, i_1$ satisfies the original
cone inequality $d' u \le \delta d l + z$. Combining this with the lower
bound of (1) gives

$$d' u' - \delta d l' = (d' u - \delta d l) + \bigl(\delta A_{i_0} - d' u_{\min}(i_0)\bigr) \le z + \delta A_{i_0} - d' u_{\min}(i_0) \le \log_2 \widetilde{Z},$$

so $(\widetilde{Z}, \widetilde{S})$ satisfies the cone condition with
zero loss. Every hypothesis of `L13602(c)` therefore holds for
$(\widetilde{Z}, \widetilde{S})$ at modulus $P' = \Delta$ with
$A' = s' = 0$. Applying `L13602(c)` and the upper bound of (1) yields

$$\Delta \le c_0(r) \log_2 \widetilde{Z} + C_B(r) B' < c_0(r)\bigl(z + \delta A_{i_0} - d' u_{\min}(i_0)\bigr) + \bigl(c_0(r) + C_B(r)\bigr) B'. \tag{2}$$

## Proof of (b) (Piecewise-Periodic $s$-Block Floor)

Suppose columns $1, \dots, R$ partition into $s \ge 1$ consecutive
repeated-block segments $B_1^{r_1}, \dots, B_s^{r_s}$ with
$r_m \ge r_{\min} \ge 5$ for each $m = 1, \dots, s$. For each
$m \in \{1, \dots, s\}$, let piece $m$ start at column $i_0^{(m)}$; set
$W^{(0)} := 0$, $W^{(m)} := W_{i_0^{(m+1)}}$ for $1 \le m < s$, and
$W^{(s)} := P$, and put $\Delta_m := W^{(m)} - W^{(m-1)}$. Notice that
$c_1(r)$, $c_0(r)$, and $C_B(r)$ are decreasing functions of $r \ge 5$, so
each is bounded above by $c_1 := c_1(r_{\min})$,
$c_0 := c_0(r_{\min})$, and $C_B := C_B(r_{\min})$.

For $m = 1$, $Z + (\text{piece } 1) \in 2^{W^{(1)}} \mathbb{Z}_{(2)}$,
and every term of piece $1$ has weight $< W^{(1)}$ (hence first
exponent $< W^{(1)}/d$). Applying `L13602(c)` (arbitrary $A, s \ge 0$)
at modulus $P' = W^{(1)}$ gives

$$W^{(1)} = \Delta_1 \le c_1 z + C_B B'. \tag{3}$$

For each $2 \le m \le s$, clause (a) applied to segment $m$ gives (2)
with modulus $\Delta_m = W^{(m)} - W^{(m-1)}$ and starting column
$i_0 = i_0^{(m)}$, where
$W^{(m-1)} = W_{i_0^{(m)}} = A_{i_0^{(m)}} + d' u_{\min}(i_0^{(m)})$.

**Case (b.1) (general density — arbitrary slope).** Using
$A_{i_0^{(m)}} = W^{(m-1)} - d' u_{\min}(i_0^{(m)})$ and
$1 + \delta = \alpha$,

$$\delta A_{i_0^{(m)}} - d' u_{\min}(i_0^{(m)}) = \delta W^{(m-1)} - \alpha d' u_{\min}(i_0^{(m)}) \le \delta W^{(m-1)} < \delta_+ W^{(m-1)}.$$

Substituting into (2) and adding $W^{(m-1)}$ yields, with
$\lambda := 1 + c_0 \delta_+$,

$$W^{(m)} = W^{(m-1)} + \Delta_m < \lambda W^{(m-1)} + c_0 z + (c_0 + C_B) B' \qquad (2 \le m \le s).$$

Solving this linear recurrence from the base bound (3) gives, for every
$m \ge 1$,

$$W^{(m)} < \lambda^{m-1}(c_1 z + C_B B') + \frac{\lambda^{m-1} - 1}{\lambda - 1}\bigl(c_0 z + (c_0 + C_B) B'\bigr).$$

Setting $m = s$ (where $W^{(s)} = P$) and substituting
$\lambda - 1 = c_0 \delta_+$ yields

$$P < \left(\lambda^{s-1} c_1 + \frac{\lambda^{s-1} - 1}{\delta_+}\right) z + \left(\lambda^{s-1} C_B + \frac{\lambda^{s-1} - 1}{c_0 \delta_+}(c_0 + C_B)\right) B'.$$

Dividing by $P$ and substituting $B'/P < 11/10000$ certifies at $s = 2$:
$z > 0.0300 P$ for $r_{\min} = 5$ and $z > 0.0555 P$ for
$r_{\min} = 17$.

**Case (b.2) (critical/supercritical piece boundaries).** When
$d' u_{\min}(i_0^{(m)}) \ge \delta A_{i_0^{(m)}}$ for every
$2 \le m \le s$, (2) simplifies to
$\Delta_m < c_0 z + (c_0 + C_B) B'$. Summing (3) and these $s - 1$
bounds yields

$$P = W^{(1)} + \sum_{m=2}^s \Delta_m < \bigl(c_1 + (s - 1) c_0\bigr) z + \bigl(C_B + (s - 1)(c_0 + C_B)\bigr) B'.$$

Dividing by $P$ and substituting $B'/P < 11/10000$ certifies at
$r_{\min} = 17$: $z > 0.1176 P$ ($s = 2$), $z > 0.0872 P$ ($s = 3$),
and $z > 0.0690 P$ ($s = 4$).

## Structural necessity of integrality

For rational starts such as periodic `O^K E^G` orbits (see
[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_index|L13604(c)]]),
the carries $H_i$ and the shifted start $\widetilde{Z}$ fail to be
integers, breaking both `L13602(a)` and the shift step of clause (a).
Similarly, $Z \ge 1$ and $c_i > 0$ are required to guarantee
$\Sigma_{i_0 - 1} \ge Z$ in (1) and positivity of $\widetilde{Z}$.
$\square$
