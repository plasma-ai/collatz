---
name: theory/g1_tower/L3369_full_block_content/_proof
desc: "Complete arbitrary-block coefficient content and exact neighboring determinants with the full prefix retained."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:31:04Z
---

# theory/g1_tower/L3369_full_block_content/_proof

***

## Source convention

For the shortcut map x->(a*x+eta)/2 on odd x and x->x/2 on even x,
put R=(a-2)x+eta. The chart updates are R->aR/2 on odd letters and
R->(R+eta)/2 on even letters. Let e_m count the even letters after
the m-th odd letter, including e_0 before the first, and
J_m=sum_(i<=m)e_i, J_(-1)=0. Define

    f_m=eta*2^J_(m-1)*(2^e_m-1),
    S_m=sum_(i<=m) f_i*(2/a)^i, q=2/a.

At the cut t=m+J_m the full prefix is
2^t R_t=a^m Y+v_t and S_m=v_t/a^m. At degree n the image of P is
a^n(P(q),[P*f]_(<=n)(q)); its weighted coefficients are
z_l=2^l*a^(n-l)*P_l, its image is
(sum z_l,sum z_l*S_(n-l)), and its cost is sum|z_l|.
These identities follow by expanding the convolution, with no truncation
of the original prefix. The full price is
Pi_n=|Y|+sum_(m<=n)|f_m|*(2/a)^m.

These are affine full-source forms, separate from the original nonlinear
three-phase determinants. They extend the repetition calculation to
arbitrary run and even-gap changes. Their joint cofinal size remains open.

At a maximal run start t, retain the complete prefix

    2^t R_t=u_tY+v_t, u_t=a^O, R_t=(a-2)x_t+eta,

with a=3 or 5 and eta in {1,-1}. If the block has d odd and g even
letters, define

    A=a^d, B=2^(d+g), c=A-B, H=eta*2^d*(2^g-1),
    F_t(Y)=c*u_tY+c*v_t+H*2^t.

At degree n=O+d this is exactly the original source image of
P(q)=1-2^g q^d, with C=[Pf]_(<=n). Its coefficient cost is
a^O*(a^d+2^(d+g)). This retains S_O=v_t/u_t, the initial source
coefficient and every earlier gap.

## Complete specialized content

Let I=c*v_t+H*2^t. The complete coefficient gcd is

    G=gcd(|a^d-2^d|,2^g-1)*a^min(O,v_a(I)).

Use the capped infinite valuation if I=0. The gcd is odd. To prove the
formula, for p not equal to 2 or a, u_t is a unit, so the gcd valuation
is min(v_p(c),v_p(H)). This also holds when the two valuations are equal,
because the first coefficient caps it. The integer c is a unit modulo a,
giving the displayed a-part. Reducing c modulo 2^g-1 gives a^d-2^d.
The first gcd is coprime to 2a and at most min(|a^d-2^d|,2^g-1).

Seed35, bank36, has d=2,g=4. Its form is -55Y+60, with complete gcd
five and primitive image (-11,12). This is extra-prime content that the
individual run-row gcd, which is only a power of a, does not describe.

## Precision and the original bank

The block map gives B R_next=A R_t+H. Thus exactly

    F_t(Y)=2^(t+d+g)*(R_next-R_t).

At the compatible bank, if the next run depth d_next differs from d,

    v2(F_t(beta))=t+d+g+min(d,d_next).

The complete gcd is odd, so this is also the primitive precision.
For equal depths the exact valuation of the chart difference is needed.
A zero actual difference is a root, not a nonzero certificate.

The primitive cost times the original-source price Pi_n is

    a^O*(a^d+2^(d+g))*Pi_n/G.

There is no free reset: the prefix factor a^O remains. For positive-three
expanding blocks, c>0 and the affine root is negative. Contracting and
signed blocks retain their actual root tests. In the positive five chart,
an integer bank must also satisfy Y=1 modulo three.

## Signed transport across changed blocks

Set U_i=c_i R_i+H_i. For consecutive arbitrary blocks,

    B_i*c_i*U_(i+1)
      =A_i*c_(i+1)*U_i
         +B_i*(c_i H_(i+1)-c_(i+1)H_i).

This follows by substituting R_(i+1)=(A_i R_i+H_i)/B_i. It does not
divide by U_i and includes zero values, sign changes and arbitrary even
gaps. The last term is the exact signed change of fixed point.

For unit gaps, writing R_i=2^d_i m_i and
Z_i=(a^d_i-2^(d_i+1))m_i+eta gives

    2^(d_(i+1)+1)*c_i*Z_(i+1)
      =a^d_i*c_(i+1)*Z_i
         +eta*(a^d_i*2^(d_(i+1)+1)-a^d_(i+1)*2^(d_i+1)).

If d_i differs from d_(i+1), the transition term has exact valuations
v2=min(d_i,d_(i+1))+1 and v_a=min(d_i,d_(i+1)). Its sign depends on
the direction of change. Equal depths recover the repetition identity
2^(d+1)Z_next=a^d Z. The nonzero transition term is therefore the
quantity a changing-depth extension must pay.


## Consecutive block determinant and common-degree lift

At the first block start retain 2^t R=a^O Y+v. Write its type as (d,g)
and the next as (e,h), and put

    A=a^d, B=2^(d+g), c=A-B, H=eta*2^d*(2^g-1),
    A'=a^e, B'=2^(e+h), c'=A'-B', H'=eta*2^e*(2^h-1).

Let w and w' be the full affine coefficient rows of their forms F,F'.
The complete prefix recursion gives exactly

    det(w,w')=a^O*2^(t+d+g)*tau,
    tau=cH'-c'H.                                             (1)

For unequal depths, v2(tau)=min(d,e): after factoring this power,
one of the two terms involving an odd a-power is odd and the other
terms are even. For equal depths and distinct gaps,

    tau=eta*2^d*(a^d-2^d)*(2^h-2^g),
    v2(tau)=d+min(g,h).                                      (2)

Thus tau vanishes exactly when the two block types agree. In particular,
rank two has an exact test, not a genericity assumption. When g=h,

    tau=eta*(2^g-1)*(a^d*2^e-a^e*2^d).                       (3)

For unit gaps and unequal depths its odd part after removing the
multiplier prime is |a^abs(d-e)-2^abs(d-e)|. Equations (1)-(3) retain
all extra primes; no claim that reduced neighbors are coprime is used.


For the determinant, the next full prefix is
(a^(O+d), a^d*v_t+H*2^t). Expanding its block row with the first row
cancels v_t and leaves a^O*2^t*B*(c*H'-c'*H).
If d!=e, factoring 2^min(d,e) out of tau leaves exactly one odd
term. If d=e, the displayed factorization leaves the odd factor
a^d-2^d and the two-valuation min(g,h). These prove the rank test
for all positive block lengths, without a genericity assumption.

## Scope and evidence

The identities concern affine source forms, not the original nonlinear
three-phase moments. The coefficient gcd uses that a is prime, as it is
for a=3 or 5. The determinant and transport identities hold for every
odd a>=3. Both signs of eta are retained. For a positive-five integer
orbit the original bank additionally satisfies Y=1 modulo three.

Exact precision uses one compatible bank: at a maximal odd-run start
v2(R_t)=d, since each odd step removes one factor of two and a is odd.
Different depths therefore make the chart difference have valuation
min(d,d_next). At equal depths a further valuation, or an exact zero,
must be tested. The zero value is never a nonroot certificate.

The author evidence recomputes 1,378 full-content block forms and signed
transport identities, 246 unequal-depth precisions, and 4,096 local
block-type determinant cases. These finite checks support the explicit
algebra; they neither prove an all-order size estimate nor refute one.
