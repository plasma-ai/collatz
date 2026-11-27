---
name: theory/models_computation/L5200_finite_carry_cylinder/_proof
desc: "Telescoping the finite tiles recovers the original integer map; descending antidiagonals recovers digits and labels."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# theory/models_computation/L5200_finite_carry_cylinder/_proof

The notation and finite-support hypothesis are those of
[[theory/models_computation/L5200_finite_carry_cylinder/_index|L5200]].
All time subscripts are taken modulo p.

Multiply the tile equation by 2^j and sum over 0<=j<J. Cancellation of
the internal carries gives

    a_t sum_(j<J) b_(t,j)2^j + s e_t
      = 2 sum_(j<J-1) b_(t+1,j)2^j + 2^J c_(t,J).

Take J above the common support of the digits and carries, and define
n_t=sum_(j>=0)b_(t,j)2^j. This gives
2n_(t+1)=a_t n_t+s e_t. Since e_t=n_t modulo 2, the map is literal.

Conversely, suppose nonnegative integers n_t satisfy that map. Expanding
the identity in binary gives the unique carries

    c_(t,0)=s e_t,
    c_(t,j)=floor((a_t(n_t mod 2^j)+s e_t)/2^j),  j>=1.

Indeed the low J-column identity above forces this quotient: its other
right-hand term is the unique even remainder in [0,2^J). The quotient
formula then gives every tile by subtracting adjacent low-column
identities. For sufficiently large j its numerator is 2n_(t+1)<2^j,
so the carry is zero. This also handles negative s: the full row value
is nonnegative by hypothesis, even if some low carries are negative.

For (m,s)=(3,1), even rows have only zero carries, c_(t,1)=2e_t, and
every carry with j>=1 lies in {0,1,2}. The last assertion follows from
0<=3(n_t mod 2^j)+1<3*2^j in odd rows. If all labels are below 2^L,
the digits vanish from L and the carries from L+1.

Put D_u(j)=c_(u-j,j), j>=1, and A_u(j)=b_(u-j,j), j>=0.
The tile at (u-j,j), reduced modulo 2, says
A_u(j)+D_u(j)=A_u(j-1) modulo 2. The multiplier disappears because
it is odd. Descending from the actual zero top yields

    A_u(j)=sum_(h>j) D_u(h) modulo 2.

In particular, e_u=sum_(h>=1)D_u(h) modulo 2.

For label reconstruction let q_(t,j)=floor(n_t/2^j).
Subtract the low-column identity from the full row identity to obtain

    q_(t+1,j-1)=a_t q_(t,j)+c_(t,j).

Start at q_(u-J,J)=0 above the largest label, and iterate this equality
down the antidiagonal. Its successive constant terms give

    n_u=sum_(j>=1) D_u(j) product_(i=1 to j-1) a_(u-i).

Both sums are finite because of the zero high boundary. Without that
boundary the same local tiles can hold for rational 2-adic cycles; the
finite telescoping and terminal reconstruction would not follow.
