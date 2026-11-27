---
name: theory/g2_divergence/L10260_two_block_binary_four_zero_sections/_proof
title: "Paid four-zero sections on every actual binary two-block segment: argument"
desc: |
  Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T21:06:58Z
---

# Paid four-zero sections on every actual binary two-block segment: argument

***

## Original-prefix convention

Put P_t=(a_t,E_t), P_t(z)=2^t z_t, and
F_j(c)=sum_l c_l P_(T+l+j). All rows below use this unchanged
original dictionary, with support 0 through 11. Coefficient price is
B(c)=sum_l|c_l|. Odd coefficient sum makes every leading coefficient
odd. Subsequent states are the actual continuation even when the source
exits the binary language after the two blocks.

## Three-zero seeds

At either macro anchor U write P_U=(a,E), z_U=2^e b with b odd.
Let c^(U) have entries 1+3^e*b at U-T and -b at U-T+e+1.
Both allowed blocks give

    F_j(c^(U))=(3^j*a,-3^j*a*z), j=0,1,2.

Indeed P_(U+e+1)=3^e*P_U+2^(U+e)*(0,1), and the two
relevant shifted prefixes then both begin at least two E steps.
The delay-three evaluation is exactly 2^(U+6)*h_U with h_U odd.
For a direct check its formulas are

    e=3: F3_A=27a(1+18b),
         F3(z)=2^(U+3)*2b(5+243b), b=5 mod16;
    e=2: F3_A=9a(1-18b),
         F3(z)=2^(U+6)*(1-18b)*b', b'=(9b+1)/16 odd.

For e=3, 5+243b=4 mod16, proving the asserted valuation. These
identities follow by iterating the actual prefix update E: P->3P,
C at clock t: P->P+2^t*(0,1).

Write c0=c^(T), c1=c^(T+7), h0=h_T, h1=h_(T+7). Then

    v=128*h1*c0-h0*c1

has four evaluated zeros and odd coefficient sum. Put R=F4(v).
Each canonical F4 value is divisible by 2^(U+7): the block has
v2(1+3^e*b)=6-e, the first term at relative clock 4 has valuation
at least U+12-e, and the other term has index U+e+5>=U+7.
Thus R(z) is divisible by 2^(T+14).

## A boundary circuit with odd normalized evaluation

Put h=T+e0 and choose k as in the statement. The C steps at h,k
are followed by E runs of lengths two and three, in some order.
Let d_u be the row (3,-1) at offsets u-T-1,u-T, and put
M_u=2*z_u-1. It is odd and positive. At delay zero d_u is the
zero polynomial. At delay one its evaluation is 2^u*M_u. At
delays two and three it is again the zero polynomial. Therefore

    d=2^(k-h)*M_k*d_h-M_h*d_k

has zero polynomial outputs at 0,2,3, zero evaluated output at 1,
and even coefficient sum. At delay four only the boundary followed
by two E steps contributes. Hence, writing Delta=F4(d),

    Delta(z)=2^(k+3)*M,
    M=M_k*(2*z_(h+3)-1) if the E run after h has length two,
    M=-M_h*(2*z_(k+3)-1) otherwise.

Thus M is odd and nonzero and Delta_A is even. Since k<=T+10,
the floor f=k+3 is at most T+13. The integer H=R(z)/2^f is
even, so J=R_A*M-Delta_A*H is odd and cannot be zero.

## Adjugate section and complete payment

Write the target value as p*z+q=2^f*u, using u to distinguish it
from the boundary clock h. Set s=M*p-Delta_A*u and
t=R_A*u-H*p. Then s is odd. Computing the leading coefficient
and the evaluation gives

    s*R+t*Delta=J*(p,q).

The leading coefficient and its value at fixed z determine both original
coefficients, so this proves the entire pair identity. The row s*v+t*d
has odd coefficient sum, four earlier evaluated zeros and the specified
nonzero first failure. Its output gcd is |J| because (p,q) is primitive.
Its row gcd rho is odd and divides J. Dividing the entire row gives
the exact reduced scalar J/rho and price B(s*v+t*d)/rho.

Writing B(c^(U))=1+(3^e+1)b, an explicit upper price before division is

    |s|*(128*|h1|*B(c0)+|h0|*B(c1))
      +4*|t|*(2^(k-h)*|M_k|+|M_h|).

No step minimizes this bound over the full original support.

## Finite witnesses and limitation

The evidence uses the single ordinary source
695043993217074413482397858526745179 at anchors 84,98,112,119,126.
All four pairs of block types occur there. Targets of precision 140 and
300 give ten full paid rows. The last two-block segment ends at the
actual binary exit 140; its delay-four output includes the actual state
at 141. Every earlier zero, output scalar, coefficient gcd and price is
checked literally. The poor composed prices do not bound optimal prices;
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/lattice_price|the complete integer-support calculation]]
gives much cheaper witnesses.

This proves ordinary occurrence and paid representation on every binary
two-block segment. It supplies no useful-height estimate, no arbitrary-H2
template occurrence, and no infinite exclusion. The algebra can also
represent directions in signed or other-map controls; it is not itself
a positivity-specific contradiction.
