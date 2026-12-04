---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice
desc: |
  Saturated Hermite modules, exact weighted-basis intervals, signed Pell tubes, and the unresolved uniform separation estimate.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:46:02Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice

***

This is the integral consumer of the
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|source-and-descent sketch]], not a source
supplier. Every conic point used in a cycle application must retain
its actual full indices, oddness, retained-prime laws, core powers,
necessary g divisibility, and endpoints in one ordinary closed orbit.
All results here have author standing.

For actual cores g^s,g^r put c=2^a, A=3g,B=cg,
C=3g^s+1,D=cg^r-1, G_s=g^((s-1)/2),G_r=g^((r-1)/2).
The integral equations and normalized coordinates are

    C R^2-A t^2=1, B t^2-D S^2=1,
    u=G_s R, v=G_r S, G_s|t, G_r|t,
    alpha=sqrt(3g^s/C), beta=sqrt(cg^r/D).

The source also requires g>1 odd prime to three, r,s positive odd,
3|D, full odd indices prime to three, and for p|g
(r-s)v_p(g)=2(v_p(j)-v_p(J)). These conditions are not obtained
by taking rational square roots on a cubic.

## Exact matched congruences retain the index information

For matched t=W_j(6g+1)=V_J(2cg-1), with odd indices, evaluation
at the endpoints 1 and -1 gives

    t=j modulo 3g, t=+/-1 modulo 3g+1,
    t=+/-J modulo cg, t=1 modulo cg-1.

Here W_(2h+1)(1)=2h+1,W_(2h+1)(-1)=(-1)^h,
V_(2h+1)(1)=1,V_(2h+1)(-1)=(-1)^h(2h+1), directly from
the U-polynomial recurrence. For proper indices the dyadic identities
on the parent page give, with a'=v_2(3g+1) and
 e_j=v_2(j^2-1)-1,

    e_J=a'+e_j.

For odd J>1, e_J is max(v_2(J-1),v_2(J+1)), so
J>=2^(a'+e_j)-1. If a<=a'+e_j then J=+/-1 modulo 2^a and
J>=c-1. If a>a'+e_j, the retained congruence is J=+/-t modulo 2^a.
These are necessary index constraints, not an exclusion of either
case. No numerical ceiling in a is inferred here from an unverified
intermediate use of the provisional logarithm bound.

## Exact finite tests of approximation forms

For f_1(z)=(1+z/(3g^(s-1)))^(-1/2) and
f_2(z)=(1-z/(cg^(r-1)))^(-1/2), evaluated at z=1/g,
construct P_0+P_1 f_1+P_2 f_2 by rational nullspaces. With degrees
bounded by d_i, require vanishing below degree d_0+d_1+d_2+2.
Remove polynomial and evaluated contents exactly. For an integer row
p the coarse bound gives

    |p_0 t+p_1 u+p_2 v|<=epsilon_p t+C_p/t,
    epsilon_p=|p_0+p_1 alpha+p_2 beta|,
    C_p=(|p_1|+|p_2|)/g.

Three independent rows exclude the open interval
2C_max<t<1/(2epsilon_max) if C_max epsilon_max<1/4. All error
bounds are directed rational intervals; displayed decimals decide
nothing.

The seven degree directions (1,1,1),(1,2,1),(1,1,2),(2,1,1),
(0,1,1),(1,0,1),(1,1,0), multiplied by one through four, give
224 tested triples: matched g=7,c=16,32,64,128,256,512,1024 and
unequal (g,c,s,r)=(7,16,3,1). All triples are independent; none
passes the product test. There are zero favorable error-versus-height
comparisons among 168 successive-degree comparisons. The odd powers
of two c are analytic stress tests: they do not satisfy 3|(cg-1)
at g=7. This finite failure does not exclude other degree directions,
bases, or all-degree divisibility gains.

## Saturation of the whole polynomial span

For g=7,c=16 and (s,r)=(1,1),(3,1), take the three residue rows,
ell=0,1,2, of

    z^(m+ell-1/2)/product_i(z-(G+offset_i))^(m+1),
    offsets=(0,1/(3*7^(s-1)),-1/(16*7^(r-1))).

After extracting the factor 1/sqrt(G+offset_i), flatten their polynomial
coefficients through degree m+2. Clearing the common denominator gives
a 3 by 3(m+3) integral matrix M. An exact Smith decomposition
D=S M T with S,T unimodular gives

    B=diag(1/d_1,1/d_2,1/d_3) S M,
    B T=[I_3 0].

Thus B spans the full saturation of the rational polynomial row space.
A further unimodular reduction preserves this module. For m=0,...,8,
evaluation at G=7 remains independent in both fixtures. The evidence
reconstructs every Smith identity and checks the entire coefficient
module, not merely each row's content.

| m | Matched log10(C_max epsilon_max) | Unequal log10(C_max epsilon_max) |
| --- | ---: | ---: |
| 0 | 4.657 | 8.215 |
| 1 | 4.384 | 7.625 |
| 2 | 8.763 | 15.045 |
| 3 | 12.676 | 22.000 |
| 4 | 16.462 | 28.820 |
| 5 | 19.631 | 35.575 |
| 6 | 23.854 | 42.289 |
| 7 | 29.586 | 51.061 |
| 8 | 35.430 | 59.959 |

These chosen bases fail simultaneous real smallness. Saturation and
independence are established for the finite modules, but no optimality
claim about their weighted real bases follows. Even individually
removing row contents through degree eight fails the displayed bound;
its degree-eight contents are 2280960,456192,179712. A large Smith
index or content alone is not an approximation gain.

## A weighted repair gives finite intervals

For the degree-one evaluated module, append the rounded coordinate
round(10^b(p_0+p_1 alpha+p_2 beta)) to each coefficient row, reduce
this rank-three lattice in four coordinates, and apply its unimodular
change to the original three columns. This finds useful integer forms
for b=12,24,48,96. The exact integer rows and basis changes are the
input [weighted_bases.json](evidence/assets/weighted_bases.json); the
checker recomputes determinants and actual directed errors. Lattice
rounding and the basis-reduction heuristic are discovery tools only.

The sharp constants from
[[theory/g0_cycles/unit_support/L10649_signed_integral_pell_tube/_index|L10649's exact signed tube]] are

    delta_1=G_s^2/C, delta_2=G_r^2/D,
    kappa_1=delta_1/(2alpha), kappa_2=delta_2/(1+beta),
    0<u-alpha t<kappa_1/t, 0<beta t-v<=kappa_2/t.

With positive integer roots and G_s|t,G_r|t these inequalities are
equivalent to the two conic equations: the two positive integer defects
lie strictly between zero and two. This still leaves every full-index
and cyclic guard as an extra condition. The row coefficient bound
improves to K_p=|p_1|kappa_1+|p_2|kappa_2.

Using the same frozen rows, the open intervals below are certified by
2K_max<t<1/(2epsilon_max). Entries display logarithms of their exact
rational endpoints.

| Fixture | b | log10 lower endpoint | log10 upper endpoint |
| --- | ---: | ---: | ---: |
| Matched g=7,c=16 | 24 | 9.260 | 12.923 |
| Matched g=7,c=16 | 48 | 17.632 | 28.875 |
| Matched g=7,c=16 | 96 | 33.280 | 60.866 |
| Unequal g=7,c=16,s=3,r=1 | 48 | 19.480 | 27.440 |
| Unequal g=7,c=16,s=3,r=1 | 96 | 35.202 | 58.929 |

The b=12 tests and the unequal b=24 test fail this sufficient bound.
The certified intervals leave gaps and do not cover every height or
parameter. They are neither a classification nor an all-scale theorem.

The sharp incoming bound removes arbitrarily large false candidates
admitted by the coarse tube: at g=7 take an outgoing proper Pell row,
c>t^2 an even power of two, and v=t. Both coarse errors are below
1/(gt), but the incoming defect is t^2 rather than one. L10649 gives
the exact witness t=7481,R=7309,c=2^26,v=t and its infinite family.
These are not genuine incoming rows and do not refute a theorem with
the actual incoming-index or a stronger starting-height restriction.

## The dual lattice names the remaining estimate

For T>0 define the full primal lattice

    L_T={(p_1,p_2,T(p_0+alpha p_1+beta p_2)):p in Z^3},
    det L_T=T.

Its dual consists exactly of

    (u-alpha t,v-beta t,t/T), (t,u,v) in Z^3.

The scalar product is p_0t+p_1u+p_2v, an integer. For any nonzero
dual vector w, three independent primal vectors cannot all have length
less than 1/|w|, since their scalar products would be zero. In terms of
the third successive minimum,

    lambda_3(L_T)>=1/|w|.

No external transference theorem is needed. An evaluated Hermite module
is a sublattice and cannot evade this integer-vector obstruction.
Let kappa=sqrt(kappa_1^2+kappa_2^2), and take T=t^2/kappa. Three
independent primal vectors of length below sqrt(T/(4kappa)) would
make all three integer forms smaller than one. But an actual conic
point gives |w|^2<=2kappa^2/t^2, hence

    lambda_3(L_T)>=sqrt(T/(2kappa)).

Thus a universal third-minimum bound at the sufficient threshold must
contain a real Diophantine exclusion. Determinant control alone cannot
supply it. The integral point (41,29,43) on
2R^2-t^2=1,11t^2-10S^2=1 gives a concrete non-native control; the
native multiplier-three dyadic restrictions must enter any exclusion.

For comparison, if alpha^2=a/b,beta^2=c/d in lowest terms and the
field has degree four, the algebraic norm of ell=p_0+alpha p_1+beta p_2 is

    (p_0^2+alpha^2 p_1^2-beta^2 p_2^2)^2
      -4alpha^2 p_0^2p_1^2.

After multiplying by b^2d^2 this is a nonzero integer when ell!=0.
Bounding the other three conjugates by (1+alpha+beta)H, with
H=max|p_i|, gives

    |ell|>=1/[b^2d^2(1+alpha+beta)^3 H^3].

This gives only a first-minimum lower bound of order T^(1/4).
Even adding a product scale T leaves the possible scaling
(T^(1/4),T^(1/4),T^(1/2)); those estimates do not imply the needed
third-minimum upper bound. This is a limitation of the stated estimates,
not a theorem against every stronger arithmetic approach.

## Cubic division as a separate first test

The conic map with H=CD is X=ABHt^2,Y=ABH^2tRS and
Y^2=X(X+BH)(X-AH). With delta=gH, X=delta*x,Y=delta^2*y, it becomes

    delta*y^2=x(x+c)(x-3), x=3cgt^2,y=3ctRS.

The base cubic still depends on c. A rational point, or a division on
one twist, does not supply integral roots or actual cycle matching.
On the matched calibration, the integral model is

    Y^2=X(X+15708)(X-23562), P=(518364,370111896).

P is not twice a rational point even modulo rational two-torsion: its
four translated X coordinates 518364,-714,-14553,25432 all fail the
three-square duplication guards. Put a2=-7854,a4=-23562*15708 and

    f=x^3+a2*x^2+a4*x,
    psi3=3x^4+4a2*x^3+6a4*x^2-a4^2,
    F4=x^6+2a2*x^5+5a4*x^4-5a4^2*x^2-2a2*a4^2*x-a4^3,
    psi5=32f^2 F4-psi3^3.

The chord-and-tangent multiplication formulas give the necessary
polynomials for x(3Q)=X(P) and x(5Q)=X(P):

    (x-X(P))*psi3^2-8f F4,
    (x-X(P))*psi5^2-8f F4 psi3(psi5-4F4^2).

They are monic of degrees nine and twenty-five, respectively. The first
has no root modulo 29 and the second no root modulo 23. The exact
checker evaluates every residue and checks the multiplication identities;
therefore no rational preimage exists. This avoids a root-finding oracle.
There is no rank computation, full generator list, or exclusion of
prime divisibility at least seven. Primitivity is relevant only to a
construction whose first move is literal division, not to every possible
integral correspondence. None of these tests is a source supplier.

## Remaining link and next test

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|reproducible evidence]] proves the finite
matrix statements and rational certificates just described. It makes
no all-height inference. The integral gap remains a uniform exclusion
of admissible signed dual vectors, or a selective integral descent
preserving every square class and full index. The next meaningful test
is to impose those full-index constraints in the exact signed defect
tube and prove an arithmetic estimate or classification there. More
finite basis output alone cannot fill that gap. Even a successful
consumer must still be paired with actual source extraction.
