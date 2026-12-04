---
name: theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost/_proof
desc: |
  Exact accumulated coefficients and bounded cycle gcds retain the outside costs lost by local rank reduction.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost/_proof

***

Write q=3^E-2^N and let B_i,E_i be the cumulative clocks from the
same ordinary source M. Direct determinant expansion proves, for every
original edge,

```text
Delta R_i=R_0 A_i+R_l Z_i,
Delta C_i=C_0 A_i+C_l Z_i.
```

The positive affine expansion gives T=sum W_i C_i, while telescoping
gives q=sum W_i R_i. Consequently

```text
A=q C_l-R_l T,  Z=R_0 T-q C_0,
Delta(q,T)=A(R_0,C_0)+Z(R_l,C_l).
```

Let G0=gcd(A,Z,Delta). From |Delta|T<=C_0|A|+C_l|Z| and
|Delta|/G0>=1 follows H_tot>=T/(C_0+C_l). Positivity also gives
T>=3^(E-D_0)C_0. This full-height bound alone is not an obstruction
to a small fixed coefficient times log H_tot; the outside parts of
the evaluated source relation must be retained too.

Substitute q,T in A,Z to obtain

```text
A=3^E F_l(M)-2^N F_l(m_t),
Z=2^N F_0(m_t)-3^E F_0(M),
A F_0(M)+Z F_l(M)=Delta 2^N(m_t-M).
```

No original C_i or joining bank has been removed by this change of basis.

## Fixed-cycle asymptotic

Let the cycle clocks be N_*,E_*. Its positive complete toll satisfies
(2^N_*-3^E_*)M>0, hence 3^E_*<2^N_*. Along r repetitions followed
by the fixed phase ending at b, both N,E tend to infinity and
3^E/2^N tends to zero. Since the four fixed forms in the hypothesis
are nonzero, the three source terms u,v,w have absolute values
2^(N+O(1)). All constants here depend only on the fixed data.

For sufficiently large r the two summands of A have unequal 2-adic
valuations, with 3^E F_l(M) smaller; the analogous statement holds
for Z. Therefore

```text
v2(u)=v2(v)=s=v2(F_0(M))+v2(F_l(M)).
```

At 3, the terms multiplied by 2^N have the smaller valuations, so

```text
v3(u)=v3(F_l(b))+v3(F_0(M)),
v3(v)=v3(F_0(b))+v3(F_l(M)).
```

Put d=Delta(b-M) and G=gcd(u,v). Since G divides w=-2^N d,
and v2(G)=s, it divides 2^s odd(d), a fixed nonzero integer. Thus
G is bounded. In the primitive triple z=(u,v,w)/G the first two
coordinates are odd, while

```text
sigma=v2(z_w)=N+v2(d)-s=N+O(1),
log out(z_u)+log out(z_v)=2N+O(1),
log max(|z_u|,|z_v|)=N+O(1).
```

The dyadic diagnostic is sigma-log Q-delta log H, hence equals
-(1+delta)N+O(1). The outside part of z_w is bounded, so
log Q_all=2N+O(1) and log H_all=N+O(1). The optimized three-place
formula from [[theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices/_proof|L8868's
place calculation]] gives the same asymptotic. If the original floors
hold, subtract sum log C_i<=.951N to obtain the final assertion.

## Degenerate branches and scope

At an exact return b=M the third term is zero, so this theorem does
not price that branch. Independent pivots can also have a vanishing
source form at a nonreturn: from M=1 the floor edges
(65,2,1),(3,5,5) give F_1(1)=-5+5=0. There is no division by that
form. If all local pairs are dependent, the present basis does not
exist; the separate commuting-tail statement treats that case.

The retained seven-edge floor cycle through one has minimum (D,K)
equal to (99,183), total (E_*,N_*)=(971,1539), and envelope c=10.
Its first two pairs and first nonreturn bank satisfy all four nonzero
form conditions. The evidence reconstructs these integers from the
retained clock list, checks every floor and cycle return, and checks
the valuation stabilization and gcd bound at r=1,2,4,8,16. These
finite checks establish the hypotheses of the prose asymptotic, not
the asymptotic by enumeration.

**Controls and verification record.** Ordinary integrality is used in
the primitive gcd and divisibility by the one fixed d. The positive
affine sum is used in the height bound and cycle contraction. Native
minus changes that sign; native five requires its own multiplier and
floor. Their fixed-bank zero branches remain allowed. The bounded
clocks of the counterfamily do not meet K_i tending to infinity;
no target refutation, cycle ladder, or independent review is claimed.
