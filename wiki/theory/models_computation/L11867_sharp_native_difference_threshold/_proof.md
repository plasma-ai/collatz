---
name: theory/models_computation/L11867_sharp_native_difference_threshold/_proof
desc: "The exact binary error threshold for finite differences of native increments is (16^q-(-1)^q)/17, with native equality witnesses; proof."
tags: []
sources: []
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:06:49Z
---

# theory/models_computation/L11867_sharp_native_difference_threshold/_proof

***

**Standing.** Author-recorded, with no independent verification.

Write Delta for the forward difference. The native recurrence gives

    K_n=g_(n+1)-g_n,       8 Delta K_n=K_n+Delta e_n.

Because K_n is a positive integer and Delta e_n>=-1, K is nondecreasing.
Induction on q gives

    8^q Delta^q K_n=K_n+R_q(e;n),
    R_q(e;n)=sum_(j=1)^q 8^(j-1) Delta^j e_n.

For q=0 the remainder is zero. For q>=1 consider its coefficient
polynomial R_q(x)=sum_(j=1)^q 8^(j-1)(x-1)^j. The coefficient of x^i
has sign (-1)^(q-i). Indeed the summands alternate, and successive
nonzero absolute values increase by a factor at least eight; the last
term dominates their preceding sum. Also R_q(1)=0. Its positive and
absolute negative coefficient sums are therefore equal, both being

    ((-1)^q R_q(-1))/2=(16^q-(-1)^q)/17=T_q.

A binary input selects some subset of these coefficients. Consequently
-T_q<=R_q(e;n)<=T_q, with equality attained by the two alternating
choices. Hence K_u>T_q and K_(u+j)>=K_u imply
8^q Delta^q K_(u+j)>0 at every available placement.

For native sharpness choose e_i=(q-i) mod2 and extend it alternately.
Its rational periodic native source is

    g_*=-9/17 if q is odd, and g_*=-8/17 if q is even.

The proposed integer g=8T_q-e_0 differs from g_* by 8*16^q/17.
This has 2-adic valuation 4q+3, at least 3(q+1). It therefore obeys
the same q+1 native divisions: inductively the difference at step i
is (9/8)^i(g-g_*), which is divisible by eight for i<=q.
The chosen e_i gives R_q=-T_q and K_0=T_q, so Delta^q K_0=0.
The rational comparison establishes the guards; the asserted source
itself is one positive ordinary integer.

All-orders nonnegative differences are false even with a coherent finite
native source. For g=231303 and e=101010 the increments are

    28913,32527,36593,41167,46313,52102,

and Delta^5 K_0=-1. The known source g=56 on 0110 has K=(7,8,9,10)
and Delta^2 K_0=0; it fails K_0>T_2=15. These are counterexamples to
unconditional positivity, not to the stated guarded result.
