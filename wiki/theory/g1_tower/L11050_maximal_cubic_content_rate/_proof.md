---
name: theory/g1_tower/L11050_maximal_cubic_content_rate/_proof
desc: "Complete author proof at the exact stated scope."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11050_maximal_cubic_content_rate/_proof

[[theory/g1_tower/L11050_maximal_cubic_content_rate/_index|Claim and standing]].

Use [[theory/g1_tower/L11049_degree_one_head_faces/_index|L11049]]
and its notation A,B,Ahat,Bhat,C,V,nu,s,t. Its proof labels (P1)-(P8)
are retained for the equations used below. All asymptotics keep a fixed.



Fix a. Equations (P1)-(P3), the determinant bounds and (P5) give

    log2(|A|+|B|)
        =-(log2 Q)/2 N^3+O_a(N^2).

Meanwhile

    s log2(3)=(64/3)log2(3) N^3+O_a(N^2),
    t=20N^3+O_a(N^2), log2 Q=32log2(3)-40.

For the FULL primitive polynomial J_(N,a), therefore,

    log2 ||J_(N,a)||_1
        =(16/3)log2(3) N^3-log2 C_(N,a)+O_a(N^2),
    V_(N,a)-log2 ||J_(N,a)||_1
        =log2 C_(N,a)-(16/3)log2(3) N^3+O_a(N^2).          (P9)

Thus degree reduction alone does not supply cofinal gain. This precise
repair requires remaining odd content at the cubic rate
(16/3)log2(3), about8.45313 bits per N^3, before lower-order terms
can decide the sign. A limsup of log2 C/N^3 strictly below that constant
makes this family's gains tend to minus infinity. Conversely C cannot
exceed |Ahat|+|Bhat|, so its rate cannot strictly exceed the displayed
constant. A useful subsequence must therefore saturate this maximal
cubic rate to within O_a(N^2), and its quadratic remainder must still
pay the exact price. Explicitly, with H0=log2(|Ahat|+|Bhat|), the
remaining condition is

    log2 C_(N,a)-(H0_(N,a)-V_(N,a)) -> +infinity

along a subsequence. Matching the leading cubic rate alone does NOT
prove that condition. No sharper upper bound on C is asserted, and
this is not a no-go theorem for all content mechanisms.
