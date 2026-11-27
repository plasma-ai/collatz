---
name: theory/g1_tower/L3838_joint_common_phase_price/_proof
desc: Proof and scope of L3838.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3838_joint_common_phase_price/_proof

***

All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

## Complete comparison

The integer U is odd and V is even, so L is odd and nonzero.
Since min(h-s,r-s)=0, g is prime to q and is odd. Also B is odd
and prime to q because T is even and prime to q and s>=1.
The full gcd is gcd(q^s g,T)=gcd(g,E)=e.
The three-term comparison is nondegenerate. In the full row, parity
excludes every possible zero pair except A+B and C-T; these are
nonzero because C is divisible by q and T is not. A zero triple would
force its remaining coordinate to vanish. Hence it too is nondegenerate.

The two outside products are

    W_full=|W D B| E/e^4,
    W_comparison=|W D| out_q(L)/g^3.

Together with H_full=M/e and Hc=Mc/g they yield

    R_full/R_comparison
      =(M/Mc)out_q(L)/|B| * e^3/(E g^2).              (1)

The last factor equals (e/E)(e/g)^2<=1. In particular a local
outside gcd is not an unpriced benefit. When h=r, L may have extra
q valuation; (1) keeps out_q(L), not its ordinary magnitude.

## The two size regimes

Assume q^s|L|>=2T. If L>0, then |B|>=q^s L/2 and M<=q^s Mc.
If L<0, B=T+q^s|L|. Either M=B, giving
(M/Mc)|L|/|B|<=1, or M<=q^s Mc, giving a bound at most one.
In either case, (M/Mc)out_q(L)/|B|<=2. This proves the dominant
bound, including its cofactor penalty.

If q^s|L|<2T, then L/g is a nonzero integer, so q^s g<2T.
Both |A| and |C| are at most 2T Hc, while |B|<3T.
Consequently H_full<=3T Hc. In either regime Mc<=2M/q^s,
and e<=g implies q^s Hc<=2H_full.

## Uniform arithmetic price

The only external premise is the already retained
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2,
page 228, display (14)]], at its published, fixed-dimensional strength.
Its source card records claims checked and proof unverified. Specialize to
K=Q and S=T={infinity,2,q}. From a primitive nondegenerate zero relation
of a fixed number k of coordinates, omit a nonmaximal coordinate. The
remaining coordinates still have gcd one, have ordinary maximum H, and
have no nonempty vanishing subsum. Their product of maximum 2-adic and
q-adic norms is one. The theorem's left side is exactly W, including
the outside factor of their sum. Hence, for every epsilon>0,

    Phi <= epsilon log H + C_(q,k)(epsilon).          (F)

The constant depends on the fixed dimension, q and epsilon only. There
is no assertion of a numerical constant, an effective onset, or a bound
uniform in growing dimension.

In the dominant regime apply (F) with k=3 to the comparison, then
add at most one. In the balanced regime use k=4 for the full row,
then H_full<=3T Hc. Absorb the fixed additive constants. This proves
the uniform upper bound with no dependence on s. Dividing by n,
fixing epsilon before taking limits and then letting it tend to zero
proves the stated sublinear upper bound. This means an upper bound,
not the two-sided assertion Phi_full=o(n).

The [[theory/g1_tower/L3835_bank_elimination_price/_index|single-bank price]]
uses the same fixed-dimensional premise but sums local comparison
heights. Here two interacting directions are paid jointly. Neither
argument bounds the norm loss from an arbitrary growing original row
into this fixed-dimensional class. That is the remaining transport gap.
