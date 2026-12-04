---
name: theory/g0_cycles/L7907_crossing_shift_reconstruction/_proof
desc: "Crossing coordinates retain both conductors; ordinary low blocks and full D closure reconstruct exactly the ordinary source."
tags: []
sources: []
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:39:01Z
---

# theory/g0_cycles/L7907_crossing_shift_reconstruction/_proof

***

For a positive word $v=(v_0,\ldots,v_{n-1})$, write
$$\rho(v)=\sum_{j<n}3^{n-1-j}2^{v_0+\cdots+v_{j-1}}.$$
Its affine equation is $2^{\sum v}x_n=3^n x_0+\rho(v)$.
The cyclic value is $\rho(v)/(2^{\sum v}-3^n)$; at every rotation
its numerator and denominator are odd. Thus the rational cyclic
values are odd in the 2-adics, and the prescribed positive letters
are their exact valuations.

Put $h_i=\sum_{j<t}e_{i+j}-a$, $\ell_i=\max(-h_i,0)$,
$r_i=\max(h_i,0)$, $P_i=2^{\ell_i}x_i$ and
$Q_i=2^{r_i}x_{i+t}$. Then $U=P-Q$ is antiperiodic and
$$2^{\alpha_i}U_{i+1}=3U_i-s_i(2^{H_i}-1),\qquad
H_i=|h_i|,\quad s_i=\operatorname{sign}(h_i).$$
The term with $H_i=0$ is zero regardless of its sign convention.
At $U_0=u>0>U_1$ this forces $h_0=H>0$ and
$$2^H-1=3u+2^{\alpha_0}|U_1|.$$
Consequently $0<3u+1<2^H=L$ and $u=z-Lw$. The half-word totals
are $a+H,a-H$. With $A=2^a$ and $c=3^t$, their equations are
$$ALw=cz+\rho(\omega),\qquad (A/L)z=cw+\rho(\omega').$$
Substitute $z=Lw+u$ to obtain the two D equations. Their difference
and sum give the displayed M equation and the equation for $2z-u$.
No ordinary integrality is used so far.

If $u$ is an ordinary integer, $3u+1$ is a positive integer below
$L$. Since $w$ has odd denominator, $3Lw$ is divisible by $2^H$ in
the 2-adics. Therefore
$$\nu_2(3z+1)=\nu_2(3u+1)<H.$$
For an ordinary source, $z,w$ are odd integers, so $u=z-Lw$ is odd.
The crossing equation, $\alpha_0\ge1$, and $|U_1|\ge1$ imply
$L-1\ge3+2$, hence $H\ge3$. Also $0<u<L$, so $w=\lfloor z/L\rfloor$.
The floor conclusion uses ordinary $z,w$, not merely ordinary $u$.

For the converse, define
$$z=\frac{\rho(\omega)+Au}{D},\qquad
w=\frac{\rho(\omega')-(A/L)u}{D}.$$
The M identity gives $z=Lw+u$ and both affine half equations.
The concatenated word has cyclic value $z=\rho(\omega\omega')/(DM)>0$,
and all its rotations are positive. Full D divisibility makes z an
integer. Every subsequent cyclic value is both a dyadic rational, by
forward iteration from z, and a rational of odd denominator dividing
DM, by the cyclic formula. It is therefore an integer. The cyclic odd
numerators show that all values are odd and every exponent is exact.
In particular u is odd and w is an ordinary positive odd integer.
At the next phase the signed recurrence and $3u<L-1$ give $U_1<0$.
Neither primitivity nor changing absolute height follows without its
separate test.

Finally, for any legal profile let
$$F=\sum_{j<t}c_j(1+2^{H_j}),\qquad
g=\sum_{j<t}c_j s_j(2^{H_j}-1),\qquad
c_j=3^{t-1-j}2^{\sum_{i<j}\alpha_i}.$$
Unrolling gives $S_0=F/D$ and $U_0=g/M$. If both are integers,
they have the same parity: F and g agree modulo two and D,M are
odd. Thus $P_0=(S_0+U_0)/2$ is integral. The cyclic value
$x_0=P_0/2^{\ell_0}$ has both dyadic and odd denominators, so is
integral, and the preceding propagation proves ordinary integrality
of the whole source. The converse follows directly from the ordinary
source coordinates. This equivalence is not a half-target selection theorem.
