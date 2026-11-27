---
name: theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_proof
title: "L11297: proof"
desc: "The entire affine gcd pays minimal coefficient clearing, and localized zero-image corrections have the exact real quotient infimum; attainment remains a separate question."
tags: []
sources: []
created: "2026-10-29T12:30:00Z"
updated: 2026-10-29T12:52:21Z
---

# L11297: proof

***

Use the complete original identity of
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|L11295]],
with h the chart denominator and K as in the statement. Write
W(lambda)=sum |lambda_r|y_r. The entire window cost is h q^R W;
its polynomial counterpart is within the factor 1+1/y0 proved there.

## Complete content refund

The rational original form at F(lambda)=(u,v) is
(u,2^K v-Nu). At coprime odd u,v it is primitive, since
gcd(u,2^K v)=1. If D clears lambda minimally, the cleared original
form is D times that primitive pair. Its complete gcd is therefore
exactly D. No restriction on the 2-part of D is needed: the
primitive value after the refund is explicitly 2^K v.

The cleared coefficient row is also primitive. If all its
coefficients had a common prime factor, that prime would divide D
by the image identity and would contradict minimal clearing.
The balanced normal parametrization in L11288 has odd denominators
automatically; that fact is not an extra axiom for higher-dimensional
unbalanced fibers. Merely having contact, without the checked exact
primitive image, would not justify preserving K after an even refund.

## Localization and density

The possible localized integral images are precisely J_S by
definition of localization. Choose one lift lambda_0 of z in
L tensor Z_(S). The integer kernel of F within L spans its real
kernel, since all equations are rational. Choose integer spanning
vectors nu_i. For a prime ell outside S, Z[1/ell] is dense in R;
therefore lambda_0+sum t_i nu_i, t_i in Z[1/ell], is dense in
the entire real fiber. Every such vector stays localized at S.

W is continuous and coercive because all y_r are positive. The
real constrained minimum exists and equals the localized infimum.
Its finite linear-program description has rational data and hence
a rational basic optimum. A protected prime in that rational
optimum can prevent localized attainment. A positive-dimensional
optimal face may instead contain localized points; these cases
must be checked rather than inferred from one returned vertex.

This argument pays coefficient clearing using the exact full affine
gcd; it does not give an upper bound on the real quotient norm.
It also does not solve the existence or price of a prescribed
inhomogeneous contact correction before the fiber is constructed.

## Native modular guard

At p=243,q=128,a=c=115,h=36, every state satisfies
y_r=106 modulo 115. For an integer row lambda^I,
Phi(lambda^I)=106 sum lambda^I_r modulo 5. If the sum is a
unit, so is the integer original value h q^R Phi; its full gcd
is prime to 5. After full normalization the coefficients are
5-integral and v is a unit at 5. Conversely, a 5-integral lift
with v a unit clears by D prime to 5, has Phi(lambda^I) a unit,
and therefore has unit coefficient sum.

The complete guarded family thus uses S={5}, v a unit at 5,
and coprime odd u,v. An optional odd-clearing family uses S={2,5}.
If F(L) has odd index, the integral image lattices for these two
localizations coincide. Their infima agree by density, although
their attainment may differ. The unrestricted rational family
has an attained real optimum. Its minimum over odd images is
primitive, since dividing a common odd divisor lowers the cost.
The same reasoning applies to the guarded family, whose common
divisor is automatically prime to 5.

## Exact finite optimization and lower certificates

Suppose the window matrix has rank k and a row basis B for L,
with M the matrix of its two original images. Let Y=diag(y_r).
The real weighted l2 quotient at image z has squared norm

    z^t Q z, Q=(M^t (B Y^2 B^t)^(-1) M)^(-1).

This is a lower bound for the square of the l1 quotient. Both
matrices are positive definite where inverted. Exact Gauss
reduction gives a unimodular integer basis with reduced Gram
matrix ((a,b),(b,c)). A known feasible l1 price T confines every
possible better image, in reduced coordinates (x,z), to

    |x|<=sqrt(T^2 c/(ac-b^2)),
    |z|<=sqrt(T^2 a/(ac-b^2)).

Floors of these rational square bounds give an exhaustive finite
rectangle. At each image, the l1 program has k+2 equality rows
and admits a basic optimum supported on at most k+2 positions.
Enumerating every invertible support and comparing its exact
rational cost gives the minimum. To see why a basic optimum exists,
start with a minimizing row. If more than k+2 coordinates are nonzero,
their equality columns are dependent. A kernel perturbation supported
there preserves all constraints. Until a coordinate reaches zero, the
l1 objective is linear in the perturbation parameter. Choose the
nonincreasing direction and reach that boundary; minimality makes
the objective constant. Repeating reduces the support to independent
columns, which extend to an invertible support. The congruence conditions come
from the image HNF and localization, not from a coefficient box.

The basis enumeration also identifies all optimal vertices. A
unique vertex with a forbidden denominator proves nonattainment
only after every minimizing integral image is considered. The
[[theory/models_computation/fixed_source_rigidity/L11299_native_guard_price_obstructions/_index|finite native price obstructions]]
carry exact examples of this distinction and all enumeration bounds.

The reduction applies to the genuine infinite 3/2 control. At N=1,
R=5,k=3, the exact lift at (u,v)=(1,1) clears to
(-161,-161,161,0,-475,322), with entire gcd 8, primitive form
N+255 and window cost 34520>256. Its full even refund is paid.
Thus the quotient construction alone supplies no exclusion.

## Verification record

This statement, its complete written argument and the stated finite
computations are author-recorded. No independent verification or Lean
construction is claimed. The only external implementation dependencies
are the repository's integer/rational Python, python-flint and SymPy
environment; no external mathematical theorem is imported. The finite
checks are rerun by the command on the claim card and write only disposable
output. The remaining eventual source-price and whole-orbit consumer gaps
are not part of this theorem.
