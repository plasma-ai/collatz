---
name: theory/g1_tower/L3534_unrestricted_width_growth/_proof
desc: "A residue-cover construction with exact prefix valuations and a fully charged height bound for unrestricted packet growth."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:15:00Z
---

# theory/g1_tower/L3534_unrestricted_width_growth/_proof

***

Put k=floor(log2 w)+2 and h=2^(k-2). In particular k>=4.
The order of 3 modulo 2^k is h. One elementary verification uses
v2(3^(2^j)-1)=j+2 for j>=1, obtained by repeatedly factoring
X^2-1; the second factor has valuation one after the first squaring.
Modulo eight, powers of 3 lie in {1,3}, whereas -1 and 5 do not.
Consequently each of the following is the whole odd residue group:

```
{s*3^a : s in {-1,1}, 0<=a<h},
{c*3^a : c in {1,5}, 0<=a<h}.                         (1)
```

Start with R_0=M. If R_(i-1)=2^b u with u odd, choose a representative
c*3^a congruent to -u modulo 2^k from (1), and set

```
b_i=b,             R_i=R_(i-1)+c*3^a*2^b.
```

In the signed case, if this would give R_i=0, replace a by a+h.
The residue is unchanged, the integer term changes, and the new total
cannot also vanish. Thus 0<=a_i<2h in the signed case. In the positive
case no zero total is possible and a_i<h suffices. In either case
R_i is nonzero and v2(R_i)>=b_i+k. Hence

```
b_1=0,   b_(i+1)=v2(R_i)>=b_i+k,   V=v2(R_w)>=wk,
E=max a_i<2^(k-1)<=2w.                              (2)
```

## Nondegeneracy

Write the coordinates as M,t_1,...,t_w. The correction clocks strictly
increase; only M and t_1 have clock zero. A subset omitting either of
these two has a unique term of least valuation, unless it contains
neither, in which case the same statement holds for its first included
correction. Such a nonempty sum cannot be zero.

For a subset containing M and t_1, take its longest consecutive initial
segment M,t_1,...,t_j. If j=w its sum is R_w, nonzero by construction.
Otherwise t_(j+1) is omitted, while v2(R_j)=b_(j+1). Every later
included term has strictly larger valuation. Their sum with R_j
therefore has valuation exactly b_(j+1) and is nonzero. This proves
nondegeneracy for every subset without enumerating them.

## Both quality conventions

The signed coefficients have P=1; the positive coefficients have
P<=5^w. Substituting these facts and (2) into
V-lambda*log2(P)-kappa*E gives the two displayed bounds on the card.

For the height-priced convention put

```
Q=V-log2 M-log2 P-epsilon*log2 H,
H=max(M, |t_1|,...,|t_w|),             0<epsilon<1.
```

Every b_i<=V and every |c_i|<=P. Since M>=1 and P>=1,
H<=M*P*3^E*2^V. Therefore

```
Q >= (1-epsilon)V-(1+epsilon)log2 M
     -(1+epsilon)log2 P-epsilon*log2(3)*E
  >= (1-epsilon)wk-2*epsilon*log2(3)*w
     -(1+epsilon)log2 M-(1+epsilon)log2 P.              (3)
```

For fixed M and epsilon, (3) divided by w tends to infinity in
both versions, since log2 P<=w log2 5 and k tends to infinity.
The height cost of the coefficient 5 is included in (3), in addition
to its explicit product cost.

The integer M is the same at every width. The constructed correction
exponents may appear in any order; these tuples are not asserted to
be actual orbit prefixes. In particular, this argument does not turn
a finite realization of a word into an infinite integer orbit.
