---
name: theory/g0_cycles/L2671_two_tail_fifth_absorption/_proof
desc: "Two full-mode block substitutions absorb the fifth on tails two and three with an explicit strict maximum contraction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2671_two_tail_fifth_absorption/_proof

***

Apply [[theory/g0_cycles/L2663_paired_one_run_descent/_index|L2663's full paired smoothing]]
with multiplier Gamma_1=4(Y^2+8)/(Y^2(Y+2)). It sends the two source
blocks to B squared and B squared followed by 2, where B=21. Its
intermediate boundary law is y-b=(68/45)(x-b); no intermediate
integrality is assumed.

For a word R set

```text
Phi_R=(8-Y^2)*rho_R-(Y+4)*(2^sum(R)-Y^len(R)).
```

The direct identities Phi_(B squared)=0, Phi_(B squared 2)=-512 and
Phi_12122=-2(256+64Y-Y^5) give the full second multiplier
Gamma_2=(256+64Y-Y^5)/256. The cyclic cocycle proves the displayed
composite Gamma on every source mode. Since Gamma_2(3)=205/256 and
the background center is -7, composing the boundary laws gives
z=(697x-1039b)/576. Its denominator divides both 576 and the odd
literal determinant D, which is prime to six. Thus it is integral;
cyclic rows give odd integrality at every phase, and b,D>0 give
positivity.

For rank, put u=x-b>0 at a source block start. The source peak is
(9/4)u+(7/2)b. The target starts at (697/576)u-(19/32)b. Propagate
this affine pair through 2121 or 12122, including the endpoint. Each
target pair (a,d) satisfies a<=(697/768)*(9/4) and
d<(697/768)*(7/2). These finite rational inequalities follow directly
from (a,d)->(3a/2^e,(3d+1)/2^e) and are replayed in `tail_pair.py`.
Every target state is therefore strictly below 697/768 times that
block's source peak, hence below 697M/768. The positive target word
is nonconstant and its primitive period is at most K.

The [[research/g0_cycles/trace_integrality/segment_filters/two_tail_absorption|two-tail construction and fixtures]]
include an E=725 source with denominator-five intermediate, coprime
counts and odd-gcd counts. The infinite statement is the full algebra
and rank argument, not an inference from these fixtures.
