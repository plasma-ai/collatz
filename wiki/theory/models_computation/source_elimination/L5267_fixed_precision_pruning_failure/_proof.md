---
name: theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_proof
desc: "Smaller canonical inverse values in a fixed ternary residue cannot dominate every continuation, even in one positive incoming tree."
tags: []
sources: []
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:40:00Z
---

# theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_proof

***

Fix M>=1 and put P=2*3^M, s=2P+M+2. Choose the positive odd
representative z of

    (3^(s+2)-1) 2^(-(P+3)) mod 3^(s+3),

adding the odd modulus to the least representative when needed. Because
P is a multiple of six, z=1 mod 9. The integers

    x=(4z-1)/3, y=(2^(P+2)z-1)/3

are positive odd, 1 mod 3 and x<y. They are canonical heads in the
same incoming tree. Since v3(2^P-1)=M+1, v3(y-x)=M.

After the legal I_2 step write x_1=I_2(x), y_1=I_2(y). Then

    x_1+1=(16z+2)/9,
    y_1+1=(2^(P+4)z+2)/9.

The defining congruence gives v3(y_1+1)=s. Their difference has
valuation M-1, so v3(x_1+1)=M-1. In particular,

    rho(y_1)/rho(x_1)
      < (2/3)^(s-M+1) 2^P
      = (8/9)^P * 8/27 < 1.

The s inverse O letters from y_1 are legal and yield the canonical head

    p=(2/3)^s(y_1+1)-1.

From x_1 only M-1 such letters are legal; the next one fails. Also p<x:
after multiplying the comparison of p+1 with x+1 by nine, it suffices
that (2/3)^s(2^(P+4)+2)<12. Its first term is
16(8/9)^P(2/3)^(M+2)<=128/27 and its second is less than 2,
which proves the required inequality.

At M=1 the exact values are z=59273317, x=79031089, y=5057989717,
s=15 and p=15400959. The ranks after I_2 are 105374786 and
15400960. The evidence replays the construction for M=1,2,3,4;
the algebra above proves all M.

## Scope and controls

The comparison refuted is reuse of every future word from the smaller
representative at fixed ternary precision. The smaller representative may
have other good continuations. Nor is z asserted to lie before first
forward rank descent for some specified original. This is not a no-go
theorem for an adaptive selector or a minimum over all words.

These are positive integer inverse paths. The local obstruction is
compatible with the cycles of 3x-1 and 5x+1: no termination inference
is drawn for any map. The explicit congruences, inverse denominator and
canonical-rank formula used here are those of 3x+1 only.
