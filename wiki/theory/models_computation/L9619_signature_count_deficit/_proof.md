---
name: theory/models_computation/L9619_signature_count_deficit/_proof
title: "Argument for L9619"
desc: "fixed-signature numerator count is below the cycle divisor."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:05:08Z
---

# Argument for L9619

***

Write a=log2(3), D=2^p-3^k and C=binomial(p-1,k-1).
At every p beyond the first integer with 2^p>3^k, one has
D>2^(p-1)>C, since C is one term of the sum 2^(p-1).
It remains to consider p=ceil(a*k).

For2<=k<=4000 the local evidence uses exact powers and binomial
coefficients. The only cases C>=D are

| k | p | C | D |
| --- | --- | --- | --- |
| 3 | 5 | 6 | 5 |
| 5 | 8 | 35 | 13 |
| 17 | 27 | 5311735 | 5077565 |

For the infinite tail put n=p-1<a*k<8k/5. The binomial expansion
of 3^n=(1+2)^n yields

    C*2^(k-1)<3^n<3^(8k/5),
    C<2*3^(8k/5)/2^k.

The imported estimate [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
p-a*k>1/(360*k^(133/10)). Since ln2>1/2,

    D=3^k*(2^(p-a*k)-1)>3^k/(720*k^(133/10)),
    D/C>2^k/(1440*3^(3k/5)*k^(133/10)).

The exact integer inequality3^100<2^159 gives the lower bound

    D/C>2^(23k/500)/(1440*k^(133/10)).

At k=4000 this is greater than 1 because
2^1840>1440^10*4000^133, checked with integers. The logarithmic
derivative is

    (23/500)*ln2-133/(10*k)>23/1000-133/40000>0

for k>=4000. The tail follows. All decimal exponents are interpreted
as the displayed rational exponents.

## Scope

The infinite argument consumes the published Rhin-based estimate recorded
in L328. This filing neither supplies the original transcendence proof
nor changes the standing or source qualification of that premise.

There are C odd-start words of a fixed signature. Even if their distinct
numerators have fewer residue classes than D, one class may be zero.
A singleton mapped to zero already disproves the contrary counting
inference; repetitions of the terminal word supply actual zero residues.
The theorem therefore supplies no universal selector obstruction and no
exclusion of a unit cycle.
