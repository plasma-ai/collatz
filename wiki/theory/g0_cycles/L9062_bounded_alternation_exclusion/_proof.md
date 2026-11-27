---
name: theory/g0_cycles/L9062_bounded_alternation_exclusion/_proof
desc: "Ordinary exclusion for two or three alternating clusters of the specified A and B blocks."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9062_bounded_alternation_exclusion/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.

The consumed external premise is [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
qualified effective measure]], namely
abs(log_2(3)-A/K)>1/(360 K^(143/10)). Its published Rhin input is
consumed with that page's provenance qualification; it is not re-derived here.
If D=2^A-3^K>0, put lambda=A log(2)-K log(3). Then
lambda>log(2)/(360 K^(133/10))>1/(520 K^14), because
log(2)>9/13 and K>=1. The elementary log bound follows, for example,
from the first three terms of 2*sum_(j>=0) (1/3)^(2j+1)/(2j+1).
Consequently

    D=3^K(exp(lambda)-1)>3^K/(520 K^14).                 (1)

Only the polynomial exponent 14 and constant 520 are used below.
Rotate to make n=n_m=max n_i. The exact comparison
(256/243)^12<243/128 gives 12 sum r_i<sum n_i<=mn and K<6mn. Delete the final
B^n and call the complement U. Its normalized prefix ratios obey

    max_prefix rho <=(4/3)*(256/243)^((m-1)n),
    rho(U)<=(256/243)^((m-1)n).

Indeed every prefix of A has ratio<=1; a prefix of B increases it
by at most4/3, and each whole B contributes256/243. From the
numerator sum, N(U)/3^K(U) is at most K(U)/3 times this prefix
maximum. For R=13N(U)-421D(U), these bounds give

    abs(R)<3^K(U)*(52K/9+421)*(256/243)^((m-1)n).

Here R is nonzero. Otherwise U would be a power of the primitive B
by L9061, whereas its positive A count contradicts equality of the
separate K,A counts. Ordinary closure and (1) therefore require

    3^(5n)<520 K^14*(52K/9+421)*(256/243)^((m-1)n).

A sufficient contradiction is the integer comparison

    9*(243^m)^n>
      520*(6mn)^14*(312mn+3789)*(256^(m-1))^n.       (2)

The exponential base 243^m/256^(m-1) exceeds1 exactly for
m<=106, by comparisons at106 and107 and the constant ratio243/256.
For each such fixed m, find a tail start where (2) holds and where
the base exceeds ((n+1)/n)^15; the latter ratio decreases. The
remainder is finite since 12 sum r_i<sum n_i and max n_i is bounded.

For m=2, (2) holds from n=17; its exhaustive remainder has268
positive rows and none satisfies D|N. For m=3, the threshold is18;
there are15570 parameter rows,15525 positive, and none ordinary.
The checker enumerates zero r_i,n_i too, chooses a maximal final
n_i, and uses the proved strict bound on sum r_i. It checks an
exact tail ratio from n=15 in both cases.

This does not bound the number of clusters in an arbitrary source.
Failure of this estimate at m=107 does not refute other estimates.
