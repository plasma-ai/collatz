---
name: theory/models_computation/fixed_source_rigidity/L11298_native_local_image_stabilization/_proof
title: "L11298: proof"
desc: "A prefix-count rank condition identifies the exact GE native 5-primary image lattice; infinite positive ordinary survival supplies eventual rank but no affordable horizon."
tags: []
sources: []
created: "2026-10-29T12:30:00Z"
updated: 2026-10-29T12:52:21Z
---

# L11298: proof

***

The same-source divisibility and original map are those of
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|L11295]].
The localization convention and full refund are those of
[[theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_index|L11297]].
Write c=a=115, h_odd=9 and rho=p/q. The actual chart gives
y0=106 modulo 115, and the recurrence preserves that class.
In particular y0 is a unit at 5.

## Containment in the index-25 lattice

For any integral row put sigma=sum lambda_r rho^r and
Phi=sum lambda_r y_r. The exact state expansion gives, in the
5-localized rationals,

    Phi-y0 sigma=(c/q)sum lambda_r T_r modulo 25.

Indeed every earlier digit has coefficient
(c/q)rho^(r-1-j), which is c/q modulo 25 because c is divisible
by 5 and rho=1 modulo 5. The original images are
u=a q^R sigma, v=9 q^(-k)Phi. Since a is also divisible by 5,

    u=[a q^(R+k)/(9y0)]v modulo 25.

The coefficient reduces to 10*3^(R+k) modulo 25: y0=1 modulo 5,
q=3 modulo 5 and (a/5)/9=2 modulo 5. This proves containment
for every integer kernel row, independently of the rank condition.

## Equality after localization

Full rank of [H,1,T] modulo 5 implies full rank k of H. Its
integer column image has index prime to 5. Therefore its saturated
integer kernel maps onto the kernel modulo 5: if H^t lambda_0=5w,
the absence of 5-torsion in the image quotient puts w in the
integer image, so lambda_0 can be corrected by 5 times an integer
row to an exact kernel row.

The two functionals sum lambda and sum lambda_r T_r are independent
on the modular kernel. Choose integral rows giving (1,0) and
(0,1) for these two functionals modulo 5. Since sigma=sum lambda
modulo 5, their (sigma,Phi) determinant has valuation exactly one
by the preceding expansion. Multiplication by a*9*q^(R-k)
adds exactly one further factor of 5. Their original-image
determinant has valuation two. All image determinants have at
least that valuation by containment. The gcd of image minors
therefore has valuation exactly two, proving the asserted
5-localized equality. The orientation varies only with R+k
modulo 4; its index is always 25.

## Eventual ranks at one ordinary source

Suppose rank[H,1,T]<k+2 for arbitrarily long prefixes. There are
only finitely many possible nonzero dependence vectors over F5,
so one gives

    sum_(i<k)b_i e_(r+i)+t T_r+b=0

for every r. A first difference gives the digit recurrence with
polynomial (X-1)sum b_i X^i+t. This polynomial cannot be zero
unless every b_i and t vanish; then b vanishes too. Its highest
nonzero coefficient determines the next digit from finitely many
previous digits. Binary values therefore make the word eventually
periodic. This contradicts
[[theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness/_index|the ordinary-source nonperiodicity argument]].
Thus the rank condition holds eventually for each fixed k.

Over F2, the k+1 digit columns e_r,...,e_(r+k) likewise eventually
have full rank. Add one row after this occurs; the last-coordinate
column delta_R is independent of them. The original images reduce
modulo 2 to lambda_R and sum lambda_r e_(r+k): the first follows
from the powers of q, and the second follows from
q^k Phi_k=p^k Phi_0 and y_j=e_j modulo 2. Saturated kernel lifting
then gives full two-dimensional original image modulo 2. The
integer image index is odd. On a finite prefix, the known parity
y_(r+k) can be used without assuming an extra guarded digit.

## Limits and exact controls

No bound on the first adequate R or on R/k was used. The
determinant argument proves existence, not an affordable lift.
Forty-two finite tests at six fixed native originals and k=2,...,8
verify the hypotheses and exact local index. Their largest first
tested (R+1)/k is 4, a finite calibration only.

The native nonzero class is essential: the other two commissioned
ratios have c0=0 and do not supply this unit-at-5 certificate.
The positive infinite 3/2 control has no such invariant modulo 5.
The signed 3x-1 and quinary cycles do not have this positive
native chart and ratio. Signed 0,-1 remain outside positive
survival. An affine image lattice of index 25 still need not
have a cheap guarded direction, as the exact price counterexamples
show; no eventual estimate is obtained from the index.

## Verification record

This statement, its complete written argument and the stated finite
computations are author-recorded. No independent verification or Lean
construction is claimed. The only external implementation dependencies
are the repository's integer/rational Python, python-flint and SymPy
environment; no external mathematical theorem is imported. The finite
checks are rerun by the command on the claim card and write only disposable
output. The remaining eventual source-price and whole-orbit consumer gaps
are not part of this theorem.
