---
name: theory/spine_potential/L13537_guarded_count_horizon_171/_proof
desc: |
  Proof of the claim: the local estimate of L13533 with the block 112
  and the moments of the blocks 8, 14 and 16; the table of rates at
  the horizon 171/100 and its use between its points; a clock of
  10,000 cells; the first failing head; the count; the programs; and
  what the argument uses.
tags: []
sources: []
created: 2026-12-02T04:43:09Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L13537_guarded_count_horizon_171/_proof

[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]].
It is author-recorded. It is the argument of sections 5 to 7 of
[[theory/spine_potential/L13533_joint_projection_half_floor/_proof|the proof page of L13533]]
with other parameters, and two changes: the moments come from three
block lengths, and the thresholds of the clock lie between the points
of the table of rates. The notation is that of L13533.

## Setting

$T$ is the shortcut map, $\alpha=\log_23$, $a_q(n)$ is the number of
odd terms among the first $q$ terms of $n$, and for an odd $x\ge1$,
$y_0=x,y_1,\ldots$ are the odd terms of its orbit. An odd start of $H$
bits is an odd $x$ with $2^{H-1}\le x<2^H$, and

$$
N(H)=\#\{x\text{ odd of }H\text{ bits}:\ y_i\ge2^{\lfloor H/2\rfloor}
\ \text{for every }0\le i<16H\}.
$$

**The theorem.** There is a constant $C$, not effective, with

$$
N(H)\le C\,H^3\,2^{(48223/50000)H}\qquad\text{for every }H\ge1 .
$$

Throughout, $L=\tfrac{171}{100}$, $g_L=2(1-1/L)=\tfrac{142}{171}$,
$\sigma=\tfrac{1777}{50000}$, $e=15/10^6$ and
$\bar\alpha=1.584962500722>\alpha$.

## 1. The rates at the horizon 171/100

**The parameters.** Apply clause (c) of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
with the block length $b=112$, the orders
$2,3,4,5,6,8,10,12,16,24$ (with 1 and $\infty$), the horizon $L$, the
margin $e$, and the menu $\mathcal Z=\mathcal Z_8\cup\mathcal Z_{14}\cup
\mathcal Z_{16}$, where $\mathcal Z_8$ is the menu of 329 tilts of the
certificate of L13533 and $\mathcal Z_{14}=\mathcal Z_{16}$ is the set
of the 61 tilts $i/16$ for odd $3\le i\le55$, the integers 1, 4, 5, 7,
and their inverses. Let $R_L$ be the function of that clause for these
parameters.

**Lemma 1.1 (three block lengths).** For $b'\in\{8,14,16\}$, every
order $k$ and every $z>0$: $F_{k,112}(z)\le F_{k,b'}(z)$.

*Proof.* $b'$ divides 112, and by clause (b) of L13533,
$A_{k,112}\le A_{k,b'}^{\,112/b'}$. Divide the logarithms by
$2k\cdot112$. $\blacksquare$

So, for each finite order $k$ of the list,

$$
S_k(p)\le\tilde S_k(p)=\min\Bigl(\frac{k+1}{2k}H_2(p),\
\min_{b'}\min_{z\in\mathcal Z_{b'}}\bigl[F_{k,b'}(z)-p\log_2z\bigr]\Bigr).
$$

The functions $V_k$, the values of the profiles and $R_L$ do not
decrease when the $S_k$ are replaced by larger functions that are at
most $H_2$. So $R_L\le\tilde R_L$, the function built from the
$\tilde S_k$.

**The table.** The program of the evidence is that of section 5 of the
proof of L13533, with $\tilde S_k$ in the place of $S_k$: the exact
moments $A_{k,b'}$ on the three menus, each rounded up once; 2000
cells of the density; prices in cells of width $1/4000$ up to
$\lceil4000/g_L\rceil$; and on each cell of prices the least concave
function $E_j$ through the values at the points $i/2000$, its largest
value $M_j(i)$ at or to the right of each point, rounded up, and the
charge, rounded down. Its output is a list of integers
$\bar R_0\ge\bar R_1\ge\cdots\ge\bar R_{2000}$ with
$\tilde R_L(i/2000)\le\bar R_i/10^{12}$, held in the evidence.

**Lemma 1.2 (between two points).** For $0\le i<2000$ and
$0\le t\le1$,

$$
R_L\Bigl(\frac{i+t}{2000}\Bigr)\ \le\ \frac{(1-t)\bar R_i+t\,\bar R_{i+1}}{10^{12}} .
$$

*Proof.* Fix a cell of prices $j$. The function $E_j$ is concave and
linear between consecutive points $i/2000$, and it dominates
$\bar\psi_j$ on every cell. So its largest value at or to the right of
a density $p$, call it $M_j(p)$, is concave, does not increase, and is
linear between consecutive points. As in section 5 of the proof of
L13533, for every price $l$ of the cell and every profile of mean at
least $p$, $\sum m_i\psi_l(p_i)\le M_j(p)$. At $p=(i+t)/2000$ this is
$(1-t)M_j(i/2000)+tM_j((i+1)/2000)$, and the program holds upper
bounds of the two values. Subtract the charge of the cell, which is the
same at both points, and take the largest over $j$: the maximum of
functions that are linear in $t$ is at most the same combination of
their maxima at $t=0$ and $t=1$. By Corollary 5.2 of that proof this
bounds $\tilde R_L$, and $R_L\le\tilde R_L$. $\blacksquare$

For a density $p=(i+t)/2000$ put

$$
R^+(p)=\frac{(1-t)\bar R_i+t\,\bar R_{i+1}}{10^{12}}+e .
$$

## 2. The clock and the first failing head

A *head* is an odd integer $x$ of $h$ bits with $H/2<h\le H$; put
$q=\lfloor Lh\rfloor$. Its *cell* is the integer $0\le c<10000$ with
$v_c<h/H\le v_c+\tfrac1{20000}$, where $v_c=\tfrac12+\tfrac c{20000}$.

**The table.** The *tested densities* are the
$p=(i+j/50)/2000$ with $1110\le i<1290$ and $0\le j<50$. The program
gives each cell the least tested density $p_c$ for which (2.1) holds,
and checks:

$$
v_c\bigl(1-L\,R^+(p_c)\bigr)>\sigma, \tag{2.1}
$$

$$
0<f_c<1,\qquad f_c=1-L\bigl(1-\bar\alpha\,p_c\bigr). \tag{2.2}
$$

Put $v_c'=(v_c+\tfrac1{20000})f_c+10^{-8}$ and
$\tau_c^\circ=L\,p_c\,(v_c+\tfrac1{20000})$. A cell is *last* when
$v_c'\le\tfrac12$. For the other cells $v_c'$ lies in a cell $c'<c$.
Define $n_c=1$ and $\tau_c=\tau_c^\circ$ for a last cell, and otherwise
$n_c=1+\max_{d\le c'}n_d$ and
$\tau_c=\tau_c^\circ+\max_{d\le c'}\tau_d$. In exact rationals,

$$
\max_cn_c=25,\qquad\max_c\tau_c=\frac{611350912827}{40000000000}<15.29 . \tag{2.3}
$$

The thresholds run from $63086/100000$ at $v=\tfrac12$ down to
$58634/100000$ at $v=1$. A list of cells $c_1,\ldots,c_k$ is a
*descent* when no $c_j$ with $j<k$ is last and $c_{j+1}\le c_j'$. A
descent has $k\le25$ and $\sum_j\tau^\circ_{c_j}<15.29$.

A head *fails* when $a_q(x)\ge p_cq$ for the threshold of its cell.

**The heads of a start.** Let $x$ be counted by $N(H)$. Define heads
$x_1,x_2,\ldots$: $x_1=x$; if $x_k$ does not fail, then $x_{k+1}$ is
the least odd term of the orbit of $x$ up to the first odd term at or
after the time $q$ of $x_k$. Each head is an odd term $y_p$ of $x$
with $y_i\ge y_p$ for $i<p$.

**Lemma 2.1.** For $H\ge3\cdot10^8$: the cells of the heads
$x_1,\ldots,x_k$ that are reached form a descent; $x_k$ is the odd term
$y_p$ with $p\le\sum_{j<k}\tau^\circ_{c_j}H$; every head has more than
$H/2$ bits; and a head in a last cell fails.

*Proof.* This is Lemma 6.1 of the proof of L13533, word for word, with
$L$ in the place of $5/3$, the cells of width $\tfrac1{20000}$, and
the slack $10^{-8}$. Let $x_k=y_p$ be reached, with $h$ bits and the
cell $c$, and suppose that it does not fail. The odd terms among its
first $q$ terms and the first odd term after them are $y_i$ with
$i\le p+a_q(x_k)\le(\sum_{j\le k}\tau^\circ_{c_j})H<16H$, by (2.3). So
they are at least $2^{\lfloor H/2\rfloor}$. By Lemma 1.1 of
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_proof|the proof page of L13531]],
$T^q(x_k)$ is $x_k3^{a_q}2^{-q}$ times a product that is below 2. The
next head is at most $T^q(x_k)$, so its number of bits $h'$ satisfies

$$
h'<h+(\bar\alpha p_c-1)q+2\le h\,f_c+3\le v_c'H ,
$$

using $q>Lh-1$, $\bar\alpha p_c<1$ and $3\le10^{-8}H$. It is an odd
term $y_{p'}$ with $p'<16H$, so $h'>H/2$. Hence $v_c'>\tfrac12$: the
cell $c$ is not last, and the cell of $x_{k+1}$ is at most $c'$.
$\blacksquare$

**Lemma 2.2.** For $H\ge3\cdot10^8$, some head $x_k$ with $k\le25$
fails. It has $h>H/2$ bits and is the odd term $y_p$ of $x$ with
$p<16H$.

*Proof.* If $x_1,\ldots,x_{25}$ were reached and none failed, $x_{26}$
would be reached, and the cells of the 26 heads would form a descent.
The bound on $p$ is that of Lemma 2.1 and (2.3). $\blacksquare$

## 3. The count

**Proof of the theorem.** Let $H$ be large and $x$ counted by $N(H)$.
By Lemma 2.2 it has a first failing head $w$, of $h>H/2$ bits and in a
cell $c$, which is the odd term $y_p$ of $x$ with $p<16H$, and
$y_i\ge w\ge2^{h-1}$ for $i<p$. By clause (a) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]
with $M=2^{h-1}$, where $16H\le M$ for large $H$, at most
$2+2^{H-h}p$ odd starts of $H$ bits reach $w$ at the clock $p$ above
$M$.

The failing heads of $h$ bits lie in $[0,2^h)$ and have
$a_q(n)\ge p_cq$. By clause (c) of L13533 with the parameters of
section 1, for large $H$ their number is at most
$2^{\,q(R_L(p_c)+e)}\le2^{\,qR^+(p_c)}$, by Lemma 1.2. By (2.1) and
$h>v_cH$, $L\,h\,R^+(p_c)<h-\sigma H$. So there are at most
$2^{h-\sigma H}$ values of $w$ for each $h$. Summing over $p<16H$ and
$h\le H$:

$$
N(H)\le H\cdot16H\cdot2^{h-\sigma H}\bigl(2+16H\,2^{H-h}\bigr)
\le C\,H^{3}\,2^{(1-\sigma)H} ,
$$

and $1-\sigma=48223/50000$. The finitely many $H$ below the threshold
are covered by enlarging $C$; the threshold comes from clause (c) of
L13533 and is not effective. $\blacksquare$

## 4. What was checked by program

The [[theory/spine_potential/L13537_guarded_count_horizon_171/evidence/_index|evidence]]
computes the correlation polynomials of the blocks 8, 14 and 16, by a
Fourier transform with exact rounding that it checks against direct
counts; the moments on the three menus in exact integers; clause (b) of
L13533 between the blocks 8 and 16 at three tilts; the table of rates,
which it compares with the retained file; and the clock, with (2.1) to
(2.3). The bound of the theorem is for large $H$ and is not tested.

## 5. What the argument uses, and what it does not give

**Uses.** Clauses (b) and (c) of L13533, by their statements, and
sections 5 and 6 of its proof for the construction of the table and
for Lemma 2.1. Clause (a) of L13528. Lemma 1.1 of the proof of L13531.

**Does not give.**

- **Nothing near the exponent that is needed.** L13529 asks for an
  exponent below $21/64=0.328125$, and
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) asks only for one below $1/2$]].
  The gain here over L13533 is $0.00094$.
- **No effective constant.** The threshold of clause (c) of L13533 is
  not effective.
- **No bound for one start.** The theorem counts the starts of $H$
  bits; it excludes none.
