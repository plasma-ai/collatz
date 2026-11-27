---
name: theory/models_computation/L9498_paired_block_valuation_resets/_proof
title: "Literal switching family and two-edge separation"
desc: "Congruences produce positive unit sources with arbitrary switching reset height."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Literal switching family and two-edge separation

Here F_c(n)=(243n+c)/128, with c=251 for 1110110 and c=287 for 1101110.


Let V_c(n)=115n+c. On its own c-block,

    V_c(F_c(n))=(243/128)V_c(n).

Thus nu2(V_c(n)) drops by seven. It is finite at every positive integer;
floor(nu2(V_c(n))/7) pays one per c-block. These binary valuation readers
have finite integer-matrix realizations: a finite binary affine carry
transducer for V_c, followed by an affine zero counter until the first
one. Terminal carry flushing is bounded and can be handled in finite
control. This is a usable one-block certificate, not a solution of
the two-block problem. It is compatible with the failure of the more
restricted base-six positive-product class.

The two centres differ by 36, of valuation two. At a legal block source
its active centre has valuation at least seven; the other has valuation
two. If the next block switches centre, the previous active valuation
must have been nine, but the new active valuation can be arbitrarily
large on actual positive integers.

Here is a uniform literal construction. For distinct c,c' in {251,287}
and R>=7, set D=115*243 and C=128c'+115c. Choose a positive odd s
with

    2^(R+7)*s = C mod D,
    n=(2^(R+7)*s-C)/D >1,   n=1 mod3.

The first congruence has a solution since D is odd. Adding multiples
of 2D preserves it and oddness, makes n positive, and changes n by
2^(R+8), so residue 1 mod3 can also be imposed. Then

    y=(243n+c)/128,   115y+c'=2^R*s,
    115n+c = 512*(2^(R-2)*s+(c-c')/4)/243.

The bracket is odd; hence the source's active valuation is exactly
nine. The other source valuation is two. At y they are respectively
two and R. Both endpoints are positive units, n executes the c-word,
and y executes the c'-word. These are composed, literal guards.

For R=10, two such block edges are

    178855 --1110110--> 339547,
    463963 --1101110--> 880807.

On the features (nu2(V_251),nu2(V_287),max,min,length_2,1), their
drop rows are respectively

    ( 7,-8,-1,0,-1,0),
    (-8, 7,-1,0,-1,0).

Their sum is (-1,-1,-2,0,-2,0). Therefore no nonnegative linear
combination of those six features pays even one per allowed block.
The required two-block margin would be two (or ten when obtained by
telescoping five odd payments per block). The local evidence entry point replays
both seven-step guards and the following switch, and also tests the
uniform construction at R=7,9,10,20,40,80.

This excludes the stated combined-counter repair. It does not exclude
signed/clipped counters, general binary matrix readouts, or a more
correlated comparison. Lifting arbitrarily long finite switches also
does not produce an infinite ordinary integer.
