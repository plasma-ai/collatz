---
name: theory/g2_divergence/L10261_ordinary_head_paid_sections/_proof
title: "Paid head sections with any permitted number of genuine zeros: argument"
desc: |
  Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Paid head sections with any permitted number of genuine zeros: argument

***

Here K=1 means that the single C step immediately returns to an even
shifted state. Use the unchanged original polynomials P_t=(a_t,E_t), with
P_t(z)=2^t z_t, and F_j=sum_l c_l P_(T+l+j). The actual C update gives

    P_(T+e+1)=3^e*P_T+2^(T+e)*(0,1).

For 0<=j<m the two positions supporting c have at least j subsequent
E steps. Therefore

    F_j(c)=3^j*(a,E-2^(T+e)*b)=3^j*a*(1,-z).

The first m outputs are genuine zeros. Each term in F_m(c)(z) is
divisible by 2^(T+e): the first still lies within the initial E run,
and the other has prefix index T+e+1+m. Thus H is integral and R_A
is odd. The circuit d crosses only E steps until its delay-m output,
where it meets the C step. This gives precisely the displayed Delta
and its evaluation, with M odd and Delta_A even. Consequently J is odd.

The two-by-two adjugate identity gives

    (M*p-Delta_A*u)*R+(R_A*u-H*p)*Delta=J*(p,q).

The first multiplier is odd; c has odd coefficient sum and d even sum.
Thus every earlier zero stays genuine. The delay-m value is the nonzero
J*2^(T+e)*u. Since the target is primitive, |J| is the complete
output content. The full row gcd is odd and divides J. The triangle
inequality and B(c)=1+(3^e+1)b, B(d)=4 prove the price bound.

In the language {110,101}, anchors beginning with 110 have e=2 and
are followed by at least one E, so m=2 and support 0 through 3 apply.
In {11110111000,11110110100}, the first block gives e=4,h=3, hence
m=4 and support 0 through 5. Their cofinal occurrence for a hypothetical
ordinary infinite source is proved in [[theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_index|the odd-coset price criterion]].

These formulas impose no infinite price rate. They keep both original
coordinates and the same ordinary z. Signed vanishing outputs remain
outside the nonzero target hypothesis, and the native quinary chart
z=3n+1 cannot inherit the ternary prefix counts without recomputation.
