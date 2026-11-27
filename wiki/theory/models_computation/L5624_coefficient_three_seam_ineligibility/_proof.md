---
name: theory/models_computation/L5624_coefficient_three_seam_ineligibility/_proof
desc: "Dyadic obstruction and exact finite eligibility range."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# theory/models_computation/L5624_coefficient_three_seam_ineligibility/_proof

***

First take t=1. For odd n>=3 the number 2^E-3^n+1 is 6 modulo 8,
so cannot be a power of two. For even n>=4 suppose it is 2^b.
Since b<E, reducing modulo 3 forces E even and b odd. Moreover

    b=v_2(3^n-1)=2+v_2(n),

by repeatedly factoring 3^(2s)-1 and reducing the remaining odd
factor. Thus 2^b<=4n. But

    (2^(E/2)-3^(n/2))(2^(E/2)+3^(n/2))=2^b-1

is a product of positive integers, at least 2*3^(n/2)+1>4n-1.
This is a contradiction. When n=2 the equation becomes
2^b(2^(E-b)-1)=8, forcing b=3,E=4. Since a_1>=1, the strict
condition b<a_2 is impossible. This proves the all-length unit-shift
obstruction.

For integer t>0 a necessary condition is D<=2^b-1, while
b<a_n and every other a_i>=1 imply b<=E-n. Let E_0 be the least
integer with 2^E_0>3^n. For E>E_0 one has D>2^(E-1), whereas
2^b-1<2^(E-n)<=2^(E-2). Thus only E=E_0 needs testing for each n.

The retained exact computation successively multiplies by 3 to obtain
3^n, uses its integer bit length for E_0, and checks

    2^E_0-3^n >= 2^(E_0-n)

for every 2<=n<=10000. Each inequality excludes every positive t and
every allowed b at that remaining E. Together with the preceding
all-larger-E argument this proves exactly the finite-length conclusion.
There are no floating logarithms or tested-orbit assumptions in this
reduction. Repeating the eligibility calculation with m=5 admits
n=3,E=7,D=3,b=2,t=1, the actual control transfer.

For unrestricted n the inequality is unproved here. Establishing it,
or another exclusion of this divisor condition, would close only this
particular return operation. The source cycle itself is not refuted
when this decoder fails.

**Verification record.** The first conclusion has the elementary
author-recorded proof above. The second is a finite exact computational
claim; run the shared evidence entry point to replay its entire range.
No independent review or kernel verification is claimed.
