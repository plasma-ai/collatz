---
name: theory/models_computation/L5112_no_affine_burst_rank/_proof
desc: "The actual path from 41 to 167 raises run length at fixed unit, contradicting a bounded-below affine descent function."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# theory/models_computation/L5112_no_affine_burst_rank/_proof

***

For n+1=2^k u, the k consecutive odd shortcut steps end at 3^k u-1.
Remove its factors of two to obtain P(n). Directly:

| Start | Odd steps | Even exit | Halvings after exit | P(start) |
| --- | --- | --- | --- | --- |
| 41 | 1 | 62 | 1 | 31 |
| 31 | 5 | 242 | 1 | 121 |
| 121 | 1 | 182 | 1 | 91 |
| 91 | 2 | 206 | 1 | 103 |
| 103 | 3 | 350 | 1 | 175 |
| 175 | 4 | 890 | 1 | 445 |
| 445 | 1 | 668 | 2 | 167 |

The endpoints are 41+1=2*21 and 167+1=2^3*21. Strict decrease of
A(u)k+B(u) along this genuine path gives

    A(21)+B(21)>3A(21)+B(21),

so A(21)<0. But every 2^k*21-1 with k>=1 is a positive integer, and the
resulting values A(21)k+B(21) tend to minus infinity. This contradicts the
assumed lower bound on that ray. If each burst is charged at least one unit,
the stronger quantitative inequality is A(21)<=-7/2.

For the second address, 21=3*7, so the endpoints have (j,v)=(2,7) and
(4,7). The same path forces C(7)<0, or C(7)<=-7/2 under unit decrease.
Every positive j occurs on the v=7 ray, using n=2^j*7-1, so its lower bound
fails too. Both assertions follow.

The argument more generally excludes any rank nondecreasing in k along the
u=21 ray, or nondecreasing in j along the v=7 ray. It does not exclude a
nonlinear function that has a finite decrease between these endpoint
addresses and is bounded below elsewhere.

The 3x-1 control bursts 5->5 and 17->41->17, and the 5x+1 bursts 13->13
and 17->27->17, directly exclude any strictly decreasing rank on their
cycles. No step of this obstruction is a proof of convergence for a control
or for 3x+1. Integrality is used in the actual seven-burst trajectory and in
the infinite family of positive integer starts on its fixed-unit ray.
