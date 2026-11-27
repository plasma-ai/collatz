---
name: theory/g0_cycles/L9060_uniform_variable_defect_exclusion/_proof
desc: "Uniform ordinary exclusion for the variable A defect before powers of B."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9060_uniform_variable_defect_exclusion/_proof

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
Rotate the second family to W=B2 A^r B^n. Direct concatenation gives

    13N(W)-421D(W)=3^(5n)R_r,
    115R_r=41516712*243^r-52918272*128^r,
    D(W)=2^(10+7r+8n)-3^(6+5r+5n).

For r>=1, 0<R_r<361016*243^r. Ordinary closure forces D(W)|R_r,
since D(W) is prime to three. The exact power comparisons

    (256/243)^12<243/128,  1024/729<(256/243)^7

imply r<(n+7)/12 and K<9+6n when D>0. For r>=2, positivity
requires n>=19: check the signs at (r,n)=(2,18),(2,19), and note
that increasing r decreases 2^A/3^K. Now

    3^(6+5*19)>520*361016*(9+6*19)^14,
    243*123^14>129^14.

The ratio on the second line remains sufficient for larger n, since
(9+6(n+1))/(9+6n) decreases. Equation (1) therefore gives D>R_r
throughout the entire r>=2 positive domain.

For r=1 the first positive n is 6, with D=420491770248316829
greater than R_1=28826280. Subsequent positive D grow by more than
256. For r=0, R_0=-99144; the only D<=99144 are 295 and84997,
neither dividing 99144. The next D is24062143.

Without B2 the resultant is
R'_r=51678*(243^r-128^r)/115<(4494/10)*243^r.
Positivity gives r<n/12 and K<6n. For r>=2 it requires n>=25.
The exact checks

    10*3^(5*25)>520*4494*(6*25)^14,
    243*25^14>26^14

and the same decreasing ratio prove D>R'_r. For r=1 the first
positive n is13 and its D already exceeds R'_1=51678.

The argument is applied to each presented word; it does not require
its primitive root to stay in the family. Rotation preserves full
divisibility. The unit word22 is outside these exclusions. The
determinant identity alone also holds for native 3x-1 and5x+1;
the specific sign and size bounds use positive unit forcing and
multiplier three. All native cycles retained by the evidence fail
a necessary exclusion hypothesis or retain the required divisibility.
