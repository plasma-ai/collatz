---
name: theory/g2_divergence/L4762_moving_centre_envelope/_proof
title: "Proof: Exact moving-centre valuation envelope"
desc: "The infinite orbit of the two-block fixed centre has a finite greedy evaluation on positive integers, an exact time penalty and a charged height inequality."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# Proof: Exact moving-centre valuation envelope

***

All c_w are at most -4, have dyadic denominator, and are 2 modulo three.
Writing the affine data as 2^T*f_w(x)=3^O*x+E gives

```text
c_w=(E-4*3^O)/2^T.
```

The empty word contributes A(z)=v_3(z+4). Split every other word by
its last letter d. When g_d(z)=2^d(2z-1)/3^d is integral,

```text
v_3(z-f_d(c))=d+v_3(g_d(z)-c).
```

When it is not integral, the left valuation is r(z)<d. Its penalized
contribution is dominated by A(z). If r<2, then A=r and this proves
the first case. If r=2, only the depth-two inverse is integral, and
A>=2 dominates the other branch. If r>=3, A=2 and both inverses are
integral, but g_2(z) is divisible by three. At such an integer every
centre has distance of valuation zero, so H_tau(g_2(z))=0; this branch
contributes at most two. Only g_3 can improve the empty word.

Each selected integral inverse is in D, is at least four and is strictly
smaller than z. Induction on the ordinary positive integer therefore proves
the recurrence, finiteness and attainment. The proof also shows that an
attaining word may be chosen along the greedy past. Rational or 2-adic
sources do not have this terminating induction.

At tau=0 the recurrence adds the chosen depth at each step, starting
from epsilon(R)=v_3(2R-1) in {0,1}. This proves the complete-past identity.
Appending a forward letter to any centre word proves the drift inequality
on every actual accepted edge, even a non-greedy forward depth-two edge.

For an attaining word from u to z, the affine identities give

```text
2^T*(z-c_w)=3^O*(u+4),
H_tau(z)=O+v_3(u+4)-tau*T.
```

Because u>=4, u+4<=2u, and the positive affine offset gives
z>=3^O*u/2^T. Taking logarithms proves the stated height inequality.
The centre numerator and denominator cost order 3^O and 2^T respectively;
the time penalty is not an independent supply of precision.

## Integral recurrence and critical slope

For tau=3/5 put U=5H_tau. Along a greedy forward word, with A=v_3(z+4),

```text
d=2: A'=A+2, U'=max(5A',U+1),
d=3: A'=2,   U'=max(10,U+3).
```

At its root U=5epsilon. Initial depth-two letters fixing the centre -4
never improve a positive time penalty, so duplicate centres do not supply
free precision. At tau=log_3(2) the height bound becomes log_3(2z),
but the drift is exactly the logarithm of real multiplicative growth;
it has no positive excess to telescope.

The evidence enumerates the 256 distinct centres through eight letters
and checks both envelopes on 192 ordinary anchors whose full past is
covered. This finite check does not truncate the definition of H_tau.
For 3x-1 the analogous centre is +4, and the literal cycle z=4 has
zero distance and infinite valuation. The finite-height argument above
therefore does not exclude that cycle. The quinary comparison and its
different consumer sign are recorded in the growth research page.
