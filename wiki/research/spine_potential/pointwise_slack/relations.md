---
name: research/spine_potential/pointwise_slack/relations
desc: |
  Persistent integral relations, exact quotient denominators, and the scoped cost of paying full lifts.
tags: []
sources: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# research/spine_potential/pointwise_slack/relations

[[research/spine_potential/pointwise_slack/_index|Path model and sketch]]

All notation is as on the owner page. The exact first-change and
quotient formulas are proved in
[[theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts/_index|L8841]].
This page tests what those formulas can and cannot supply.

## Persistent old relations defeat a global first-minimum inference

The relation (C_0/g,-3^D_0 M/g,0,...,0), g=gcd(M,C_0), has fixed
height under every extension. All preceding leaves acquire the same
extra power of three. Therefore the shortest integral relation has
a fixed upper bound, while on a hypothetical target path

```text
(n+1)H_n>=X/d_n>=2^N, H_n=max_i(x_i/d_n).
```

Since N/n tends to infinity, H_n^(1/n) tends to infinity. A
lower bound of that average scale for the global first minimum is
incompatible with prefix persistence. The valid first-change bound
is at the first change of the chosen relation, not at every later K.

An actual finite family isolates the issue without assuming an
infinite path. For fixed h>=2 choose one M prime to six satisfying

```text
3^(2h)M+3^h+2^h = 2^(2h) mod 2^(2h+1).
```

The odd residue exists by inversion; add its modulus once if it is
divisible by three. The two unit-toll edges with (D,K)=(h,h),(h,h)
give positive banks prime to six. Now replace the second D by
h+t*2^(h-1). The order of three modulo 2^(h+1) is 2^(h-1), so
the second bank remains odd and integral for every t>=0. Both floors
hold. The source and first bank are fixed, the relation
(1,-3^h M,0) is fixed, and the primitive leaf height tends to infinity.
This refutes a generic average-scale lower bound in the segment
class without an envelope. The required envelope constant grows
with t, so the family does not refute the target or U.

The retained slow path also has the exact relation
(-71,23068601,5620446,0,...,0). It is certified directly at the
4,8,16,32-edge prefixes. Its log sup height is about 24.4594.
Reduced-basis experiments only supply a short row, not a certificate
that it is shortest.

## Removing old relations loses integer lifting information

The j-th quotient has integer index
q_j=3^D_(j-1)d_(j-1)/d_j and orthogonal projected length
ell_j=q_j ||V_j||/||V_(j-1)||. The second slow-path edge has
D=2,K=25,q_2=9, with log ell_2 about 3.169925, less than K-1=24.
This exact rational-square comparison refutes transferring the
integral first-change bound to a real projection.

Put u=V_(j-1)/g_(j-1), Q=sum u_i^2, t=2^B_(j-1)C_(j-1)/d_j.
The projected lift is (-t*u/Q,q_j). Its exact denominator
L=Q/gcd(Q,t) is prime to six for j>=2, by L8841. On the second
slow-path edge log Q is 98.267675, log L is 97.267675, and the
primitive projective height has log 100.437600. At edge 256 the
corresponding latter two figures are 33736.511790 and 33850.629090.
These are diagnostics of exactly recomputed integers. The missing
cost is not confined to powers of three.

A scalar rescaling cannot reduce complete height. For rational v,
H(v)=max_i|v_i|_infinity product_p max_i|v_i|_p is invariant under
a common nonzero scalar, by the rational product formula. On the
first slow-path edge, (38357/3^31,-1) has real norm one but three-adic
norm 3^31. Stripping different factors from different coordinates
instead changes the relation and owes the changed coefficients.

## What the quotient index forgets

A same-clock control uses source one and every D,K of the slow path.
At each edge let r be the least nonnegative residue of
2^K-3^D m modulo 2^(K+1). Add that modulus if 3 divides r, then
set C=r+3*2^(K+1). All banks are positive integers prime to six.
Every floor fails, but the same envelope c=20 holds at every prefix,
as checked exactly from the recipe and retained clocks. Both index
flags are identically q_j=3^D_(j-1), whereas

| Quantity | Floor path | Large-toll control |
| --- | ---: | ---: |
| N, E | 10769, 10715 | 10769, 10715 |
| Lambda | 2638.561320 | -752.335803 |
| log kernel covolume | 16982.873195 | 16982.877544 |

This defeats recovery of the toll statistic from the quotient-index
flag alone. The control is not a floor path, and does not refute an
argument that uses those individual floors again. Under the floors,
log(||V_n||/x_0)<=log(X/x_0)=R_n=o(n), so quotient volume itself
mostly retains the leading ternary height.

## Scoped cost of r independent integral rows

Suppose a method pays Price=sum_(l=1)^r log ||a^(l)||_infinity for
r independent integral relations. Put their integer row lattice in
right-pivot Hermite form by unimodular row operations. If the distinct
last nonzero positions are j_1,...,j_r, each pivot is divisible by
q_(j_l). The minor in those columns has absolute determinant at least
product_l q_(j_l), unchanged by the row operations. Hadamard on that
r-by-r minor therefore gives

```text
Price >= sum_l log q_(j_l)-(r/2)log r
      >= (log 3)*(sum of the r smallest D_i)-(r/2)log r.
```

A weaker integer-certified version using log3>3/2 and
log r<=ceil(log(n+1)) gives, on the 32-edge slow prefix, lower
prices 352.5 at r=16 and 765 at r=24, versus allowance
.01log X+.02N<37.41. At n=256,r=128,192 the lower prices are
3369 and 7869, versus allowance less than 385.21. A full basis also
costs at least log(||V_n||/d_n)-(n/2)log(n+1).

These bounds rule out an affordable price in the stated full-row
cost model. They do not rule out shared denominators, few selected
relations, or a different arithmetic theorem. The
[[research/spine_potential/pointwise_slack/blocks|shared-boundary
calculation]] tests such a repair and retains its complete cost.

## Evidence, controls and surviving gap

The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]]
replays the fixed-source family at h=2,4,8,16 and t=0,1,2, certifies
saturated kernels and reduced rows, reconstructs the large-toll
control, and checks the exact projected denominators. Polynomial
controls retain paid entry and return and their actual floor failures.
Native minus and five use their actual signs and multipliers.

Paying full integral lifts restores a leading linear height. This
leaves the uniform arithmetic estimate open; it is not a refutation
of that estimate. The next obligation is to justify a shared arithmetic
price using the individual tolls and actual boundary banks, beyond
identities for a lattice or its volume.
