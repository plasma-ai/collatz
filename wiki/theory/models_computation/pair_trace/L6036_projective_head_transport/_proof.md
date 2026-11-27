---
name: theory/models_computation/pair_trace/L6036_projective_head_transport/_proof
desc: "Exact price recurrences prove projective transport and uniform horizon control; a guarded unit ray disproves finiteness of the resulting corridor."
tags: []
sources: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T15:22:09Z
---

# theory/models_computation/pair_trace/L6036_projective_head_transport/_proof

Write $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ for even $x$.
All original and incoming states below are positive integers.
Put $x_t=T^t(n)$ and $A_t=3^{O_t}/2^t$. Direct substitution gives

\[
 J_t=\frac{x_t+1}{A_t}
 =n+1+\sum_{s<t,\ x_s\ {\rm even}}\frac1{A_s}.
\]

In particular $J_t$ is nondecreasing. Fix $H$ and $R\geq J_H$.
For a head into $x_t$, read backwards, let $z$ be the current integer,
$k$ the clock of the suffix from $z$ to $x_t$, and $\gamma=k/A_t$.
Define

\[
 Y=\frac R\gamma-z,\qquad p=\gamma(z+1),\qquad
 \rho=\frac Yz,\qquad \psi=\frac{Y-1}{z+1}=\frac Rp-1.
\]

At the root $Y=RA_t-x_t\geq1$. An inverse even edge sends

\[
 (z,Y,\gamma,p)\longmapsto
 (2z,2Y,\gamma/2,p-\gamma/2),
\]

whereas a legal inverse odd edge sends

\[
 (z,Y,\gamma,p)\longmapsto
 ((2z-1)/3,(2Y+1)/3,3\gamma/2,p).
\]

The odd edge requires $3\mid2z-1$; its positive predecessor is odd.
These identities preserve $Y\geq1$. On inverse even edges $\rho$
is unchanged and

\[
 \Delta\psi=\frac{z+Y}{(2z+1)(z+1)}>0.
\]

On inverse odd edges $\psi$ is unchanged and

\[
 \Delta\rho=\frac{z+Y}{z(2z-1)}>0.
\]

Thus the maximum of either projective coordinate occurs at the final
source, even when intermediate integer heights are arbitrarily large.

## Appending an actual original suffix

Let the original suffix from $x_t$ to $x_u$ have clock
$\alpha=A_u/A_t$. Appending it to a head changes the clock of every
old suffix from $k$ to $\alpha k$. Hence its relative clock, integer
state and anchor $R/\gamma-z$ are unchanged. The newly added states
are the actual original states, read backwards from $x_u$ to $x_t$.
Their projective coordinates increase towards those at $x_t$.
They cannot exceed the old maximum. Therefore the complete appended
head has exactly the same maximum $\rho$ and $\psi$ as the old head.

This also retains the full guard. If a head $v$ has length $M$,
count $P$, carry $C_v$, and the appended suffix $w$ has length $h$,
count $Q$, carry $C_w$, then

\[
 C_{vw}=3^Q C_v+2^M C_w,\qquad
 2^{M+h}x_u-C_{vw}=3^{P+Q}m.
\]

The endpoint congruence alone is never substituted for this identity.

The corresponding absolute-anchor assertion is false. On original
source 27, take $t=1$, $u=3$, the head from 27, and
$R=J_3=256/9$. The old whole-head maximum of $Y$ is $5/3$;
the new original tail raises it to $2$. The projective maxima remain
unchanged as proved above.

## Gaining heads and change of completion level

The root price is $p=J_t$, and $p$ never increases backwards. At a
final source $m$ with relative clock $\gamma_m>1$,

\[
 \gamma_m(m+1)\leq J_t,\qquad m+1<J_t.
\]

Every earlier price is at least this final price, which exceeds two.
Also $\gamma z$ is unchanged at inverse even edges and decreases by
$\gamma/2$ at inverse odd edges. Its final value $\gamma_m m>1$
therefore gives $\rho=R/(\gamma z)-1<R-1$ everywhere on the head.

Replace $R$ by $R+\Delta$, with $\Delta\geq0$. At any fixed state,

\[
 \psi_{R+\Delta}-\psi_R=\frac\Delta p
 =\frac\Delta R(1+\psi_R),\qquad
 \rho_{R+\Delta}-\rho_R=\frac\Delta{\gamma z}.
\]

These are at most $\Delta(1+C)/R$ on the respective projective
sublevel $\psi_R\leq C$ or $\rho_R\leq C$. On gaining heads the
sharper bounds are $\Delta/2$ and $\Delta$, respectively, with
strict inequalities for $\Delta>0$ and equality zero for $\Delta=0$.
No lower bound on the intermediate relative clock alone is used.

## An infinite legal unit ray inside a small sublevel

Start at $z_0=7$, $\gamma_0=1$, $R=8$. For a unit odd $z_j$ choose
$e_j$ in $\{6,8,10\}$ if $z_j=1\pmod3$, or in $\{5,7,9\}$
if $z_j=2\pmod3$, so that

\[
 z_{j+1}=\frac{2^{e_j}z_j-1}{3}
\]

is a unit. All three numerators are divisible by three. Modulo nine,
successive powers differ by a factor four, so exactly one choice is
divisible by nine; two choices give units. The predecessor is positive
odd and strictly larger than $z_j$. This is a literal inverse block
of $e_j-1$ evens followed by one odd. With $Q_j=2^{e_j}\geq32$,

\[
 \gamma_{j+1}=\frac3{Q_j}\gamma_j\leq\frac3{32}\gamma_j,
 \qquad
 \gamma_{j+1}z_{j+1}=\gamma_jz_j-\frac{\gamma_j}{Q_j}.
\]

The total loss is at most
$\sum_{j\geq0}(3/32)^j/32=1/29$. Thus at block endpoints and all
intermediate states,

\[
 \gamma z\geq\frac{202}{29},\qquad
 \rho=\frac8{\gamma z}-1\leq\frac{15}{101},\qquad
 p=\gamma(z+1)>2.
\]

Every finite path has its whole integer conductor. The block clocks
tend to zero and the source heights to infinity. No state gains.
At endpoint seven there is no other gaining head either: positive
carry bounds a gaining source by $m<7$, and the literal trajectories
of $1,\ldots,6$ enter the cycle $1,2$ without visiting seven.
This is a local no-gain endpoint, not an infinite positive tight
backbone and not a counterexample to all-start JOIN.

## Controls

For any odd multiplier $a>2$ and intercept $+1$, put $q=1/(a-2)$.
The same identities hold with $J_t=(x_t+q)/A_t$,
$p=\gamma(z+q)$ and $\psi=(Y-q)/(z+q)$; the inverse even price
loss is $q\gamma/2$ and the inverse odd price loss is zero.
Thus this transport alone cannot distinguish the five map.
For the three-minus map, the legal inverse odd edge from endpoint
seven to predecessor five with initial $Y=1$ changes $\rho$
from $1/7$ to $1/15$, reversing the required sign.
