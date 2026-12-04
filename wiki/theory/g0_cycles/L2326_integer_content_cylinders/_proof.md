---
name: theory/g0_cycles/L2326_integer_content_cylinders/_proof
desc: "Integer endpoint identities and single-prime cylinder tails after deterministic content removal."
tags: []
sources: []
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:33:48Z
---

# theory/g0_cycles/L2326_integer_content_cylinders/_proof

***

The source construction and finite cylinder atoms used below are those of [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]].

For the algebraic identities, only the literal recurrence
2^a_t*x_(t+1)=3*x_t+1, a_t>=1, is needed. Write x_t=n_t/D with
integer n_t, D>0 and gcd(D,6)=1. Set A_(t+1)-A_t=a_t on the
once-unrolled arc, and T=sum_t gamma_t*x_t. The PS law is used only
for the subsequent finite-cylinder probability estimates.

Let f,l be first and last active labels on a once-unrolled arc, S=A_l-A_f,
and L an upper bound for its rows and labels. With integer coefficients
|gamma_t|<=B, put

    R2 = sum gamma_t 2^(A_l-A_t) 3^(t-f),
    C2 = -sum gamma_t 3^(t-f)
                  sum_(t<=k<l) 3^(l-1-k) 2^(A_k-A_t),
    C3 = sum gamma_t sum_(f<=k<t)
                  3^(t-1-k) 2^(A_l-A_t+A_k-A_f).

Exactly,

    3^(l-f) D T = R2 n_l + C2 D,
    2^S D T = R2 n_f + C3 D.

Solve each literal row backward or forward, then sum. Every cleared
exponent is nonnegative. Summing the powers of three geometrically bounds
each absolute coefficient by 2BL*3^L*2^S. Thus for row exponents at most six,

    log2 max(|R2|,|C2|,|C3|) <= (6+log2 3)L+log2(2BL).

The source-through-11 raw-tail example has coefficients
((3+3^H)/2,-(5+3^H)/2,1), hence exponentially growing B. It does not
contradict this bound. Primitive gcd removal does not bound B.

If R2=0, a nonzero T has v2(DT)=v2(C2). Otherwise put k=v2(R2). If
v2(C2)<k, the valuation is deterministically v2(C2). If v2(C2)>=k, including
C2=0, then

    v2(DT)>=k+j iff x_l = -(C2/2^k)/(R2/2^k) modulo 2^j.

The modulus after division is 2^j, not 2^(k+j). The undivided congruence
is R2*n_l+C2*D=0 modulo 2^(k+j). The same argument at three uses C3, R2
and x_f.

Fix coefficients, label blocks, and all intervening blocks before applying
a tail. This fixes its residue target. Sum over intervening configurations
by total probability; they are not extra recipes to enumerate. Fresh
2-adic blocks follow l; fresh 3-adic blocks precede f. Use the atom bound
only while the precision fits on that complementary arc. There is no
infinite fresh tail after the finite word has been exposed.

At most two partial endpoint blocks and the closing word are lost: at most
19 parity bits or ten rows. The remaining complete blocks give
C_a*2^(-j/6) and C_a*2^(-j/4) at respective precisions 2^j and 3^j.
C_a=64 is conservative under those endpoint conventions and sufficient
fresh length. We use one prime tail at a time, not their product.



The exact identities and reduced congruences are checked by [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]]. They also hold with q replacing three and c multiplying the affine constants for qx+c; they exclude none of the control cycles. Integrality here means literal integer numerators and coefficients, not that the rational source is itself an integer cycle.
