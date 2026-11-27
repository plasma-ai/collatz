---
name: theory/g2_divergence/L10294_joint_endpoint_reset_kernel/_proof
title: "Joint endpoint reset and failure of displacement compression: argument"
desc: "A two-endpoint kernel retains the exact native reset and source; an actual full-pd source defeats compression to displacement and endpoint parity."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Joint endpoint reset and failure of displacement compression: argument

***

The native map is T_(a,c)(x)=x/2 for even x and (a x+c)/2 for odd x.
The identity is coefficientwise:

    R2 K_(l,N)=sum_(1<=t<=N-l)z^(x_t)w^(x_(t+l)).        (1)

Adding the original head (n,x_l) gives K_(l,N+1). The constant D-channel
correlation N-l simultaneously increases by 1. There is no replaced
source or terminal deletion.

For an endpoint 2x the reset exponent is x, and for 2x+1 it is
ax+(a+c)/2. Apply this rule to both factors of each parity term and then
put (z,w)=(u^-1,u). The displayed four-term formula follows. In particular
the mixed-parity terms evaluate E10 and E01 off the original diagonal.

The source 19 has the complete eventual orbit

    19,29,44,22,11,17,26,13,20,10,5,8,4,2,1,2,1,... .

Every depth d_t=v2(x_t+1) is at most 2, and d_0=2. Therefore
 d_h<=d_0+floor(2h/3) for all h>=0, so 0 is full pd. Direct reset gives
(19,22)->(29,11) and (17,20)->(26,10), proving the claimed discrepancy.
The states through these rows and their resets are distinct; the witness
is not created by repeated visits in the final cycle.

Preserving both endpoints repairs this information loss but does not
supply a weighted determinant estimate. Two exact distinct-prefix checks
make the limits of a simpler norm proposal explicit:

| original data | pair norm squared before/after reset | diagonal norm squared before/after reset | after head reinsertion |
|---|---:|---:|---:|
| n=37, N=15, l=2 | 13 / 13 | 17 / 21 | 22 |
| n=10075, N=54, l=24 | 30 / 30 | 32 / 30 | 33 |

Here the norm of a polynomial is the sum of squared Fourier coefficients.
The table disproves both proposed directions of universal monotonicity of
the unweighted diagonal collision norm under reset. It does not refute a
signed estimate which keeps the true density, both mixed evaluations and
the source head. A row-dependent union of all native offset images also
retains the witness; a single compressed offset coefficient does not.
