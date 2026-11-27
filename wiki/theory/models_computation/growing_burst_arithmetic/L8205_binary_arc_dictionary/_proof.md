---
name: theory/models_computation/growing_burst_arithmetic/L8205_binary_arc_dictionary/_proof
title: "Proof of L8205"
desc: "The signed arc dictionary with its source coset at its stated scope."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# Proof of L8205

***

The literal shortcut words M0=1101110 and M1=1110110 give

    128x'=243x+287,    128x'=243x+251,

respectively. After one guarded block, a complete next block starts at x=31 mod 36. Indeed either displayed affine block law gives x'=4 mod9, and the next block begins with two odd shortcut steps, so x'=3 mod4. These two congruences give x'=31 mod36. Setting y=(115x+251)/36 gives an integer y=106 mod115 and

    128y'=243y+115epsilon,

where epsilon=1 for M0 and 0 for M1. A legal step requires y=-epsilon mod128. Conversely, with y=106 mod115 and that residue, x=(36y-251)/115 is a positive odd integer. Modulo 128 its residue is the unique residue for the indicated shortcut word, so all seven parities are exact. Its endpoint obeys the displayed affine block law and the same chart. Hence the correspondence is literal at every intermediate step. The initial block's full affine bank must be retained in any estimate on an earlier original source.

For an infinite path, y_j+1<=r^j(y_0+1). The increasing normalized sequence r^(-j)y_j has a finite positive limit C. Its tail error is

    phi_j=C r^j-y_j=(R/p) sum_(k>=0) epsilon_(j+k)(q/p)^k.

Both digits occur in every sufficiently far tail: an eventually constant digit word is impossible by the periodic-divisibility argument below. Thus 0<phi_j<1. If epsilon_j=0 then phi_j<q/p; if epsilon_j=1 then phi_j>R/p. The integer M_j=(y_j+epsilon_j)/q therefore satisfies

    delta_j=(C/q)r^j-M_j=(phi_j-epsilon_j)/q,
    0<|delta_j|<1/p,
    epsilon_j=1[delta_j<0].

Since 1/p<1/2, M_j is the unique nearest integer. The coset gives M_j=17 mod115 for positive delta_j and 79 mod115 for negative delta_j. Positivity gives M_0>=1.

Conversely take eta and its nearest integers as in the statement. The integer qM_(j+1)-pM_j equals p delta_j-q delta_(j+1). In the four sign cases (+,+), (-,-), (+,-), (-,+), its allowed interval contains respectively just the integers 0,0,1,-1, since q/p<1. Therefore it equals epsilon_(j+1)-epsilon_j. Substituting y_j=qM_j-epsilon_j gives qy_(j+1)=py_j+R epsilon_j. Since eta r^j increases and M_0>=1, all y_j>=q-1>0. The initial coset persists because p=q modR and gcd(q,R)=1. This proves the inverse correspondence and, by the convergent normalization, recovers C=q eta.

For completeness, eventual digit periodicity of period t gives q^t y_next=p^t y+R A with A>=0. Then the positive integer (p^t-q^t)y+R A would be divisible by q^(kt) for every k, a contradiction. Thus the forward strict inequalities do not hide constant tails.

The finite replay uses all binary words through length six with positive ordinary realizers and all their literal parities. Periodic real continuations certify only finite arc shadows; they are not integer continuations. At p/q=3/2, R=1, every positive integer instead has an infinite legal ceiling path, with epsilon=y mod2. This is a genuine control on any generic arc-emptiness argument and is not a Collatz counterexample.
