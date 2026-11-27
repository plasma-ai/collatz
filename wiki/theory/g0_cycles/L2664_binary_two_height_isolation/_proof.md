---
name: theory/g0_cycles/L2664_binary_two_height_isolation/_proof
desc: "A bounded nonzero sparse carry cannot vanish modulo D/5; two exact small cells and a qualified logarithmic tail complete the bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2664_binary_two_height_isolation/_proof

***

Every state of a nontrivial ordinary cycle is at least three. The product
of its ordered rows gives 3^K<2^A<4^K, hence K<A<2K. The cells K=1,2
contain no nontrivial source satisfying these conditions. Both 2 and 3
are units modulo N=D/5.

## The nonzero local residual

Let c_i=3^(K-1-i)*2^h_i for the binary base profile. Changing native
heights i,j by z,w changes the unnormalized carry by
c_i(2^z-1)+c_j(2^w-1). A later common normalization multiplies by a
unit modulo N. Since the base carry is zero, preserving admission is
equivalent to this change being zero modulo N.

If i,j are nonadjacent, choose their ordering along the shorter cyclic
arc. Its length d is at most floor(K/2) and its binary exponent total B
is at most 2d. Positivity at each changed height's two unchanged
neighbors forces z,w in {-1,0,1}. Clearing the unit monomial and a
possible factor of two gives

```text
N | 3^d*a+2^B*c,
a=2(2^z-1), c=2(2^w-1) in {-1,0,2}.
```

For a nonidentity change this integer is nonzero. If both terms have
opposite signs, exact cancellation would make a positive power of 3
a power of 2. Its absolute value is at most

```text
B_K=2(3^floor(K/2)+4^floor(K/2)).
```

If the two changed heights are adjacent, write the three surrounding
binary letters as a,b,c. Positivity of
(a+z,b+w-z,c-w) bounds z in [-1,2] and w in [-2,1]. Clearing the
monomial and quarters leaves

```text
4(3(2^z-1)+2^b(2^w-1)).
```

There are thirty nonidentity legal cases over the eight binary triples.
Every residual is a nonzero integer of absolute value at most 52.
The retained evidence enumerates this entire bounded list. The possible
algebraic cancellation b=2,z=1,w=-2 is not legal: it gives a negative
middle letter. One-height changes are covered by setting either height
change to zero; after the count exclusions below K is large enough to
choose the adjacent unchanged phase.

It remains to prove N>max(52,B_K) at the counts of an actual nontrivial
ordinary source.

## Exact finite reduction

The condition 5|D is A=3K modulo 4. For each 2<=K<=1200, take the
least A satisfying this condition and 2^A>3^K. The value is computed
exactly from bit_length(3^K), followed by adjustment modulo four.
If A>=2K, there is no ordinary count in this case. Otherwise compare
D/5 with max(52,B_K) using integers. Increasing A increases D/5.
The only exceptions are:

| K | A | D | All positive words | Ordinary admitted words |
| --- | --- | --- | ---: | ---: |
| 3 | 5 | 5 | 6 | 0 |
| 6 | 10 | 295 | 126 | 0 |

There is no larger admissible A below 2K in either exceptional case.
Enumerating all increasing prefix sequences in these two cells gives
the displayed complete counts and no carry divisible by D. Thus neither
cell can be the counts of the source in the statement. The base profile
need not be an ordinary source; this exclusion uses the theorem's
separate actual-source premise.

## Infinite tail

The exact bound consumed from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is
abs(log_2(3)-p/q)>1/(360*q^(143/10)). Reduction of A/K, if necessary,
only strengthens its use with q<=K. Put delta=A log 2-K log 3>0.
Then delta>log(2)/(360*K^(133/10)).

For t>0, 1-exp(-t)>t/(1+t). Apply this at the lower comparison value,
which is less than 1/360, and use 2/3<log 2<1. It follows that

```text
D/2^A > 1/(720*K^(133/10)),
D/5 > 3^K/(3600*K^(133/10)).
```

At K=1201 the evidence verifies the exact integer inequalities

```text
3^(10K) > 2^(10K)*14400^10*K^133,
3^10*K^133 > 2^10*(K+1)^133.
```

The ratio (1+1/K)^133 decreases with K. Induction therefore gives
(3/2)^K>14400*K^(133/10) for every K>=1201, and hence

```text
D/5 > 4*2^K > max(52,B_K).
```

This rules out divisibility of every nonzero sparse residual above.
No restriction to the first positive density is used. The proof
consumes L328 only with its recorded published-source qualification;
the finite script checks these exact certificates, not the literature
theorem.

## Scope and controls

The [[research/g0_cycles/trace_integrality/cofactor_slices/paired_runs|changed-forcing controls]]
at E=5 and E=25 do have successful one- or two-height fifth repairs.
Their residual is much smaller than D, and their repairs change the
carry modulo D/5. They therefore do not meet this theorem's admission
requirement. Negative-forcing native cycles have D<0, and five-map
cycles have another multiplier. The theorem leaves nonbinary initial
profiles, more than two height changes and cross-density constructions
untouched.
