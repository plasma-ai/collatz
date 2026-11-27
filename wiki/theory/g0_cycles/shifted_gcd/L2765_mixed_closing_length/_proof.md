---
name: theory/g0_cycles/shifted_gcd/L2765_mixed_closing_length/_proof
title: "Odd-integer mixed closing and its length floor"
desc: "Author-recorded argument and exact rational certificate for L2765."
tags: []
sources: []
created: 2026-10-27T20:32:49Z
updated: 2026-10-27T20:32:49Z
---

# Odd-integer mixed closing and its length floor

***

Write the closing recurrence as

    u_(j+1)=3^t_j u_j/2^(t_j+8)+1/8.

By L2760, each rational cyclic value has v2(u_j)=t_j+5. Substitute
u_j=2^(t_j+5)z_j. The recurrence becomes exactly

    2^(t_(j+1)+8)z_(j+1)=3^t_j z_j+1.                 (Z)

An integral closing therefore gives positive odd ordinary z_j. Conversely,
a cyclic solution of (Z) gives an integral closing, so L2760 gives D|N_m.
All indices, including the closing row, are cyclic.

Set X_j=3^t_j z_j. Equation (Z) makes X_j+1 a positive multiple of
2^(t_(j+1)+8), so X_j>=2^19-1. Multiplication of the m equations gives

    2^(T+8m)/3^T = product_j (1+1/X_j)>1.

Taking natural logarithms and using ln(1+x)<x for x>0 gives

    0<(T+8m)ln2-T ln3<m/(2^19-1).                   (I)

The lower bound on X uses ordinary positive integrality. Rational odd-valuation
closings need not have X>=2^19-1.

For fixed m, the expression on the left decreases with T. Its least positive
value on integer T is attained at

    T_m=floor(8m ln2/(ln3-ln2)).

The ratio is never an integer: equality would give 2^(T+8m)=3^T. Also
T_m>=11m, since 3^11<2^19. Hence excluding (I) at T_m excludes every eligible
T for that m.

For x=2,3, put z=(x-1)/(x+1) and use the exact rational bounds

    L_x=2 sum_(j=0)^79 z^(2j+1)/(2j+1),
    L_x<ln x<L_x+2z^161/(161(1-z^2))=H_x.

The series follows by integrating the geometric series for 2/(1-z^2);
the upper remainder replaces each later denominator by 161. The program
`util/closing_shadow_checks.py` in the shared evidence verifies for each
m=1,...,460 that the lower and upper rational bounds for T_m have the same
integer part. For m<460, the lower rational bound for the gap is at least
m/(2^19-1). At m=460 it certifies T_m=6291, E=9971, and an upper gap bound
strictly below 460/(2^19-1). Thus any integral closing has m>=460, while the
scalar inequality itself already permits m=460.

The least positive gap is always less than ln(3/2). The same rational bounds
certify (2^19-1)ln(3/2)<212581. Consequently every m>=212581 has a T_m passing
(I). This is an explicit limit of this necessary inequality, not a theorem
against a stronger coupled arithmetic argument.

There is no inference here about the primitive cycle's number of blocks.
For example, four copies of return parameter 13 have fixed u=262144/502829.
Their constructed traversal has 52 phases and twelve blocks, but the primitive
rational literal cycle has 26 phases and six blocks. The evidence replays the
first return to the initial literal value. A primitive-block lower bound would
need an additional multiplicity argument.
