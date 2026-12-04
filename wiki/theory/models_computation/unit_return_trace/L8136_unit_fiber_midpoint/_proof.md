---
name: theory/models_computation/unit_return_trace/L8136_unit_fiber_midpoint/_proof
title: "Native unit-fiber midpoint and lower-half lattice — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Native unit-fiber midpoint and lower-half lattice — proof

***

Use the native fiber notation of L8120, with production three, even thresholds Q_i>=2 prime to three and D=prod Q_i-3^r>0. Put b=Q-1, x=L^(-1)1. A fiber is ordered by positive integer difference scripts; each is a path whose top is its unique recurrent representative.

The stable complement F(c)=b-c sends class kappa to 2[1]-kappa, since b=L1+2*1. D is odd, so the only self-paired class is [1]. All thresholds are even, hence F has no fixed stable vertex. The self-paired fiber therefore has even cardinality, and F reverses it. The native complement G has the unique fixed point 1. Since the immediate-lower operation is GF, the edge from F(1)=Q-2 to 1 is its central edge; its script is 1. Thus 1 is the lower central vertex.

If x is integral, [1]=0, the top is b and the bottom is 0. Their difference is L(2x+1), so F acts on the script coordinate by z -> 2x+1-z. The scripts in the lower half from 1 to 0 sum to x. These conditions are necessary but not exclusive to genuine dyadic thresholds.

## The moment contains no independent condition

Write Phi(t)=t-Lh(t) for native t in {0,1,2}^r and h=sum_t h(t). The transient sum is 3^r*1-Lh; the full stable-box sum is (prod Q)*b/2. Hence the recurrent sum satisfies

    2 sum_recurrent c-D*b=3^r*(b-2*1)+2Lh
                          =L(3^r*1+2h).

The final vector is precisely the sum of all native edge scripts 1+h(t)+h(2*1-t). This identity precedes the condition [1]=0. It holds in the corresponding form for every odd production, and therefore cannot supply a separator.

## Literal lower-half lattice

A stable state at or below 1 in this fiber is c=1-Lz with z>=0 integral. Stability is equivalent to

    z_i=floor((3z_(i-1)+1)/Q_i).

Positivity of L^(-1) gives z<=x. The strict total ordering of scripts shows that the number of such states is at most 1+min_i floor(x_i). The maximal script z_* gives the bottom c_*=1-Lz_*. It is zero exactly when x is integral. This preserves the original unit input.

The shortcut z_*=floor(x) is false at Q=(8,2,2): x=(19,31,49)/5, while componentwise floors give the unstable state (4,-2,1). The maximal script is (3,5,8), giving bottom (1,0,0). At Q=(8,2), the maximal script is zero and the bottom is (1,1). For threshold ten the bottom is zero; there are 14 lower-half vertices. No contradiction follows from the count bound.

The evidence constructs every profile up to cyclic rotation with 1<=r<=7, 1<=a_i<=7, sum a_i<=13 and 2^(sum a_i)>3^r: 992 profiles. It independently counts the [1] lattice fiber, verifies its midpoint and the moment identity, and checks the original production-five and threshold-ten fixtures. The upper bound a_i<=7 is part of this finite scope. The theorem itself is proved by the fiber argument, not extrapolated from that test.
