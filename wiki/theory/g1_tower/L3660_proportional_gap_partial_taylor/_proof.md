---
name: theory/g1_tower/L3660_proportional_gap_partial_taylor/_proof
desc: Mixed-minor dominance, complete derivative content and a strict Monge rank certificate.
tags: []
sources: []
created: 2026-10-27T09:13:00Z
updated: 2026-10-27T09:13:00Z
---

# theory/g1_tower/L3660_proportional_gap_partial_taylor/_proof

***

Keep $a>2$ odd and $\eta\in\{1,-1\}$ throughout.
Use $d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$,
$S_i=\sum_{h<i}d_h$, $G_i=\sum_{h<i}g_h$, $R_i=S_i+G_i$.
L3650 gives $y_t(M)=A_tM+B_t$ with
$A_t=2^{10}a^{S_t}2^{-R_t}$ and original compatible bank $\rho$.
Set

$$
\begin{aligned}
k&=\lfloor(r+1)/2\rfloor,\qquad
\theta_r=13k+10\boldsymbol1_{2\mid r},\\
e(i,r)&=G_{i+k}-G_i+S_{i+k+\boldsymbol1_{2\mid r}}-S_i,\\
W_l&=\sum_{i<l}e(i,l-1-i),\qquad
E_J=\sum_{i<n}(R_{i+10j_i}-10),\\
T_l(J_{<l})&=E_{J_{<l}}+W_l+
\sum_{r<l}\theta_rj_{l-1-r},\qquad T_0=0.
\end{aligned} \tag{1}
$$

As in L3652, $2^{E_J}D_J$ has integer coefficients and odd
leading coefficient, for every $n$. Indeed every entry has
coefficient valuation at least $10-R_t$; strict rearrangement in
$R_{i+10j}=R_i+R_{10j}+13ij$ makes the diagonal uniquely largest.
After this clearing, complete primitive division removes only odd
content. In particular the leading coefficient of $P_J$ is odd.

## The least mixed block

Write $x=M-\rho$ and $Y_{ij}=y_{i+10j}(\rho)$.
The coefficient of $x^{n-l}$ in $\det(Y+xA)$ is the sum over
$l$-sets of tail rows $U$ and tail columns $V$ of

$$
\operatorname{sgn}(U,V)\det(A_{U^c,V^c})\det(Y_{U,V}). \tag{2}
$$

For increasing homogeneous row and column sets $I,H$, the clock
identity and strict rearrangement give

$$
v_2\det(A_{I,H})=10|I|-\sum_tR_{i_t+10h_t}. \tag{3}
$$

The ordered-node expansion in L3650 and the Monge comparison in
L3652 give the universal bound

$$
v_2\det(Y_{U,V})\ge
\sum_{t<l}e(u_t,l-1-t)+\sum_{r<l}\theta_rv_{l-1-r}. \tag{4}
$$

This bound does not require a nonzero first middle determinant.
The reverse assignment minimizes its middle cost, the node
alternant has that reverse valuation, and every later packet has
at least the first packet's cost. Cancellation can only increase
the valuation. The comparison holds for arbitrary nonnegative
row and column sets.

Both sums in (4) are coordinatewise nondecreasing. In particular

$$
e(i+1,r)-e(i,r)=k+\boldsymbol1_{2\mid r}+g_{i+k}-g_i\ge0.
$$

The complements of the prefix sets
$U_0=(0,\ldots,l-1)$ and $V_0=(j_0,\ldots,j_{l-1})$
are coordinatewise largest. Thus (3) plus (4) is minimized at
this prefix pair. If a tail row set differs, a complementary
row is smaller than its maximal value, which is at least $l$.
The resulting loss in $\sum R$ contains a unit increment at
index at least $l-1$, and is at least $d_{l-1}+g_{l-1}$.
If only the column set differs, a complementary column has
dropped below a value at least $j_l\ge l$; the loss includes
an increment ending at index at least $10l$, and is larger still.
All changes in (4) have the same nonnegative sign. Consequently
every nonprefix term costs at least

$$
d_{l-1}+g_{l-1}>l/2 \tag{5}
$$

above the prefix tropical floor. This comparison is needed only
for $0<l<n$; the endpoints have one term.

For $20\mid l$, L3652 gives the exact prefix tail value
$W_l+\sum_{r<l}\theta_rj_{l-1-r}+l/2$.
Its internal cancellation costs $l/2$, less than (5), so no
other mixed term can cancel it. Adding $E_J$ cancels the
homogeneous complementary-block cost and leaves

$$
v_2\left(\frac{P_J^{(n-l)}(\rho)}{(n-l)!}\right)
=T_l(J_{<l})+l/2. \tag{6}
$$

Removing the complete odd content has not changed this valuation.
For $l=0$, (6) is the odd leading coefficient; for $l=n$, it
is L3652 itself.

## Complete derivative content and the odd character

Fix $20\mid l$. For windows $J=(s,\ldots,s+l+r-1)$ with
$s,r\ge0$, define the integer polynomial

$$
B_{l,r,s}=P_{l+r,s}^{(r)}/r!,\quad
C_{l,r,s}=\gcd\{\text{all coefficients of }B_{l,r,s}\},\quad
F_{l,r,s}=B_{l,r,s}/C_{l,r,s}.
$$

Its degree is $l$ and its exact value is

$$
V_{l,r,s}=T_l(s,\ldots,s+l-1)+l/2-v_2(C_{l,r,s}). \tag{7}
$$

For any finite generator set choose $K\ge\max V_{l,r,s}$
and align by multiplying each $F$ by $2^{K-V_{l,r,s}}$.
Evaluation at $\rho$, divided by $2^K$ modulo two, is then a
well-defined character on the integer coefficient lattice; it
sends every aligned generator to one. An odd combination $Q$
has exact value $v_2(Q(\rho))=K$.

If the same original positive integer $M$ equals $\rho$, this
value is a nonzero integer and

$$2^K\le |Q(M)|\le M^l\|Q\|_1.$$

A cofinal unbounded $(K-\log_2\|Q\|_1)/l$ would exclude the
tape. That height assertion is not proved here. No root bound
for individual generators is being transferred to combinations.

## A partial cofinal rank certificate

For $20\mid l$, the clock sums yield

$$
T_l(s,\ldots,s+l-1)-T_l(0,\ldots,l-1)
=65ls^2+(299l^2/4+129l/2)s. \tag{8}
$$

Here $R_{t+10s}=R_t+13st+65s^2+131s$ and
$\sum_{r<l}\theta_r=13l^2/4+5l$.
Take $n=20b$, windows $s=0,\ldots,b$, and Taylor degrees
$n,n-20,\ldots,0$. By (6) and (8), the cross difference of
their valuations for strictly increasing $s$ and $l$ is positive.
Strict rearrangement makes the reverse determinant assignment
uniquely least. Its determinant over $\mathbb Q_2$ is nonzero,
so these $b+1$ polynomials are independent over $\mathbb Q$.
Nothing here proves rank $n+1$; the other nineteen residue
classes of tail size are outside (6).

## Controls and limitations

The sign transports by $M\mapsto-M$; all dyadic comparisons
retain arbitrary odd $a>2$. At $a=5$ an orbit bank must also
satisfy $2^dM\equiv\eta\pmod3$. For the actual constant-depth
cycles $(a,\eta,d,g,M)=(3,-1,2,1,1)$ and $(5,1,2,3,1)$,
the value grid has rank one. A size $l+r$ determinant vanishes
at that bank to order at least $l+r-1$, so its $r$th derivative
still vanishes when $l\ge2$. Those clocks do not satisfy this
proof's growing-depth and kernel hypotheses.
All finite tests supplement the argument at author standing;
they do not prove a cofinal height bound or upgrade L3652.
