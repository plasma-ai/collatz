---
name: research/models_computation/source_arithmetic_tools/mahler/rudin_lifting
title: "The coupled Rudin system and lifting-hypothesis limits"
desc: "Regular singularity fails and the inspected lifting interfaces are insufficient; a direct determinant theorem supplies the three-ratio value estimates."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:37:53Z
---

# The coupled Rudin system and lifting-hypothesis limits

***

[[theory/models_computation/L11190_rudin_value_height/_index|A direct determinant theorem]]
proves quadratic value bounds at beta=128/243,8/9,2048/2187. Its
self-contained linear calibration supplies the source ledger for the
prescribed Rudin block tape; linear exclusion is recorded as L1568.
It needs no relation-lifting premise. This page records the distinct
hypothesis question for the inspected lifting methods; their limitations
do not leave that three-ratio value conclusion open.

Three prices have different scopes. The direct linear calibration gives
full rational linear independence when q^11>p^9. The source-selected
minor of L1568 instead gives positive-source exclusion for a fixed
Rudin suffix when q^11>p^7. It does not assert full linear independence
throughout that larger range. An arbitrary finite prefix carries its
entire correction polynomial; at the horizon N=11t its worst denominator
bill is p^(17t), which is not paid by either threshold. The fixed-degree
nonlinear value theorem does not remove this entry cost.

Let r_n=(-1)^popcount(n & (n>>1)), s_n=(-1)^n r_n, and let
R,S be their generating functions. Their coefficient recurrences give

```text
R(z)=R(z^2)+zS(z^2),
S(z)=R(z^2)-zS(z^2),
A(z)=[[1,z],[1,-z]], det A(z)=-2z,
R(z)=(1-z)R(z^2)+2zR(z^4).
```

Both series converge for |z|<1 and |z|_2<1. For beta=q/p with
q=2^a, a>=1, p odd and 0<beta<1, every beta^(2^k) is nonzero,
so A and A^(-1) have no pole on the evaluation orbit. This is
regularity of the point, not regular singularity at zero.

## Why the source-selected price is smaller

Let b be a fixed rational row on (1,R,S), cleared once to an integer
row, and suppose its real value is nonzero. Propagate b through k
functional steps, put t=2^k and W=beta^t, and write the resulting row
as h_k. The two lower-degree rows Q0,Q1 in the
[[theory/models_computation/L11190_rudin_value_height/_proof|linear calibration]]
have degrees three and residual orders twelve and eleven. Their cross
product tends to (-2,-2,-2) as W tends to zero. The propagated first
coordinate stays b0, the sum of the last two coordinates tends to
b1 R(beta)+b2 S(beta) in the real embedding, and the last coordinate
tends to zero. The last assertion follows from the final transfer
factor beta^(t/2) and the bounded product
product_(i>=0)(1+beta^(2^i))=1/(1-beta).

Thus det(h_k,Q0(W),Q1(W)) tends to minus twice the real value of
b. It is nonzero for every sufficiently large k. If that same row
had zero dyadic value, the determinant would have valuation at least
11at. Its complete denominator divides p^(7t-1), and its real
absolute value is bounded by a constant depending on the fixed b,beta.
The resulting nonzero integer is impossible when q^11>p^7.
This proves the qualitative source-selected implication without
asserting independence of all rational rows in that range.

A positive ordinary path with a fixed Rudin suffix supplies a fixed
rational relation whose real value has the required nonzero sign.
If its finite prefix instead changes with the horizon, that row is
no longer fixed. With correction degree L, the complete estimate in
L1568 is

```text
q^(11t) <= 640(y0+1)p^(max(L,t-1)+6t+1).
```

Putting L=11t-1 gives p^(17t). The qualitative limiting argument
does not give a uniform height refund for those changing rows.

## The exact needed implication

Suppose one fixed integer path obeys
q*y_(j+1)=p*y_j+(p-q)e_j with e_j=(1-r_j)/2. Rearranging
and iterating gives

```text
y_0=beta^m*y_m-(p-q)/p*sum_(j<m)beta^j e_j.
```

Since y_m is integral, beta^m*y_m tends to zero in Q_2. Thus

```text
R(beta) in Q_2 = p(2y_0+1)/(p-q).
```

For positive y_0 this rational exceeds the real bound
|R(beta)|<=sum beta^j=p/(p-q). A p-adic relation-lifting theorem
for the system enlarged by the constant function 1 would therefore
give a contradiction: lift the linear relation R(beta)-c=0 to a
polynomial functional relation specializing to X_R-cX_1, and
specialize the same formal identity in the complex embedding.
The coefficients of the desired specialized relation are rational.

Functional independence is unnecessary for this full lifting argument.
A theorem giving independence of values only under independence of
1,R,S would additionally require that functional hypothesis. No
such independence premise is silently supplied here. The step using
ordinary integrality is the uniform 2-adic bound |y_m|_2<=1 for
the same path; changing finite realizers would not give this identity.

## Applicability of the inspected sources

| Source interface | Exact assessment |
| --- | --- |
| Wang (2006), Theorem 1 | A p-adic scalar first-order algebraic equation relating f(z) and f(z^rho), with M_0*n_0^2<rho^2, transcendental f, positive convergence radius and a nonvanishing elimination factor on the orbit, is required. The displayed Rudin equation is second order and contains R(z^4); no first-order algebraic equation with these hypotheses has been supplied. |
| Adamczewski--Faverjon (2018), Theorem 2.1 | The theorem is complex and assumes a regular singular system, a regular point and an admissible orbit. The p-adic conclusion is absent and regular singularity actually fails here. |
| Adamczewski--Faverjon (2023), Theorems 2 and 3 | These are complex lifting theorems for a regular algebraic point of a one-variable linear Mahler system. They remove the regular-singular restriction but do not state the required p-adic version. |

Projectivization gives a genuine scalar repair, but changes the
value that must be controlled. Put phi=S/R. Direct division of
the two system rows gives

```text
phi(z^2)=(1-phi(z))/(z(1+phi(z))).
```

This fits the algebraic-equation shape of Wang's Theorem 1 with
rho=2, n_0=1, Q_0(z,u)=z(1+u), Q_1(z,u)=u-1 and
M_0=2, so M_0*n_0^2<rho^2. The elimination combination
Q_0-zQ_1=2z is nonzero on the beta orbit. R and S have
integer coefficients and constant term 1, so both are 2-adic
units for |z|_2<1. Moreover 1+phi=2R(z^2)/R(z) is nonzero
there. Thus the required analytic and denominator guards at beta
are available for phi.

The function phi is not rational. If phi=A/B in lowest terms,
with A(0)=B(0) nonzero, its inverse equation represents it by

```text
(B(z^2)-zA(z^2))/(B(z^2)+zA(z^2)).
```

The two displayed polynomials are coprime: a common factor divides
both B(z^2) and zA(z^2), and B(0) is nonzero. Their common
degree is max(2deg B,2deg A+1), strictly larger than
max(deg A,deg B), a contradiction. This proves nonrationality;
functional transcendence is not inferred from it here.

Two obligations remain for this scalar repair: Wang requires
functional transcendence, and the original-source identity gives
rational R(beta), not algebraic phi(beta) or S(beta). Even a
proved transcendence theorem for phi(beta) would not contradict
that single rational value of R. A second-value bridge, with its
original-source and height costs, has not been supplied.

The held source records are
[[../library/wang_2006_padic_transcendence_mahler_values/_index|Wang's p-adic scalar theorem]],
[[../library/adamczewski_faverjon_2018_mahler_several_variables_i/_index|the regular-singular complex interface]]
and [[../library/adamczewski_faverjon_2023_nishioka/_index|the complex one-variable lifting interface]].
Only their stated hypotheses and scope are used in this comparison;
none is adopted as a p-adic lifting premise.

Faverjon and Poulet, *An algorithm to recognize regular singular
Mahler systems*, Mathematics of Computation 91 (2022), 2905--2928,
DOI [10.1090/mcom/3758](https://doi.org/10.1090/mcom/3758),
is the bibliographic reference for the regular-singularity algorithm.
Section 5.3 of the [author-hosted text](https://marinapoulet.github.io/Regular_Singular.pdf)
gives this Rudin system as non-regular-singular and
uses the inverse equation Y(z^2)=A(z)^(-1)Y(z), with second
component R(-z)=S(z); it is exactly the same system. The
following independent formal derivation makes the obstruction
available without relying on the paper's algorithm.

The source comparison uses the held transcriptions for Wang's
Theorem 1 and the two lifting interfaces, and the author-hosted
text for the Rudin example. A new page-image comparison of the
published Faverjon--Poulet paper is not supplied here. The author-hosted
text and the published article are not identified as the same artifact.
The formal
proof below, rather than an imported algorithmic verdict, supports
the failed regular-singularity hypothesis.

## Direct proof that regular singularity fails

Let K be the union of C((z^(1/d))) over positive integers d.
Showing that there is no gauge in GL_2(K) to a constant matrix
also excludes a convergent ramified meromorphic gauge. Since R(0)=
S(0)=1, the matrix

```text
G(z)=[[R(z),0],[S(z),1/(zR(z))]]
```

belongs to GL_2(C((z))). Direct substitution, using R+S=2R(z^2),
gives

```text
G(z)^(-1) A(z) G(z^2)=E(z),
E(z)=[[1,c(z)],[0,-2]],
c(z)=1/(z R(z) R(z^2))=z^(-1)+O(1).
```

Suppose E(z)Psi(z^2)=Psi(z)B for Psi in GL_2(K) and a
constant invertible B. For the nonzero bottom row w of Psi,
-2w(z^2)=w(z)B. The least Puiseux exponent on the two sides
is 2v and v, so v=0. Its constant row w_0 is a left eigenvector
of B with eigenvalue -2. Subtracting w_0 and applying the same
least-exponent argument shows w=w_0: a nonzero positive-order
remainder would again require 2v=v.

The determinant equation gives
-2det Psi(z^2)=det Psi(z)det B. Its least exponent is zero and
its leading coefficient gives det B=-2. The other eigenvalue is
therefore 1, distinct from -2. After a constant change of columns
take B=diag(1,-2) and w=(0,w_2), w_2 nonzero. If v(z) is
the top entry of the second column, then

```text
v(z^2)+2v(z)=-w_2*c(z).
```

The negative order of c forces the least exponent of v to be -1/2
and its coefficient there to be -w_2. Comparing the coefficients
at -1/2^j for every j>=1 forces

```text
[z^(-1/2^(j+1))]v=-2[z^(-1/2^j)]v,
```

since c has only integral exponents. All these coefficients are
nonzero. Their denominators are unbounded, impossible for one
Puiseux series. Hence the constant gauge does not exist.

**Standing and remaining input.** The formal obstruction is
author-derived and agrees with the inspected author-hosted example. The desired
p-adic lifting theorem for this irregular system has not been
identified in the inspected sources. This is not a theorem that no
such result exists. A lifting-based extension still needs characteristic
zero at the 2-adic place without regular singularity. The separate
[[theory/models_computation/L11190_rudin_value_height/_proof|paid value argument]]
settles the stated three-ratio specialization directly. It supplies no
general lifting theorem or arbitrary-native-word acquisition.
