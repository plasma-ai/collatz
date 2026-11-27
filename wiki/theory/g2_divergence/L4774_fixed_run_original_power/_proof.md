---
name: theory/g2_divergence/L4774_fixed_run_original_power/_proof
title: "Original-power ordered-bank induction"
desc: "The source stays separate; opposite valuation orders reduce each fixed exceptional relation by finitely many contiguous mergers or finitely many ordinary sources."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# Original-power ordered-bank induction

***

Let Y=22z+7, c(2)=81 and c(3)=9. Direct substitution gives

```text
Y_next+c(d)=(3^d/2^(d+1))(Y+c(d)),     Y_0=7*3^N.
```

For maximal runs (d_r,n_r), r=1,...,R, let T_r,O_r be their cumulative
time and odd count. With totals T,O, telescoping gives

```text
2^T(Y_end+c(d_R))=A+B_0+...+B_(R-1),
A=7*3^(N+O),
B_0=c(d_1)*3^O,
B_r=(c(d_(r+1))-c(d_r))*2^T_r*3^(O-O_r),  1<=r<R.       (1)
```

The bank two-valuations are strictly increasing, starting at zero;
the bank three-valuations are strictly decreasing, starting at O+4
or O+2. Since N>=20, the source's three-valuation exceeds all of them.
Every nonempty subsum is nonzero: a subsum with a bank term has a
unique minimum three-valuation, and the source alone is nonzero.

A contiguous group has the two-valuation of its first term and the
three-valuation of its last. Dividing by those powers leaves a nonzero
integer coefficient prime to six, fixed once its internal run lengths
are fixed. All switch magnitudes divided by 3^O are bounded by 72
times successive products of inverse expansion factors, each at most 8/9.
Thus

```text
sum |B_r| <= (81+72*sum_(j>=1)(8/9)^j)*3^O
           =657*3^O < A.                                (2)
```

The source dominates every coordinate after any contiguous grouping.

For a fixed grouping pattern with g bank groups, put D=g+1. Divide
all coordinates by their common three-power 3^mu. The source is then
X=7*3^(N+O-mu); the vector norms at two and three are one, and its
archimedean norm is X. Its projective height H is at most X. If K_pat
is the product of the absolute normalized group coefficients, coordinate
forms at infinity and three and the forms (sum, remaining coordinates)
at two give the exact normalized product

```text
7*K_pat*2^(-q)/X^D,   q=v_2(sum coordinates)>=T.          (3)
```

The factor 7 and all merged coefficients are paid. For fixed D, pattern
and delta>0, points with q>delta*log_2(X)+log_2(7K_pat) satisfy the
classical theorem's strict inequality, because H<=X. They lie in finitely
many rational hyperplanes. This is the only external theorem used.

Clear denominators in one such relation b_A X+sum b_i G_i=0. Let B be
the spread of v_3(b_i) over **all** nonzero coefficients, including b_A.
At least two coefficients occur, since each coordinate is nonzero. The
minimum three-valuation of the nonzero terms is attained at least twice.

If two bank terms attain that minimum, their unweighted endpoint
three-valuations differ by at most B. Every intervening valuation gap
is positive, so the as-yet-free run lengths between these groups are
bounded. Previously merged interiors were already fixed by the pattern.
There are finitely many joining patterns. Merge the entire contiguous
segment between the two groups: its sum is nonzero, its extreme
valuations persist, its normalized coefficient is fixed within each
joining pattern, and the number of groups decreases.

Otherwise a minimum pair contains the source. Every bank valuation is
at most O+4-mu, while the source valuation is N+O-mu. Hence N-4<=B.
Only finitely many ordinary exponents occur. Each fixed source has only
finitely many accepted words with R<=K. To see this without an
arbitrary-switch assumption, use the constant-run identity

```text
2^((d+1)n)(q_d z_end+e_d)=3^(dn)(q_d z_start+e_d),
(q_2,e_2)=(1,4),              (q_3,e_3)=(11,8).
```

Both centre forms are positive integers, so
(d+1)n<=v_2(q_d z_start+e_d). There are finitely many lengths in the
first run. Each determines an ordinary next endpoint. Induction on
the at most K runs gives finitely many words, with finite q. This is
where fixed ordinary positivity and the fixed run bound close this branch.

Induction on g, over finitely many patterns and exceptional hyperplanes,
now gives q<=delta*log_2(X)+C(K,delta). Equation (3) covers the points
outside the exceptional hyperplanes, and the two branches cover those
inside. Therefore T<=delta*log_2(3)*(N+O)+C. Rescale delta to obtain
the stated epsilon. Since O<=3T/4, choosing
epsilon=eta/(1+3eta/4) gives T<=eta*N+C'.

The coefficient spreads, joining patterns and finite-source bounds all
depend on K. Nothing here estimates them uniformly. Replacing the
original source by an ordinary nonpower 7U instead charges its full
part coprime to six; it is not a free power coordinate. The signed
depth-two fixed point has a zero centre form and is outside the
nonzero positive-centre argument. The quinary branch has different
centre denominators and coefficients. Neither control is excluded
by a claim based only on real expansion.
