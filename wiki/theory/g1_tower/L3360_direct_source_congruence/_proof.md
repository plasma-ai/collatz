---
name: theory/g1_tower/L3360_direct_source_congruence/_proof
desc: "Independent parity congruence permits full rational source lifts; complete content, endpoint minima and actual-root pinning have exact formulas."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3360_direct_source_congruence/_proof

## Complete source congruence and primitive division

Let a>=3 be odd and eta in {1,-1}. From the entire first e parities
of the shortcut map compute 2^e*x_e=a^o*x_0+eta*C_e. Since a is
odd, its unique seed residue is rho_x=-eta*C_e/a^o modulo 2^e. (In the (3, +1) shortcut case, this is the parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
In the chart Y=(a-2)x_0+eta use rho=(a-2)*rho_x+eta and

    Gamma_e={(u,v) in Z^2: u*rho+v=0 modulo 2^e}
           =<(1,-rho),(0,2^e)>.

This index-2^e lattice has its own source-precision proof. It does
not require membership in a chosen polynomial kernel's integer image.

Retain the whole signed source f_m=eta*2^J_(m-1)*(2^e_m-1),
including f_0. At degree n write C=[Pf]_(<=n) and

    w=a^n*(P(2/a),C(2/a)),
    D(P)=sum_(l=0..n) |P_l|*2^l*a^(n-l),
    price=|Y|+sum_(j=0..n) |f_j|*(2/a)^j.

A rational contact subspace with rank-two image has a rational lift
P(w) for each w in Gamma_e. Clear any positive denominator b, even
or odd. If g=gcd(u,v)>0, the integral image of bP is bw and its
complete endpoint gcd is bg. Therefore the fully primitive image,
coefficient cost and independently certified precision are

    w/g, D(P)/g, e-v2(g), respectively, if e>v2(g).

The precision follows by division in the original Gamma_e congruence;
it is not inferred from an even-denominator lift retaining some older
precision. Writing g=2^s*h, h odd, gives the exact paid ratio

    2^(e-s)/((D(P)/g)*price)=2^e*h/(D(P)*price).

Only the dyadic part cancels. For example e=2, rho=2 and w=(15,10)
give g=5; division to (3,2) retains precision and multiplies the ratio
by five. Gamma_e is odd-saturated. Thus a true homogeneous norm
minimum, restricted either by Yu+v!=0 or by a prime guard
a|u, a not dividing v (a=3 or 5), has no odd common divisor.

The real bound |Yu+v|<=D(P)*price holds for every lift. At an actual
integer bank Y congruent to rho modulo 2^e, its nonzero primitive
value gives the integer ceiling at the displayed primitive precision.
An actual-root test remains necessary. The prime guard is sufficient
but need not be optimal. For five, a positive chart bank also satisfies
Y=1 modulo three. All this algebra transports to eta=-1 with the full
absolute source price.

## Exact rational endpoint cost without contact

In weighted coordinates x_l=P_l*2^l*a^(n-l), the image is
(sum x_l, sum S_(n-l)*x_l), where S_j=sum_(i<=j)f_i*(2/a)^i.
For a positive nonconstant source let s0=S_0, sn=S_n, sn>s0.
Every column (1,S_j) is a convex combination of the extreme columns.
Replacing its signed mass by that combination does not increase the
one-norm. Solving with the two extremes proves the exact infimum

    D_star(u,v)=|(sn*u-v)/(sn-s0)|+|(v-s0*u)/(sn-s0)|.

It is attained by two rational coefficients, at P_n and P_0. Clear
them and divide the full endpoint gcd as above. This unconstrained
construction has no old contact assertion. Signed monotone sources
use the two extremes in their correct order.

## Exact actual-bank active optimization

The integral shear v'=v-s0*u retains the whole prefix and value.
Put B=Y+s0>0 and S=sn-s0>0; write v for v' below. The price is
Z=B+S=Y+sn and the endpoint cost is

    D(u,v)=|u-v/S|+|v/S|.

At an actual integer B, Gamma_e=<(1,-B),(0,m)>, m=2^e.
Up to sign every nonzero value is km, k>=1; v=km-Bu and

    D_k(u)=|(Z*u-km)/S|+|(km-B*u)/S|.

This convex function decreases to u=km/Z and increases afterwards.
For each k check floor(km/Z) and ceil(km/Z). Under the prime guard
check adjacent multiples of a and omit k divisible by a. A k=1
candidate of cost U bounds all improving k by k<=floor(UZ/m).
This is a complete finite algorithm. The Lipschitz constant of D_k
is 1+2B/S; choosing a neighboring admissible u at k=1 proves

    m<=Z*D_min<=m+Z*(1+2B/S),
    m<=Z*D_guard<=m+a*Z*(1+2B/S).

For fixed B,S the paid margins tend to zero from below as e grows.
These formulas optimize the family at an actual bank; they do not
exclude such a bank under H1.

For Q(u,v)=(u-v/S)^2+(v/S)^2 the primitive root r=(1,-B) has
ell^2=(B^2+Z^2)/S^2; the squared dual norm of Bu+v is B^2+Z^2.
A nonroot norm is at least m/sqrt(B^2+Z^2). Hence

    m*S>B^2+Z^2

forces the shortest vectors to be exactly r and -r. In a value-m
coset, orthogonal projection and rounding along Z*r give

    m^2/(B^2+Z^2)<=min_nonroot Q
      <=m^2/(B^2+Z^2)+ell^2/4.

The guarded value-m coset has period a*r, so its upper error is
a^2*ell^2/4. The determinant alone cannot make the usable second
direction square-root size.

## The precise conditional mismatch criterion

Fix a nonconstant cutoff and an integer test bank Y, and let beta be
the word's dyadic bank. If s=v2(beta-Y) is finite, a pigeonhole
argument on a square grid of side ceil(sqrt(2^e)) gives a nonzero
Gamma_e vector with both coordinates O(2^(e/2)). A zero at Y would
have v=-Yu and 2^(e-s)|u, impossible for large e at that size.
Its endpoint cost is O_n(2^(e/2)); full primitive division cannot
decrease the paid ratio. Also g is at most the largest coordinate
absolute value, so e-v2(g)>=e/2-O(1)>0 for sufficiently large e.
Thus cofinal strictly growing root-specific
paid gain follows. Conversely if beta=Y, the integer ceiling forbids
positive gain. This equivalence is conditional on mismatch; it does
not prove mismatch from H1. It asserts no corresponding equivalence
for the stronger prime guard.

## Retained finite comparison

At the exact degree-181, contact-289 support of
[[theory/g1_tower/L3356_short_contact_primitive_witness/_index|the full-prefix witness]],
the old odd-saturated image has index 2^461 while source precision is
353 bits. Replacing that membership requirement by Gamma_353 at the
same rational contact metric raises the paid margin from approximately
15.354 to 70.435 bits. The retained integer polynomial has 182
coefficients, a complete endpoint gcd of 8363 bits, and primitive
precision 352. Its coefficient denominator has valuation 95; the full
endpoint gcd has valuation 96. A direct integer/Fraction replay checks
contact, both endpoints, the full gcd, full price and a strict
seventy-bit gain. The formal bank Y=2^89 fails the source congruence;
this is not a certificate on an actual H1 orbit.

The same primitive direction with the two-coefficient endpoint lift
has about 70.530 paid bits, with precision still supplied by the
complete parity prefix. Six comparisons preserve the same metric in
each row:

| Source and (n,N) | Old index bits | e | Old margin | Gamma margin |
| --- | ---: | ---: | ---: | ---: |
| retained formal support (181,289) | 461 | 353 | 15.354 | 70.435 |
| critical family, seed 11 (100,200) | 303 | 259 | 16.044 | 34.342 |
| actual 27 (24,48) | 65 | 58 | -9.142 | -2.142 |
| actual 97 (24,48) | 70 | 60 | -9.262 | -1.262 |
| actual 7, a=5 (16,32) | 47 | 39 | -8.537 | -0.537 |
| actual 17, eta=-1 (4,8) | 8 | 8 | -4.722 | -4.722 |

The first five selected directions lie outside the old image. All six
have odd endpoint gcd one. All actual controls obey the integer
ceiling. Decimal displays are summaries; the retained certificate and
checked inequalities use exact integers and rational numbers.


## Verification standing

Author-recorded. The infinite deductions use the written argument; finite checks do not prove the remaining H1 supplier. No external unexamined result is used as a premise.
