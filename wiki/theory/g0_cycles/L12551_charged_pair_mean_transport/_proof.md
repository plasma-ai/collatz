---
name: theory/g0_cycles/L12551_charged_pair_mean_transport/_proof
desc: "Complete author argument and qualifications for L12551."
tags: []
sources: []
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# theory/g0_cycles/L12551_charged_pair_mean_transport/_proof

Write S_c(x)=(3x+c)/2^v2(3x+c) on a positive odd source. The following result concerns the charged two-class split.
Suppose four distinct phases have signs (+,+,-,-), signed value zero,
and a common context v of length t. Suppose their next exponents are
a on the two positive phases and b on the two negative phases, a<b.
Let Z_j be the mean of the positive pair after j rows. The negative
pair has the same mean for 0<=j<=t, by the common affine context and
the initial relation.

For j<t, both members of each pair have the same next exponent. Two
odd integers with the same exponent e in 3x+c are congruent modulo
2^(e+1); their integer mean is therefore odd, since e>=1. The same
argument makes Z_t odd from either final pair. Averaging the exact
rows now proves

```text
2^(v_j) Z_(j+1)=3Z_j+c,       0<=j<t,
```

with odd positive endpoints. These are the literal exponents of the
mean trajectory, not just an affine composition.

At the split, let Y_a and Y_b be the means of the two respective
successor pairs. They are integers and

```text
2^a Y_a = 3Z_t+c = 2^b Y_b,
Y_a=2^(b-a)Y_b.                                        (10)
```

The signed child sums are 2Y_a and -2Y_b. Hence the nonzero binary
carries are Y_a,Y_a/2,...,2Y_b, with signs reversed if the pair labels
are reversed. Every one has the same odd part, namely S_c(Z_t).
Also 3Z_t+c is prime to 3, so no nonzero carry here has a factor of 3.
Consequently its fully stripped carry is exactly this actual next mean
iterate. This argument covers any two distinct exponents a,b, not just
the binary a=1,b=2 case.

The claim requires this two-class split with counts +2 and -2. It does
not turn balanced child counts, larger relations, or a three-class
split into the same mean construction. The general nonvanishing proof in L12549 keeps those other cases separate.

For the native source with word

```text
2222112211 2221222111 2222111221 2221122121,
```

forcing c=50480223258439, the common initial mean is

```text
Z_0=(x_0+x_20)/2=(x_10+x_30)/2=2771727664692551.
```

Its exact exponent prefix is (2,2,2,2,1,2,1,3). At row 4 it reaches
the stripped carry 911499921524701, as (10) predicts. At row 8 it
reaches 610330567347407, below the least source value
795087143808265. Every preceding mean-path value is at least that
minimum. No convex combination of any number of source values can
represent the row-8 endpoint. Thus a switch between positive mean
representations cannot keep this same trajectory inside the source's
value interval, regardless of how many terms it permits.

This pays a missing literalness obligation for the charged four-phase
case. It does not pay recurrence: the trajectory eventually exits below
c on this native example, whereas an ordinary mean could instead reach
the base cycle. An arithmetic mean of exceptional source states is not
known to remain in their orbit basin.
