---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/normal_forms
desc: "Universal equal-total cuts and scoped neighborhood identities leave the ordinary target selection open."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/normal_forms

***

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|rectification target]]
requires an ordinary literal unit half cycle from the same ordinary
unit source. The results here concern exact encodings and restricted
classes of operations. They neither construct that target nor exclude
all nonlinear source-dependent operations.

## An available cut, not an available target

[[theory/g0_cycles/L7911_positive_equal_total_half_words/_index|L7911 proves that an equal-total positive half-word cut always exists]].
For a positive word of length 2t and total 2a, some half height h
satisfies $0\le h<e_{t-1}$ after rotation. Subtract h from the
last exponent of the first half and add it to the last exponent
of the second. This gives positive words v,w of total a and
unchanged half numerators A=rho(v), B=rho(w). With L=2^h,
$$D(x_0+Lx_t)=d(A+LB),\qquad
M(x_0-Lx_t)=d(LB-A).$$
At d=1 the two complete divisibilities reconstruct the ordinary
source. Selecting some positive t-word whose numerator is divisible
by D remains open. In particular the two conditions on A+LB and
LB-A do not imply that either A or B is divisible by D.

The cut proof uses only the word and its antiperiodic heights.
It works with either sign of the forcing and with other multipliers,
so the cut's existence cannot be the unit-specific missing input.
The evidence checks all 29907 positive words in cells
(t,a)=(1,1),(1,2),(3,5),(3,6),(5,8),(5,9).
Those finite checks illustrate the general proof, not replace it.

For normalized rows, use the signed identities
$$DS_0=N(\ell)+N(r),\qquad MU_0=N(r)-N(\ell).$$
Here $N(q)=\sum_i3^{t-1-i}2^{A_i+q_i}$ and A_i is the
prefix sum of alpha. The sign in the second identity follows
from $2^{\alpha_i}U_{i+1}=3U_i+2^{\ell_i}-2^{r_i}$ and
$U_t=-U_0$; it is essential in signed correction equations.

## A differentiable neighborhood classification

Fix all source and target words, forcings and seams. In centered
coordinates their return maps have the form
$$B(s,u)=(\lambda s,-\lambda u),\qquad A(y)=\lambda y,
\qquad \lambda=3^t/2^a\in(0,1).$$
If a function phi is differentiable at zero and satisfies
$$\phi(B(s,u))=\lambda\phi(s,u)$$
on a neighborhood of zero, then phi(s,u)=c*s on a neighborhood.
This holds over the reals and over the 2-adic numbers, with the
corresponding notion of differentiability.

Indeed phi(0)=0 and differentiation gives $LB=\lambda L$ for
L=dphi(0), so L(s,u)=c*s. Write phi=L+r with r(z)=o(norm(z)).
Over the reals, iterate B: $r(B^nz)=\lambda^nr(z)$ and
$\|B^nz\|=\lambda^n\|z\|$. Letting n tend to infinity forces
r(z)=0. Over the 2-adics, use B^(-n), which contracts by
2^(-an), and the same norm quotient. The neighborhood may first
be restricted to a ball invariant under the relevant contraction.

This proves a statement about varying coordinates with the parameters
held fixed. It does not constrain how c, the target word or the target
forcing depends on the actual source, including U_*. An operation
defined only on actual ordinary sources need not satisfy a neighborhood
identity. It is therefore unproved that every successful rectification
must be nonanalytic at its source.

In fact, the [[theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_index|absolute fold]]
is analytic in a real neighborhood of each numerical source phase:
U_i is nonzero and |U| agrees locally with either U or -U. It fails
the fixed-forcing neighborhood identity at a crossing. In the unit
rationalization of the forcing-59 fixture, take U_*=-47/59,
lambda=27/32, epsilon=47/590,
$$R(u)=U_*-\lambda(u-U_*),\qquad
A(y)=|U_*|+\lambda(y-|U_*|).$$
Then
$$|R(U_*+\epsilon)|-A(|U_*+\epsilon|)=1269/9440\ne0.$$
The fold changes the conductor on the actual row but still has
variable forcing. This is a scope counterexample, not a unit target.

## Affine denominators and continuous repairs

An affine target expression Y_i=c_i*S_i+C_i does not make Y_i
ordinary merely because C_i is ordinary. For the ordinary forcing-125
source, use c_i=1/125 and C_i=0. The resulting periodic row has
integer forcing 1+2^H_i and initial value 109473/125. The coefficients
carry the denominator. More simply, S -> (3S+5)/8 fixes the integer
1, while S/5 intertwines it with Y -> (3Y+1)/8, which fixes 1/5.

The valid repair requires every c_i*S_i to be ordinary. Under that
condition, all C_i are ordinary exactly when all Y_i are. For the
full-D condition at phase zero, suppose S_0 is ordinary, c_0 has
denominator coprime to D, and Y_0=N/D with integer N. Then C_0 is
integral at every prime dividing D exactly when D divides N.
Neither equivalence constructs an integral correction.

Continuous intertwiners using U do exist. Over the reals phi(s,u)=|u|
works. Over the 2-adics put
$$f(0)=0,\qquad f(u)=(-1)^{\lfloor v_2(u)/a\rfloor}u\quad(u\ne0).$$
Since v_2(lambda)=-a, $f(-\lambda u)=\lambda f(u)$. This f is
continuous, locally linear away from zero, and nondifferentiable at
zero: f(2^(an))/2^(an) alternates in sign. It maps ordinary integers
to ordinary integers. The evidence also checks 186 signed dyadic inputs.

Both constructions give expressions of the form
Y_*+f(U-U_*). At the source they return the prescribed Y_*, whose
ordinary integrality remains unknown. Replacing the offset by an
integer changes the target forcing. Thus relaxing regularity repairs
U-dependence, but not the literal-forcing or full-D obligation.

## What unit transport can and cannot do

At source forcing d, reduce modulo m=D/gcd(D,d). A source relation
transports rho(v) to rho(w) by multiplication by -2^(-h), a unit.
A rotation by s positions has multiplier
$3^s2^{-(v_0+\cdots+v_{s-1})}$. Hence every allowed walk preserves
gcd(rho,m); it cannot turn a nonzero class into zero.

Closed walks based at class r give $(1-\mu_j)r=0\pmod m$.
These equations force r=0 exactly when
$$\gcd(m,1-\mu_1,\ldots,1-\mu_k)=1.$$
If the gcd is g>1, the nonzero class m/g satisfies every equation.
One unit annihilator suffices but is not necessary. Modulo 15, the
multipliers 4 and 11 give nonunit annihilators -3 and -10 that
together force zero. A starting class already zero needs no loop.

At height zero, shifting to the next available source cut rotates
its two adjusted half words. If their first letters are e and f,
the new height is f-e and the square is trivial because
$$(-1)\frac3{2^f}=\frac3{2^e}(-2^{-(f-e)}).$$
No useful annihilator is supplied by these squares. The exact graph replay on seven source
controls gives 44 available cuts, 43 with unit numerators modulo
the reduced m, and no nontrivial closed-walk multiplier. Reverse-edge
consistency checks are not counted as independent cycles.

**Remaining link.** A useful transport argument needs additional
identified word classes or additive arithmetic relations forced by
the ordinary unit source. Such an input is unproved here. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/ternary_corrections|ordinary ternary construction]]
changes the actual row and lies outside the fixed-word neighborhood
classification and the pure multiplicative transport graph.
