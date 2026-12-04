---
name: theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_proof
title: "Arithmetic densities with literal height boundary — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Arithmetic densities with literal height boundary — proof

***

## 1. Construction independent of the finite orbit graph

Let m be 3 or 5 and let sigma be +1 or -1. At precision k, put N=m^k.
Choose independent positive integers a with probabilities p_a=2/3^a. Starting
at precision zero, apply the affine maps

    z -> (m z + sigma)/2^a (mod m^k).

After k maps the residue is independent of the initial residue: the coefficient
of the initial value is divisible by m^k. This defines a probability mu_k on
Z/m^k. Write h_k(y)=m^k mu_k(y mod m^k), with h_0=1.

Equivalently, without probability terminology,

    h_k(y) = 6 sum_{a>=1, 2^a y == sigma (mod 3)}
                   3^(-a) h_{k-1}((2^a y-sigma)/3)                 (1)

for m=3. For general m the coefficient 6 is 2m and the congruence is modulo m.
The argument of h_{k-1} is taken modulo m^(k-1). Each mu_k has total mass one;
the laws are compatible under reduction of precision. These facts follow either
from the affine construction or by summing (1). In particular, this construction
does not solve a finite Collatz graph, assume its acyclicity, or count its fixed
points as its definition.

For m=3,5 the powers of 2 enumerate the units modulo m^k. The elementary lifting
identities v_3(4^(3^j)-1)=j+1 and v_5(16^(5^j)-1)=j+1 prove the assertion from
the orders 2 and 4 at the primes. Put P=(m-1)m^(k-1) and list y_j=2^j mod m^k.
If the preceding probability numerators have common denominator d, put

    f_j = old[(y_j-sigma)/m] if y_j == sigma (mod m), and 0 otherwise;
    S_0 = sum_{a=1}^P 3^(P-a) f_a;
    S_(j+1) = 3 S_j - (3^P-1) f_(j+1).

The new probability at y_j is 2 S_j / (d(3^P-1)); at multiples of m it is zero.
This is a cyclic geometric convolution, not elimination of an orbit graph.
`wiki/research/models_computation/unit_return_trace/arithmetic_boundary/evidence/util/density.py` checks exact normalization; `wiki/research/models_computation/unit_return_trace/arithmetic_boundary/evidence/util/density_controls.py` also checks the
direct finite geometric sum and compatibility of successive precisions.

### Literal positive integer meaning

For a positive odd integer y and sigma=+1, every integral inverse branch

    n=(2^a y-1)/m

is a positive odd integer and satisfies v_2(mn+1)=a. Thus evaluating (1) at an
ordinary positive odd integer is an exact weighted count of genuine integer
preimages. No representative of y modulo m^k replaces its ordinary height.

For a rational y with fixed denominator d prime to 2m the residue construction also makes sense, and accepted inverse branches stay in the rational lattice with denominator d. They need not stay positive: for production three the accepted inverse steps 5/7 -> 1/7 -> -1/7 have exponents 1 and 2. Thus the full residue density at a positive rational point need not be a count of positive paths. The positive-path packing estimate of [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_proof|L8130]] extends to the mesh-1/d lattice with an extra constant d only after paths are restricted to remain positive. This does not identify that restricted series with the full rational residue density. Nor does clearing denominators make a rational unit return integral: it changes the original input from 1 to d.

## Exact precision and ordinary-height boundary terms

For this subsection specialize to m=3, sigma=+1 and write T(n)=oddpart(3n+1). Fix beta>0 and an odd cutoff N>=3. Put s=log_2(3), lambda=3^s/6, g_K(y)=G_K(y)/(y+1/3)^s and c_y=beta*(3+1/y)^s/6. Here P is the positive integer inverse operator in (1), and H is an odd integer at least N.

Let G_K=sum_{j=0}^K beta^(-j)h_j. This is a periodic arithmetic function, computed
at full precision, not an alleged infinite certificate. Its exact residual is

    P G_K=beta(G_K-1)+beta^(-K)h_(K+1).                       (5)

For U_H={odd n: N<=n<=H, 3 does not divide n}, define P_H by retaining only its
literal integer predecessors. Let B_(K,H)=(P-P_H)G_K. It includes lower and upper ordinary-height exits as well as excluded multiples of three and is nonnegative. For y in U_H,

\[
 g_K(y)-\sum_{\substack{n\in U_H\\T(n)=y}}g_K(n)
 =\frac{(1-c_y)G_K(y)+c_y(1-\beta^{-K-1}h_{K+1}(y))}{(y+1/3)^s}
  +\frac{\lambda B_{K,H}(y)}{y^s}. \tag{6}
\]

This identifies the unresolved sign: the precision remainder is not known to
vanish or to be dominated by the height exits.

For a fixed old target y, height doubling gives the explicit arithmetic law

\[
 B_{K,H}(y)-B_{K,2H+1}(y)
 =6\sum_{\substack{H<n\le2H+1,\ n\in U_{2H+1}\\3n+1=2^a y}}
       3^{-a}G_K(n). \tag{7}
\]

There is at most one new predecessor: integral inverse branches have a fixed
parity of a, hence successive possible values of 2^a differ by a factor four;
the interval 3H+1<2^a y<=6H+4 has ratio less than four. This argument uses the
full integer value, not a reduced source label. `wiki/research/models_computation/unit_return_trace/arithmetic_boundary/evidence/util/density_boundary.py` checks
(5)-(7) exactly at K=4 for H=255,1023,4095,16383, including nonnegativity of the
entire boundary B, which is independently available from the exact residual (5).

The pair 25,19 has inverse exponent a=2, since 3*25+1=4*19. At K=4 the exact
arithmetic values already satisfy G_K(19)>G_K(25); the positive denominator
factor then gives g_K(19)>g_K(25). The original exit-time correction still has
w_H(25)-w_H(19)=1 for H>=29, as the literal quotient proves. The new
g is a nonunique incoming supersolution candidate, not a replacement claim
about the unique w.
