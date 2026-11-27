---
name: theory/g0_cycles/L1136_unit_offset_pair_supplier/_transport
desc: >-
  Exact normalized-anchor forcing and the elementary classification of synchronous homogeneous unit-offset transport.
tags: []
sources: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:05:22Z
---

# theory/g0_cycles/L1136_unit_offset_pair_supplier/_transport

***

Write N_i^eta=rho_i+eta D=s_i^eta c_i^eta, where c_i^eta=p6(N_i^eta)
is positive and s_i^eta is its signed smooth factor. Zero anchors are
omitted. For eta,eta' in {-1,1}, the recurrence 2^e_i rho_(i+1)=3rho_i+D gives exactly

    2^e_i s_(i+1)^eta' c_(i+1)^eta'
       =3s_i^eta c_i^eta+D(1+2^e_i eta'-3eta).                 (10)

Thus retaining the removed factors repairs the algebraic bookkeeping;
the boundary term is not an information-loss artifact. For the raw affine
residual R=x_i-v x_j+eta, with v a nonzero signed smooth unit, advance
both phases by one and put v'=v 2^(e_j-e_i). Then

    2^e_i R'=3R+B,
    B=1-v+2^e_i eta'-3eta.                                    (11)

Division by the new signed smooth factor preserves H and keeps the
comparison inside the normalized affine family. It does not remove B.
The norm-preserving homogeneous case requires

    v=1+2^e eta'-3eta.                                        (12)

Here is the complete list with v nonzero and a signed 2,3-unit:

| e | eta | eta' | v |
| --- | ---: | ---: | ---: |
| 1 | -1 | -1 | 2 |
| 1 | -1 | 1 | 6 |
| 1 | 1 | -1 | -4 |
| 2 | -1 | 1 | 8 |
| 2 | 1 | -1 | -6 |
| 2 | 1 | 1 | 2 |
| 3 | -1 | -1 | -4 |
| 3 | -1 | 1 | 12 |
| 3 | 1 | 1 | 6 |
| 4 | -1 | -1 | -12 |
| 4 | 1 | -1 | -18 |
| 5 | -1 | 1 | 36 |

This is an unbounded elementary classification, not a cutoff assertion.
For e>=3, the four cases reduce after removing their exact powers of two
to 2^n-1=3^b or 2^n+1=3^b. For the minus equation, odd n gives b=0
and n=1 by reduction modulo 3. For even n, the two odd factors
2^(n/2)-1 and 2^(n/2)+1 have gcd one and are both powers of three, so
the smaller is one; this gives n=2,b=1. For the plus equation, n=1
gives b=1 and n=2 fails. At n>=3 reduction modulo 8 makes b even.
The consecutive even factors 3^(b/2)-1 and 3^(b/2)+1 are powers of two
with gcd two, hence are 2 and 4; this gives n=3,b=2. Directly checking
e=1,2 completes the table. In particular e>=6 has no continuation.
The allowed v=0 cases, if one separately tracks an anchor alone, are
eta=eta'=1,e=1 and eta=eta'=-1,e=2; they create no new pair comparison.

There is also a complete periodic classification for this synchronous
homogeneous model. The sign and 3-adic valuation of v are invariant
because v'/v is a power of two. If v>0, eta cannot change from +1 to -1;
if v<0, eta cannot change from -1 to +1. Hence eta is constant on a
periodic path. With eta=+1, the table gives e=2,v=2 or e=3,v=6; the
invariant 3-valuation forces a constant e. With eta=-1, the positive
case forces e=1,v=2, and the negative case forces either e=3,v=-4 or
e=4,v=-12, again constant. These are all possibilities. Independently,
a closed homogeneous residual has

    R=(3^K/2^A)R,

so R=0 when D!=0. The positive constant words have states 1,1/5,1/13;
the e=1 word has state -1. This classification concerns synchronous
advance with one literal offset at each phase, not every asynchronous
or higher-support transport.

The counterwords J, V, W and Z contain letters e=6. They already lie
inside the qualified P-free test domain. Thus the proposed homogeneous
closure cannot pass these concrete tests. Keeping the exact forcing (11)
is necessary, but the owning counterexample shows that no choice of such a
transfer can prove a U certificate for every P-free word.
