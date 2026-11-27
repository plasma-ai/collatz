---
name: theory/g1_tower/L12384_selected_metric_rounding/_proof
desc: An exact affine-class rounding radius bounds the complete coefficient norm and primitive original-image price together.
tags: []
sources: []
created: '2026-10-29T17:26:18Z'
updated: '2026-10-29T17:26:18Z'
---

# theory/g1_tower/L12384_selected_metric_rounding/_proof

***

Apply nearest-plane rounding to the embedded affine target using the
chosen difference basis, from its last Gram--Schmidt coordinate to its
first. Subtract integer basis multiples with nearest-integer coefficients.
The final residual is sum theta_i b_i* with |theta_i|<=1/2. There is no
orthogonal remainder: L0 has finite index in L and the target lies in
the same real span. Orthogonality gives squared residual norm at most R^2.
Projecting to the coefficient and image blocks, followed by Cauchy--Schwarz,
proves the two real bounds. Their left sides are integers, giving the
stated floors. The image is nonzero because its original value is nonzero,
so B>=1.

Write g=2^b g_o with g_o odd, and h=||I(U)||_1/g. Then

    b+bit_length(h)=bit_length(2^b h)
                       =bit_length(||I(U)||_1/g_o).

Since d divides g_o, the last integer is at most bit_length(B). Subtracting
from V proves the actual-price bound. Replacing V by the guaranteed floor
G proves its separate lower bound. Full polynomial gcd division is a
different operation: actual primitive price is scalar invariant, while
a guaranteed floor must be justified again for the divided output.

For complete local contact images normalized by their common gcd g0,
the [[theory/g1_tower/L12381_prefix_ternary_strata/_index|joint classes from
L12381]] give concrete instances. Their conditions

    f.t=0 mod 3^(s+r), a.t=3^s mod 3^(s+1),
    nu.t=2^j mod 2^(j+1), 0<=r<=a_prefix,

give d=odd(g0)3^(s+r) and an exact nonzero value valuation. The complete
original coefficient and image rows must both be retained in the embedding.
LLL may supply a convenient difference basis but is not needed for the
mathematical rounding inequality. Its measured radius, not merely rank
or determinant, enters the price.

The finite evidence rebuilds three specified classes and their exact
rounding certificates. Their actual-margin/norm-bit certificates are
15/57 on seed 65534 and 81/104 and 65/104 on the retained depth-24
source. These are finite sufficient bounds, not asymptotic estimates or
optimal l1 claims.
