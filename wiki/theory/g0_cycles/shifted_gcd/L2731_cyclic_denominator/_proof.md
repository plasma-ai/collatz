---
name: theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_proof
title: "Cyclic denominator identity"
desc: "Author-recorded argument for L2731, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# Cyclic denominator identity

***

Let C_i be the usual affine numerator of the rotation beginning at phase i:

    C_0 = sum_(j=0)^(K-1) 3^(K-1-j) 2^S_j,
    x_i=C_i/D,              2^e_i C_(i+1)=3C_i+D.

Each C_i is positive and odd, D is positive and prime to six, and the displayed
rows include the return. Reduction gives one common odd denominator q:
gcd(D,C_i) is independent of i because two and three are invertible modulo D.
Odd reduced numerators make each e_i the exact valuation, not merely a divisor.
Write z_i=(x_i+1)/2. Direct substitution and cyclic composition give

    2^e_i z_(i+1)=3z_i+M t_i,
    D z_i=M T_i,           C_i+D=2M T_i.

The identity gcd(Q^a-1,Q^b-1)=Q^gcd(a,b)-1, also allowing zero increments,
shows gcd_i t_i=1 at Q=2^H, because gcd_i((e_i-1)/H)=1.
Now tau=gcd(D,T_i) is phase-independent. If c=gcd_i T_i, then the recurrence
2^e_i T_(i+1)=3T_i+D t_i gives c|D t_i for every i, hence c|D.
Thus c=tau. In particular U_i=T_i/tau are positive ordinary integers of gcd one,
and their cyclic recurrence is exactly the one in the statement.

Put d=D/tau and h=gcd(M,d). Since gcd(d,U_i)=1 for every i,

    x_i=(2M U_i-d)/d,
    q=d/h,   n_i=(2M U_i-d)/h,   (n_i+q)/2=(M/h)U_i.

Taking the gcd of the last expressions proves G/2=M/h and G/(2q)=M/d.
There is no assumption gcd(M,d)=1. Conversely every positive word yields the
stated ordinary rational cycle, so no formal word is being substituted for an
unrealized rational cycle.

If d<M, then z_i=(M/d)U_i>1 and x_i>1 at every phase. If H=1, d>=1=M,
so failure is impossible. If some x_i<=1, the equality z_i=rho U_i with
rho=G/(2q) and U_i>=1 gives rho<=1. Finally the product of the original rows is

    2^E = product_i (3+1/x_i).

All x_i>1 force 3^K<2^E<4^K. Thus only H>=2 and the stated mean range can
contain a counterexample. No primitivity assumption was needed for these identities.

**Controls and standing.** The exact checks include the unit word (2), the
q=5 word (1,1,3), denominator-13 and denominator-47 words, and the offset-59
clearing. The positive sign is used in z_i>0 and in the product inequality.
For multiplier five the shifted coordinate is (3x+1)/2 and the numerical
constants change. The identities do not exclude the known sign or multiplier
controls. This proof is author-recorded; it has no independent review.
