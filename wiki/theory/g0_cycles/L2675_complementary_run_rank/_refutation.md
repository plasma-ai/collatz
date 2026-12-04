---
name: theory/g0_cycles/L2675_complementary_run_rank/_refutation
desc: "Tails two, three and four give two fully admitted complementary targets with larger original rank."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2675_complementary_run_rank/_refutation

***

Take K=15, A=24, D=b=2428309 and

```text
e=(2,1,1,2,2,1,1,2,2,2,1,1,2,2,2).
x=(58176829,44239699,67573703,102574709,77538109,
   58760659,89355143,135246869,102042229,77138749,
   58461139,88905863,134572949,101536789,76759669).
```

Every entry is positive and odd, and 3x_i+b=2^e_i*x_(i+1), including
the wrap. The word has primitive period 15. Its pair starts are 1,5,10,
and its maximum is 135246869.

Select only the pair starting at 10, and then the complementary pair
starts 1 and 5. The target words are

```text
v=(2,1,1,2,2,1,1,2,2,1,1,2,2,2,2),
u=(1,1,2,2,1,1,2,2,2,2,1,1,2,2,2).
```

Both have primitive period 15. Their unique positive odd integer cycles
have maxima 164640149 and 147843989 respectively, both greater than the
source maximum. Their complete states and coefficient lists are exact
inputs in `evidence/assets/complement_witness.json` under the
[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|evidence owner]].

For the virtual word f specified in the statement, gcd(R_f,Y^15-2^24)=1.
Exact polynomial division reconstructs the two quotients F_v,F_u and
checks F_v R_f=R_v and F_u R_f=R_u modulo Y^15-2^24. In both cases
the common denominator of all coefficients together with F(-2)/5 is
15728640, coprime to 2428309. Thus both satisfy the complete certificate,
not merely the scalar target test. The retained checker regenerates
these fractions, compares the full witnesses, and verifies all actual
rows and rank comparisons.

The tempting averaging identity is valid. For complementary selections,

```text
V_S+V_Sc=W+YW/4,
H_S+H_Sc=C+YC/4.
```

Selecting every pair rotates the source, and the cofactor identity
follows by applying b(Y-3)^(-1). However, division by the different
forcing entries changes the coordinate weights, and the two maxima
occur at different positions. Even leaving the largest source peak
unselected is insufficient: selecting only the pair at 10 does that
and still increases maximum. The
[[theory/g0_cycles/L2674_positive_inverse_run_descent/_index|source-coordinate rank inequalities]]
measure the missing increase instead of inferring it from the sum.

This refutes the stated changed-forcing implication. It says nothing
about existence of nontrivial positive ordinary cycles.
