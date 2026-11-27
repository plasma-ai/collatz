---
name: theory/g0_cycles/L2128_maximum_selector_forcing_error/_proof
desc: "Positive maximum and single-crossing half words, the exact global forcing error, and the restriction on ordinary unit crossings."
tags: []
sources: []
created: 2026-10-27T00:45:00Z
updated: 2026-10-27T00:45:00Z
---

# theory/g0_cycles/L2128_maximum_selector_forcing_error/_proof

***

## A closed positive half word

Write

$$R_i=2^{\max(-h_i,0)}x_i,\qquad
T_i=2^{\max(h_i,0)}x_{i+t},\qquad U_i=R_i-T_i.$$

The normalization of L2100, by the same direct substitution at forcing
d, gives positive alpha and

$$2^{\alpha_i}R_{i+1}=3R_i+d2^{\max(-h_i,0)},\qquad
2^{\alpha_i}T_{i+1}=3T_i+d2^{\max(h_i,0)}.$$

The two coordinates exchange after t. They never tie: for nonzero h
their 2-adic valuations differ, while a tie at h=0 contradicts the
primitive period. This uses odd rationality, not yet ordinary
integrality. Hence $U_t=-U_0\ne0$ and there are an odd number of
crossings in one half.

Choose the larger coordinate at each phase. Its normalization power
q belongs to $\{0,|h|\}$; exchanging the coordinates at t leaves the
choice and its power unchanged. Thus q and z close, and
$\sum v=\sum\alpha=a$. Away from a crossing the selected path has
one of the original positive exponents. At a crossing the formerly
larger coordinate must have the smaller forcing power, or its
positive difference could not reverse sign. Therefore q_i=0 at
that crossing, so $v_i=\alpha_i+q_{i+1}\ge1$ there as well.
This proves positivity for arbitrary height changes.

## Exact error and integrality

At a crossing, the new maximum exceeds the continuation of the old
maximum by $|U_{i+1}|$. Since q_i=0, the recurrence is exactly

$$2^{v_i}z_{i+1}=3z_i+d+C_i,\qquad
C_i=2^{\alpha_i}|U_{i+1}|.$$

Elsewhere C_i=0. Unrolling the closed word gives the stated formula
for Omega. At each cyclic cut, the difference between z and the
literal v-cycle is the positive rotated weighted sum of C's divided
by D. The literal target itself is positive since its numerator and
D are positive. This proves strict decrease of rational values only.

If every source value is an ordinary integer, then z and all C_i,
hence Omega, are integers. The target start is $d\rho(v)/D$,
so the error identity proves that it is integral exactly when
$D\mid\Omega$. Integral start implies all phases are ordinary:
forward recurrence gives dyadic denominators while rotated
numerators give odd denominators dividing D. Their intersection
is integral. All rotated numerators, d and D are odd, proving
oddness and the exact positive exponents.

For any chosen crossing j, start on the physical path that is larger
just before j, follow it to j, switch upward, and follow the other
path to the end. The endpoint label exchange closes q and z.
Unswitched exponents are original positive source exponents; the
upward exponent is positive by the same argument above. Its only
error is $C_j=2^{\alpha_j}|U_{j+1}|$.
When the source is ordinary, D being coprime to six shows that
its target is integral exactly when
$D\mid|U_{j+1}|$. The maximum construction has the same criterion
when there is just one crossing.

In the ordinary unit-source domain, if the sole crossing has
$|U_{j+1}|=1$, this particular candidate is nonintegral. Here
a>=3 and $D\equiv5$ or 7 modulo eight, so D>1. This is conditional
on that source subclass; it proves neither that such a source exists
nor that the scoped selector is false.

## Unit forcing at an integer crossing

Exchange labels so that, just before the crossing,

$$x=2^Hy+u,\qquad H>0,\quad u>0.$$

Assume u is an ordinary integer. It is odd, because x,y are odd
2-adic units. Write $e=\nu_2(3x+1)$, $f=\nu_2(3y+1)$.
Reversal of the normalized difference says

$$0<3u+1<2^H.$$

In $3x+1=3\cdot2^Hy+(3u+1)$ the second summand consequently has
valuation below H and cannot cancel the first. Thus

$$e=\nu_2(3u+1)<H,\qquad h'=H+f-e>0,$$

$$|U'|=(2^H-3u-1)/2^e,\qquad
v_{\rm up}=H+f>0,\qquad v_{\rm down}=e-H<0.$$

The outgoing magnitude is a positive odd integer. A downward fold
at that crossing is inadmissible. At (x,y,H,u)=(329,41,3,1), the
next values are (247,31), e=f=2 and U'=-1, with

$$2^5\cdot31=3\cdot329+1+4.$$

The integer premise in this calculation is U, not full ordinary S.
Rational sources with integer U satisfy it too. Replacing forcing
1 by d changes the inequality to $3u+d<d2^H$, which does not
force e<H. This local calculation alone excludes no cycle.

## Verification and limits

Author-recorded proof; no independent verification. The
[exact evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
recomputes literal cycles, all error identities, both rational
controls, the integer-S counterfeit, the padded L1077 comparison,
and ordinary changed-forcing repairs. The forcing-59 examples
remain sources with empty half cells. The named signed and
multiplier-5 controls fail the primitive even-even antecedent.
No control is replaced by a repeated nonprimitive presentation.
