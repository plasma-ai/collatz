---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/pair_state
title: "The ordinary diagonal and two actual clocks"
desc: "Native carry equations distinguish cylinder equality from point mergers; quotient and inverse-word repairs leave the source-dependent diagonal forcing open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# The ordinary diagonal and two actual clocks

***

The maps here are $T_{q,c}(x)=(qx+c)/2$ on odd states and $x/2$
otherwise, for $(q,c)=(3,1),(3,-1),(5,1)$. All algebra below
retains the native $q,c$. The proposed positive-three descent is the
[fixed-original sketch](_index.md), which remains open.

## Shared original bits and forced zero tails

Fix $n>0$, $j\ge1$ with $m=n\mathbin{\gg}j>0$. At a cut
$t\ge j$, let $r_t=n\bmod2^t$. The input low-prefix endpoint
$X=T_{q,c}^t(r_t)$ and output low-prefix endpoint
$Y=T_{q,c}^{t-j}(r_t\mathbin{\gg}j)$ have odd counts $O,Q$.
Appending the one original bit $\epsilon$ at position $t$ gives

$$
e=(X+\epsilon)\bmod2,\quad f=(Y+\epsilon)\bmod2,
$$

$$
X'=\frac{q^e(X+\epsilon q^O)+ce}{2},\qquad
Y'=\frac{q^f(Y+\epsilon q^Q)+cf}{2}.             \tag{1}
$$

The affine branches of the already fixed words prove (1). For one
ordinary $n$, eventually $r_t=n$ and $\epsilon=0$ forever. Then
$X,Y$ are the actual orbit states, and neither parity is free.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/recurrence_supplier|literal source-bit account]]
retains the complete coupled fixtures, including both failed lifts of
270271/8445 and the 171 enlarged-palette hits with paused output.
Those finite failures do not prove that no moving-clock supplier exists.

For positive three at matched cuts $t,t-j$, write $\delta=O-Q$.
If $\delta\ge0$, define $\kappa$ by
$X=3^\delta Y+\kappa$; for $\delta<0$ use
$Y=3^{-\delta}X+\kappa$. The state $(0,0)$ is equality as an
affine identity on the full original cylinder. It is sufficient but
not necessary for an actual merger. When $\delta>0$, the actual
diagonal is

$$
\kappa=(1-3^\delta)Y.                          \tag{2}
$$

For $n=9,m=4,j=1$ the states at 12/11 are both 2, with odd
counts 6/5 and $(\delta,\kappa)=(1,-4)$. Thus rejecting the
cylinder origin does not reject (2). The original prices are
$(5,1)>(5,0)$.

For the fixed pair $270271/8445$, $j=5$, the first common input
state with the complete output future is 20 at 250/104. The odd
counts are 149/60, and the preceding states are 40/13. The
collision includes the genuine output step $13\mapsto20$.
The original prices are $(4223,6)>(4223,1)$. At the same clocks
the native signed-three endpoints are 68/1, and the native-five
endpoints are 5488001168742858867249/115571746276. The equality
is about these positive-three ordinary histories, not shared formal
parity choices.

## Exact point-merger equation

For actual clocks $t,s$, let $x=T^t(n)$, $y=T^s(m)$, odd
counts $O,Q$ and deposits $C_x,C_y$. Put $r=n\bmod2^j$.
The exact relation $x=ay+b$ has

$$
a=3^{O-Q}2^{s+j-t},\qquad
b=\frac{3^O r+C_x-3^{O-Q}2^j C_y}{2^t}.         \tag{3}
$$

The actual gate is $(a-1)y+b=0$. A rational root of that equation
must equal the value of this same output orbit. Equivalently define

$$
A=2^t3^Q-2^{s+j}3^O,\qquad
B=2^{s+j}C_x+2^t3^Qr-2^{t+j}C_y.               \tag{4}
$$

Then $An-B=2^{s+t+j}(y-x)$, so the merger is exactly $An=B$.
If $A\ne0$, the candidate source $B/A$ must be the unchanged
original $n$. Choosing it as a new representative is not a construction
for that $n$. If $A=B=0$, the two literal cylinders agree identically;
[[theory/g2_divergence/L9342_late_original_merger/_index|L9342 realizes such a gate late in fixed ordinary histories]].

This is a correct gate, not a hitting theorem. The output value,
original residue, both clocks and odd-count offset are all part of
the state. No bounded carry or finite rational palette follows.

## Two insufficient reductions

The deterministic drift is exactly $\delta=O-Q$. Input density alone
cannot replace $Q$ by half the output clock. Native signed-three
$n=5,m=2$ have limiting odd densities $2/3,1$, so the drift is
$-1/3$, opposite the proposed $2/3-1/2$. At 601/600 the counts
are 401/599. Native five $n=13,m=6$ have cycle densities $3/7,2/5$,
giving drift $1/35$ instead of $3/7-1/2<0$; the counts at those
clocks are 258/239. No control is asserted divergent. For a GE input
the formula is $\delta_t/t=5/7-Q_{t-j}/t+o(1)$; the needed
restriction on the specific output count remains unknown.

Also, for every native map above and nonnegative ordinary $n$,

$$
\left\lfloor\frac{T_{q,c}^t(n)}{q^{O_t}}\right\rfloor
=\left\lfloor\frac n{2^t}\right\rfloor.       \tag{5}
$$

Write $n=2^t a+r$. Its branch gives
$T^t(n)=q^{O_t}a+T^t(r)$, and $0\le T^t(r)<q^{O_t}$.
For the bound, start with 0 at the empty word. In (1), before the
new map step the integer lies in $[0,2q^O)$. An even step stays
below $q^O$; an odd step for the three stated native maps is
nonnegative and strictly below $q^{O+1}$, since $c<q$.
This proves the induction and (5). Thus the quotient companion
$\lfloor T^{7k}(n)/243^k\rfloor$ on a GE prefix is just
$n\mathbin{\gg}7k$, eventually zero. It gives no new fixed paid
output.

## Equal-length inverse words do not give a free branch choice

For a $K$-block GE word with deposits $c_i\in\{287,251\}$,
put $p=243,q=128$ and
$C_w=\sum_i p^{K-1-i}q^i c_i$. If $\ell$ is the last
differing block of $w,v$, the uniquely least three-adic valuation
in the difference is

$$
v_3(C_w-C_v)=2+5(K-1-\ell)<5K.                 \tag{6}
$$

This uses $287-251=36$, of valuation two, and $q$ a unit.
Two integer predecessors of the same endpoint would require
$p^K\mid C_w-C_v$, contrary to (6). Each endpoint has at most
one legal inverse GE word of a specified block length. Following
its known chain merely recovers earlier sources; an additional
integer predecessor is not guaranteed.

Signed three uses deposit difference $-36$; native five uses 100
and $p=3125$. For A and B the positive-three differences are $-2$
and $-128$, of valuation zero. The same last-difference argument
applies. Unequal lengths, arbitrary output words and point mergers
remain outside this result.

## The cylinder-origin obstruction has narrower scope

For $\delta>0$, an aligned transition into $(0,0)$ must come
from $(1,1)$ with input letter 0. A transition into $(1,1)$
from positive $\delta$ also has input letter 0; negative
$\kappa$ stays negative while $\delta\ge1$. These statements
follow directly by distinguishing the two actual parities in (1).
If the initial state is already $(1,1)$, its input prefix has
word $10^{j-1}$: one odd step followed only by even steps and
ending at 1. Solving gives initial residue $(2^j-1)/3$, which
requires even $j\ge2$, so there is already a terminal zero.
This proves a scoped two-zero requirement for arrival through
positive $\delta$ from such a source initialization.

The case of reaching the origin through negative $\delta$ under
a no-$00$ input constraint is not proved here. Finite backwards
state searches do not exhaust that graph. More fundamentally, even
a full no-origin theorem would leave (2), unmatched clocks and
pre-entry histories open. The actual L9342 merger approaches from
$(-1,1)$ and its input does contain $00$.

## Ceiling rewriting retains the unresolved integer intersection

For $U=x+2$ the GE block updates are
$U'=\lceil243U/128\rceil$ on $U\equiv93,41\pmod{128}$,
with added numerators 57 and 21. Writing $\rho=128/243$, an
infinite word of these digits would satisfy in $\mathbb Q_2$

$$
U_0=-\frac1{243}\sum_{i\ge0}a_i\rho^i,
\qquad a_i\in\{21,57\}.                       \tag{7}
$$

The corresponding real tail lies in $[21/115,57/115]$. Its two
first-level intervals are
$[21/115,1079/3105]$ and $[1027/3105,57/115]$, which overlap.
They do not furnish a missing real cylinder. An eventually periodic
digit word gives the same rational geometric sum in the real and
two-adic places. The real sum is positive, so (7) then forces
$U_0<0$, excluding a positive ordinary source in that restricted
case. For nonperiodic words it remains open whether the two-adic
sum can give a positive ordinary $U_0$. The real value and two-adic
value cannot simply be identified. This is a reformulation of the
same fixed-integer restriction, not a nonperiodic exit proof.
