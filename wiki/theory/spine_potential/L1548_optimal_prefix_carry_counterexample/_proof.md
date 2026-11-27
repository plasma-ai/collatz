---
name: theory/spine_potential/L1548_optimal_prefix_carry_counterexample/_proof
desc: Complete author argument with exact integer guards and stated scope.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:17:00Z
---

# theory/spine_potential/L1548_optimal_prefix_carry_counterexample/_proof

***

## Exact witness and finite cutoff

Use the shortcut map and write the affine formula for a word of length N
and P odd symbols as 2^N*y=3^P*n+C, C>=0. The actual 64-step word from
28923 is

```text
1101101111111101110010001110111001110101001011110111101110010011
```

It has P=42, endpoint y=171584, and every nonempty prefix has 3^P>2^N.
Its clock is A=109418989131512359209/18446744073709551616. Hence

```text
y/A=3165166135143379704479744/109418989131512359209,
y/A-28923=440712492647739077837/109418989131512359209>4.
```

Any better clock A'>A at the same endpoint has positive source
m<=y/A'<y/A, since its carry is nonnegative. Thus m<=28927. This
is the positive-source guard of
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543]],
specialized to this endpoint; there is no bound on the candidate word length
or odd count in this reduction.

## Complete finite certificate

The retained program follows EVERY integer 1<=m<=28927 until its first
repeated state. All repeat by step 195, and the largest visited state is
53179010. Before first repetition the only hit of 171584 is from 28923
at time 64 with 42 odd inputs. The program records the length and odd
count of every eventual cycle and checks its clock is strictly less than
one. Therefore any later repeated hit has a smaller clock than its first
hit. This exhausts all possible better-clock sources, all lengths and
all odd counts, proving that A is the maximum and V(171584)=1/A.

The finite loop's declared fail-safe bound is 10000 steps: reaching it
without repetition is an explicit failure, including under python -O.
No success is inferred from a time cutoff. All witness inputs are the
displayed constants, and no saved success file is read.

## Scope and controls

This disproves the proposed bound four for globally coefficient-optimal
finite prefixes. It says nothing about a carry bound conditional on one
infinite minimum-completion divergent orbit. Source 28923 is not claimed
divergent. The certificate uses positive 3x+1 carries and the observed
contracting eventual cycles of a finite interval. Those computations are
map-specific; neither 3x-1 nor 5x+1 can inherit them without a separate
check. This is a counterexample to a proposed auxiliary bound, not to
Collatz.
