---
name: theory/g1_tower/L13119_paid_growing_source_windows/_proof
title: "Automatic paid growing source windows \u2014 proof"
desc: "Complete author argument with original source, full content and explicit scope limits."
tags: []
sources: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:01:04Z
---

# Automatic paid growing source windows — proof

***

Use the positive shortcut map T(x)=(3x+1)/2 for odd x and
T(x)=x/2 for even x. One ordinary positive seed x0 is fixed and C=x0+1.
At a maximal even block of length r, let L and E count all preceding
odd and even steps and put T0=L+E. Its literal deposit is
b=2^T0(2^r-1)/3^L. The prefix a is the sum of EVERY earlier deposit.
For y=x+1 the odd rule is y -> 3y/2 and an even block is
y -> (y+2^r-1)/2^r. Induction therefore gives the exact source identity
C+a=2^T0(x_before+1)/3^L. The before-block state is even, so
v2(C+a)=T0. All prefix denominators are powers of 3.

## 1. A paid growing window is automatic

Let a be the entire literal prefix before the first selected complete even
block, and 3^G its least denominator. At block j let L_j,E_j be the earlier
odd/even counts, T_j=L_j+E_j, r_j the full even-block length, and
nu_j=v3(2^r_j-1). Put lambda=log2(3)/2 and delta=log2(3/2).
For the original two-channel construction,

    m_j=L_j-G+j-nu_j,
    c_j=T_j-ceil(lambda*m_j),
    t0=min(v2(C+a), min_j(c_j-j)).

Since consecutive maximal even blocks have at least one intervening odd
step, L_j>=L_0+j and E_j>=E_0+j. Therefore, exactly,

    c_j-j=floor((1-lambda)L_j+E_j+lambda*G
                 +lambda*nu_j-(1+lambda)j)
          >= floor(A-delta*j),
    A=(1-lambda)L_0+E_0+lambda*G.

The full source identity is C+a=2^T0(x_before+1)/3^L0. Since x_before is
even, its rightmost factor is odd and v2(C+a)=T0. Also 3^5<2^8 gives
lambda<4/5 and delta<3/5. Indeed A>=(L_0+E_0)/5=T0/5 and delta*j<=3T0/40 for
j<=floor(T0/8), so A-delta*j>=T0/8. Consequently, for

    k=1+floor(T0/8),

every j<k has c_j-j>=floor(T0/8), and hence

    t0>=floor(T0/8).                                      (A)

All complete blocks in the window must exist; they do on an infinite
orbit. Their states need not be distinct for (A), so this is not an H1
exclusion. As T0 grows it supplies growing k and a growing paid starting
binary clock on the same original C. Thus existence of cofinal affordable
windows is discharged. It does NOT bound the denominator, content or
excess binary order at the other end. No source is reset in this proof.
