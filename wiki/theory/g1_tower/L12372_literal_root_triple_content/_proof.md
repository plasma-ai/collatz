---
name: theory/g1_tower/L12372_literal_root_triple_content/_proof
desc: A literal actual-root triple has an exact primitive boundary direction and a fixed evaluated-content loss.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12372_literal_root_triple_content/_proof

***

At the jth complete even block, with E earlier even steps and r new ones,
the literal coefficient is c_j=2^E(2^r-1). Direct induction on the shortcut
steps in the chart Y=x+1 gives

    C+F_N(2/3)=2^(N+E_N)(x_N+1)/3^N.                 (1)

No even block following the last odd step is included. Put B_N=2^E_N(x_N+1).
For a rooted contact, R(w)=-CQ(w), and evaluation of contact gives

    S(w)=Q(w)(C+F_N(w))/w^N=B_N Q(w).               (2)

Write q=3^n Q(w). The padded integer triple is exactly

    (q, q B_N/3, -q C/3)=(q g0/3) P.              (3)

All entries are integral by the degree bounds, and P is primitive.
Consequently q g0/3 is integral and g=|q|g0/3. The original pair's
complete image content is |q|, proving the content comparison without
identifying either content with the polynomial coefficient gcd.

Equation (3) also gives g/M=3^n/L3(P). Positivity and (1) imply
B_N=(3/2)^N(C+F_N(w))>=C and B_N>=1, so the displayed weighted height
has the stated exact value. This positivity step is used only for 3x+1.

For the real bound, write the distinct positive odd states as o_i. The
ordinary real trajectory identity gives

    C+F_N(w)=x0 ((x_N+1)/x_N) product_i(1+1/(3 o_i)).

After ordering, o_i>=2i-1. The first factor is at most 4/3. For k>=1,

    (k+1)(6k+3)^6-k(6k+4)^6
      =729+5381k+15624k^2+22140k^3+15120k^4+3888k^5>0.

The remaining product telescopes to at most N^(1/6), and
(x_N+1)/x_N<=2. This proves the weaker stated bound with N+1 as well.
Substitution in the exact weighted-height identity proves the logarithmic
consequence. All growth statements keep x0 fixed.

For multiplier p and offset eta the algebraic direction becomes
(p,2^E_N((p-2)x_N+eta),-C), with C=(p-2)x0+eta. The distinct-state
sixth-power estimate above is not transported to p=5 or eta=-1.

The result identifies a loss in literal rooted anchors. It does not supply
such an anchor cheaply, prove an H1 orbit exists, or forbid an H1-specific
contradiction using a different selected output. The finite checker tests
the exact gcd identities, not the asymptotic quantifier.
