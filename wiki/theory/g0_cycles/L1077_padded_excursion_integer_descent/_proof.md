---
name: theory/g0_cycles/L1077_padded_excursion_integer_descent/_proof
desc: "An explicit padded height-three excursion assembles into a literal half-length fold with full integer transfer and no nontrivial lift of one. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1077_padded_excursion_integer_descent/_proof

***

For a local pair with initial height three take
$e=(u,4,1,z)$ and $f=(u+1,3,1,z)$. Their heights are
$(3,4,3,3,3)$ and the literal replacement is $(u,3,3,z-1)$.
Expanding the four-term numerators gives

$$
\frac{\rho(e)+8\rho(f)}9
=27+17\cdot2^u+3\cdot2^{u+4}+2^{u+5}
=27+9\cdot2^u+3\cdot2^{u+3}+2^{u+6}.
$$

For the actual local source paths $x_j,y_j$, define

$$
Z_0=\frac{x_0+8y_0}9,\quad
Z_1=\frac{x_1+16y_1}9,\quad
Z_2=\frac{2x_2+16y_2-1}9,\quad
Z_3=\frac{x_3+8y_3-3}{18},\quad
Z_4=\frac{x_4+8y_4}9.
$$

Substitution into the two source equations proves
$2^{v_j}Z_{j+1}=3Z_j+1$ at each of the four steps. These are
coefficient identities, with nonzero offsets at the intermediate
phases. The unchanged endpoint averages do not require unchanged
averages at every intermediate phase.

Apply this block at the beginning of $P,Q$. Along the common word
$B$, height stays three, so the usual average follows the common
literal steps. The last exponent pair $(7,1)$ changes height from
3 to $-3$ and has normalized exponent four. At the half boundary
the two source states exchange places; the normalized average is
$(8x_t+x_0)/9$, its initial value. Thus the assembled target is
exactly $v$ and closes. Equivalently

$$
\rho(P)+8\rho(Q)=9\rho(v),\qquad
Z_0=(x_0+8x_t)/9=\rho(v)/D.
$$

Use full integrality of the original positive orbit here. The first
description makes the denominator of $Z_0$ divide 9, while the
second makes it divide $D$. Since $3\nmid D$, $Z_0$ is integral;
its numerator and denominator in the second description are odd.
The rotation identity makes every target value an odd positive
integer with exactly its displayed exponent. If $Z_0=1$, the
positive odd integers $x_0,x_t$ have positive weighted average one,
so both are one. The original deterministic orbit is then trivial.
If any other target phase is one, the entire target is the fixed
cycle, and the same argument applies.

The height sequence of the displayed source has exactly two positions
with absolute height four, one in each half, and starts at height
three. If $w$ were a repetition of multiplicity $d$, its height
sequence would repeat with the primitive word, so $d$ would divide
two. An even repetition makes a half shift consist of whole primitive
periods and forces every height to zero. Hence $d=1$. An actual
integer orbit realizing this word has primitive odd period $2t$,
while the target's primitive odd period is at most $t$.

For a repeated presentation of this template, first reduce to this
primitive word. Odd repetitions retain the height profile and give
repetitions of the same target, whose primitive period is still at
most $t$. Even repetitions have zero enlarged half discrepancy and
do not justify a decrease by displayed lengths. This deals with
repeated presentations without assuming the target is primitive.

The inverse constraints have not been discarded. At height $H\ge0$,
write $S=x+2^Hy,U=x-2^Hy$. Then
$x=(S+U)/2$, $y=(S-U)/2^{H+1}$, with odd lifts precisely when
$S+U\equiv2\pmod4$, $S-U\equiv2^{H+1}\pmod{2^{H+2}}$,
and positive lifts when $S>|U|$. The same source orbit supplies
these constraints; no lift of an arbitrary target is assumed.

The local integer paths $(3395,5093,955,1433,1075)$ and
$(209,157,59,89,67)$ give target $(563,845,317,119,179)$.
They check the interface, not global integer periodicity. The global
example $u=1,z=2,B=1^6$ has source minimum
$67717641821/37338417127>1$ and target start $1010431/84997$;
it is a rational identity fixture.

For a multiplier $b$ in place of 3, the local averaged numerator
minus the proposed target numerator is
$(8/9)2^u(b-3)(b+12)$, nonzero at $b=5$. Negative $3x+1$
and positive $3x-1$ control cycles fail the positive-conductor
hypothesis; the negative ones also fail positivity. The no-lift-of-one
argument specifically uses positive odd integers and forcing $+1$.
The theorem does not supply this template for arbitrary words.
