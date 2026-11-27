---
name: theory/g2_divergence/L4713_selected_content_return_lift
title: A constant-price lift of selected ternary return content
desc: Four original integer columns realize the primitive return form with exact full content, precision and literal price, while its positive unit part bounds quality.
tags: []
sources: []
id: L4713
statement: >-
  Let one positive integer shortcut 3x+1 history contain a block 1110,
  then r>=0 blocks 110, then another block 1110 starting at time t.
  Write 2^t*x_t=p_t*n+beta_t, p_t=3^o_t, and g=3^(2r+2).
  Then G=(A,B)=(p_t,beta_t+5*2^t)/g is primitive with A>=3,B>0.
  Writing x_t+5=4g*m, m is a positive odd ternary unit and
  A*n+B=2^(t+2)*m. At column starts t-3,t-2,t+1,t+2, coefficients
  (-84,56,57,-38) cancel the state rows x_j+1 and x_(j+1)+1.
  At endpoint L=t+4, with column j weighted by 2^(L-2-j), their raw
  affine image is 260gG, full content is 260g, guaranteed primitive
  precision is M=t+2, and literal weighted absolute coefficient price
  is 3736. Normalized price at time zero is 934*2^(-t), and at the
  first column t-3 it is 467/4. Quality 2^M/(A+B) is at most n/m.
  If q blocks 110 lead to the next block 1110, then
  G_next=3^(2r+3)*G-(0,2^M) and M_next=M+3q+4.
status: proved
tier: 0
depends_on: [L4712]
created: 2026-10-28T00:10:00Z
updated: 2026-10-28T00:17:30Z
---

# A constant-price lift of selected ternary return content

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
No independent examination is claimed.

The source n stays fixed in every affine form. The first coefficient is
free; this is not an anchored coefficient-one construction. There is no
minimum-price claim over the full kernel. The
[[theory/g2_divergence/L4712_two_circuit_lifting/_index|exact two-circuit inverse of L4712]]
supplies the raw-image and price convention used below.

## Return content and primitive form

Call 110 block 2 and 1110 block 3. In the coordinate z=x+5 their maps are

$$z\longmapsto9z/8,\qquad z\longmapsto9(3z-4)/16.$$

At a block-3 start, x=7 modulo 16, so z=4u with u odd. If q block-2
events lead to the next block-3 start, its valuation condition gives

$$v_2(3u-1)=3q+4,\qquad
u_{\rm next}=\frac{3^{2q+2}(3u-1)}{2^{3q+4}},\qquad
v_3(u_{\rm next})=2q+2.$$

The last equality uses that 3u-1 is a ternary unit. Applied to the
preceding block-3 start, this gives v3(u)=2r+2 at the present t.
Because o_t>=2r+3,

$$\gcd(p_t,\beta_t+5\,2^t)
 =\gcd(p_t,2^{t+2}u)=3^{2r+2}=g.$$

Consequently G is primitive, A>=3 and B>0. The unit part m=u/g is
positive and odd, is not divisible by 3, and satisfies A n+B=2^(t+2)m.
In particular G has no positive integer root.

## Full original lift and prices

Set z_j=x_j+1 and F_j(n)=2^j z_j. A column at j contributes
2^(L-2-j)c_j F_(j+2) to the raw image and
2^(L-2-j)|c_j| to the literal price. The two eligible endpoints are
t-1 and t+3. Their intervening bits 0111 have forcing numerator C=65
in L4712. Substitution of G in that inverse gives circuit multipliers
-28A and 19A, with gcd A. The reduced multipliers are therefore
-28 and 19, and the four coefficients are

$$(-84,56,57,-38)\quad\hbox{at}\quad(t-3,t-2,t+1,t+2).$$

Each local circuit cancels both state rows. L4712 gives at L=t+4

$$\operatorname{raw}=260gG,\qquad
\gcd(\operatorname{raw})=260g,\qquad
L-v_2(260g)=t+2.$$

The full gcd equality uses the full primitivity of G, including its odd
content. The selected state value is 65u, since evaluating the raw image
at n gives 260*2^t*(x_t+5)=2^(t+4)*65u.

The literal price is

$$32\cdot84+16\cdot56+2\cdot57+38=3736.$$

Dividing by 2^(L-2) gives 934*2^(-t). Dividing instead by
2^(L-(t-3)-2)=32 gives 467/4. The normalization at the moving first
column is constant, not vanishing.

The positive source evaluation proves

$$\frac{2^{t+2}}{A+B}
 =\frac{nA+B}{m(A+B)}\le\frac nm.$$

Thus small literal price and large selected ternary content do not alone
produce large primitive quality.

## Transfer to the next return

Put M=t+2. If q block-2 events lead to the next block-3 start, the
two unit parts satisfy

$$3^{2r+3}m-2^{3q+4}m_{\rm next}=1.$$

Applying this identity to the affine source evaluations, or directly
substituting the block maps, gives

$$G_{\rm next}=3^{2r+3}G-(0,2^M),\qquad
M_{\rm next}=M+3q+4.$$

Both coefficients refer to the original n. Replacing n by a return
state is neither needed nor permitted by this identity.

## Sign and multiplier controls

For a=3 or 5 and b=+1 or -1, let h=a^2-8 and use the return coordinate
z=h x+(a+2)b. The two block maps become a^2 z/8 and
a^2(a z-4b)/16. Hence the same return computation gives
v_a(u)=2r+2 and g=a^(2r+2), on histories with the stated blocks.
The primitive pair and transfer are

$$G=(h p_t,h\beta_t+(a+2)b2^t)/g,\qquad
G_{\rm next}=a^{2r+3}G-(0,b2^{t+2}).$$

Here gcd(h,a+2)=1 and h is a unit at a, so the numerator's full gcd is
g. Set kappa=v2(a-1) and

$$R=h-2^{\kappa-1}(a^2+4a+8),\quad
Q_0=2^{\kappa+1}(a+2)-h,\quad C_0=(a+2)(a^2+4).$$

For state rows (a-2)x+b the coefficients (aR,-2R,aQ_0,-2Q_0) have
raw image (a-2)2^(kappa+1)C_0 times the unreduced pair above.
Their literal price is 2(a+1)(16|R|+|Q_0|). These formulas follow by
substitution in the signed inverse of L4712, or directly in the two
state rows.

For 3x-1 the four coefficients and price 3736 persist with the signed
numerator. The positive signed cycle 5,7,10 repeats block 2 and has no
required block-3 return; it survives. For 5x+1 the coefficients are
(-445,178,195,-78), full content is 4872g and price is 17556.
Guaranteed precision is t+1. The particular primitive source value
has the additional actual bit t+2; that does not increase guaranteed
precision of this raw-image lift. Cheapness therefore does not by
itself exclude quinary divergence.

## Evidence

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact evidence]]
checks both state rows, original affine coefficients, full gcd, precision,
all price normalizations, the transfer and quality bound at eight
positive ternary returns, and two returns in each control. For example,
n=1644539,t=19 gives G=(2187,8887), g=729 and full content 189540.

## Roadmap

The stated construction is complete at author standing. Its
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_content|application to the return supplier]]
still needs an infinite estimate controlling the unit part and useful
combinations of these changing forms. The quality bound above is a
limitation of the individual family, not an exclusion of other forms.
No reduction from general divergent H2 histories to this block language
is asserted, and L528 remains open.
