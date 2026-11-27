---
name: theory/models_computation/L10906_boundary_run_content/_proof
title: "Exact boundary content and completed-run price \u2014 proof"
desc: "Exact primitive content and endpoint valuations give a switch-uniform conditional source bound and an equivalent completed-run price."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Exact boundary content and completed-run price — proof

***

## Exact tuple and content

Put p=243, q=128, R=115 and lambda=p/q. A native history is
q t_(j+1)=p t_j-d_j with d_j in {8,9}, all t_j positive integers,
and t_0=s the first point of its complete unique inverse history.
Every endpoint and prefix belongs to this unchanged s. Put

```text
Delta={j:1<=j<B, d_j!=d_(j-1)}, r=|Delta|>=1,
f=min Delta, l=B-max Delta,
a=Rs-d_0, b=Rt_B-d_(B-1), U=a/q^f, V=b/p^l,
A=p^(B-l)U, D=q^(B-f)V,
z_j=-(d_j-d_(j-1))q^(j-f)p^(B-l-j),
M=max(A,D), P=U_* V_*.
```

Here z_* removes the entire powers of 2 and 3 from a positive integer.
The signed primitive tuple is (A,-D,(z_j)_(j in Delta)). Its coefficient
maximum and endpoint product are different objects; P retains both
whole nonunit endpoint parts.

Telescoping the endpoint recurrence gives

```text
p^B a-q^B b=sum_(j in Delta)(d_j-d_(j-1))q^j p^(B-j).
```

The first constant run forces q^f|a; the final run forces p^l|b.
Every switch term contains q^f p^l. The first switch has exact
2-valuation 7f, the last exact 3-valuation 5l, and each has no other
prime factors. Thus the full gcd is exactly q^f p^l.
The outgoing first switch makes U odd. If p divided U, then
s_prev=(qs+d_0)/p would be a positive integer predecessor: indeed
R(qs+d_0)=qa+p d_0. Hence v3(U)<=4 at the true root.
The last switch makes V prime to 3. Its 2-part is not discarded.

The sum of the absolute unnormalized switch terms is less than
(q/R)p^B. Both endpoint terms are at least 106p^B: for the second, use
t_B>=lambda^B(s-9/R)+9/R and d_(B-1)<=9. A proper subsum with exactly
one endpoint cannot vanish. A switch-only subsum has a unique least
2-valuation and cannot vanish. The complement deals with two endpoints.
This proves nondegeneracy without deleting a term.

Ordered switch signs alternate and their magnitudes strictly decrease.
Their primitive sum has absolute value at most p^(B-l-f). Each endpoint
is larger than every switch term, so M=max(A,D), and

```text
|A-D|<=p^(B-l-f), (p-1)/p<=eta=D/A<=(p+1)/p.
```

## Completing the last run

Write alpha=v3(U), beta=v2(V). Then P=(U/3^alpha)(V/2^beta).
Substitute D=eta A and a=q^f U into the definitions to obtain exactly

```text
Z/W=theta^2 eta^(-3) 3^(3alpha) 2^(3beta).
```

If q divides V, it divides b, so the same last digit gives an integral
positive next endpoint. Repeating k=floor(beta/7) times is legal. Each
unprimitive term gains p^k, exactly the increase in the full gcd.
The primitive tuple is unchanged, V becomes V/q^k and W becomes
q^(3k)W. No earlier source is replaced. The completed beta is at most 6.
For eta>=1 the archimedean factor is eta^-1, and for eta<=1 it is
eta^-3. This proves the two displayed constants. Thus an absolute
bound on Z is equivalent, up to these constants, to an absolute bound
on W over completed runs. The same equivalence holds separately for
a fixed root, without making a root-dependent bound absolute.

## Conditional height consumer

The endpoint comparison gives
V<2p^(B-l)q^(-(B-f))U and P<=UV. Consequently

```text
p^(B-l)U <= M <= C 2^(kappa r) (UV)^(1+e).
```

Substitute the preceding bound on V, take base-two logarithms, and use
log2 U=log2 a-7f. This yields exactly the claimed inequality.
It retains the whole primitive gcd and both nonunit prices.
At e=1/2,kappa=6, comparison with (2-ell)B-1.05r has worst discrepancy
(3ell-1.8)B/4, which is positive since p^5>8q^5. Therefore an absolute
USU-half constant C would give

```text
log2 s >= (2-ell)B-1.05r-log2(115)-3/4-log2(C)/2.
```

At r=0, q^B divides Rs-d_0 and pays the constant-run case directly.
The exact growth comparison
R_*(t_B)>100log2 s-(200-100ell)B+105r-12 then yields the safe common
floor -800-50ceil(log2 C). This is a conditional consumer, not a proof
that C exists. An effective C(s) instead gives only a fixed-root floor.
All finite checks retain full native guards and complete inverse roots.
