---
name: theory/g0_cycles/L2323_stable_canonical_gap_cylinders/_proof
desc: "Three exact product cylinders preserve actual canonical close gaps under every remaining block completion."
tags: []
sources: []
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# theory/g0_cycles/L2323_stable_canonical_gap_cylinders/_proof

***

## Inputs and statement of the certificates

Use the PS product law of
[[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]].
The exact words are the three files word_190537_1.json,
word_190537_5.json and word_15601_29.json under the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/_index|PS evidence assets]].
Input numbers identify the retained words, rather than a random generator
that must be recreated. At each word, fix the first 32 climb blocks and
last eight descent blocks to their retained values. The closing row is
deterministic. Every other block remains free under its original law.

For three labels, lift their states to a common dyadic annulus and order
them increasingly. If their weights are l_i,l_j,l_k, use the actual
primitive vector (l_j-l_k,l_k-l_i,l_i-l_j), or (1,-2,1) when all weights
agree. Normalize each nonzero form by stripping the factors two and three
from its actual combined numerator. The following intervals enclose the
signed difference N(T_1)-N(T_2); the displayed endpoints are exact
rationals with denominator 10^9.

| K | Input | First presentation | Second presentation | Actual (v2,v3) branches | Lower numerator | Upper numerator |
|---|---:|---|---|---|---:|---:|
| 190537 | 1 | (1,20,28) | (7,38,51) | (1,2), (7,3) | 492746616 | 493136707 |
| 190537 | 5 | (9,15,32) | (10,12,28) | (1,4), (3,6) | -1181251533 | -1180706950 |
| 15601 | 29 | (0,21,32) | (0,22,25) | (1,3), (2,2) | -1446419907 | -1445744699 |

Each interval excludes zero and lies inside (-2,2).

## Exact extrema for the whole free product

Write the block recurrence y_(j+1)=r_j*y_j+beta_j, with
P_j=product_(i<j)r_i and rho=3^K/2^E<1. Fix the blocks containing support
labels, and express a fixed normalized form against row zero with leading
coefficient R. On a free arc without a support label, put

```text
Tail=sum_(support t after the arc) gamma_t*P_t,
q=Tail+rho*R/(1-rho).
```

The closed recurrence, or the exact response identity of
[[theory/g0_cycles/L2321_ps_response_small_ball/_index|L2321]], gives

```text
Delta Z=q*Delta beta_j/P_(j+1).
```

The sign of q is constant on the arc and every P_(j+1) is positive.
For a free interval [a,b) within one region, m=b-a blocks with multiplier
r have terminal-offset extrema

```text
B_min=beta_min*(r^m-1)/(r-1),
B_max=beta_max*(r^m-1)/(r-1).
```

Its contribution to the form has endpoints
q*(B_min-B_actual)/P_b and q*(B_max-B_actual)/P_b, in sorted order.
Separate free intervals are separate product coordinates. Summing their
endpoint changes gives the exact global minimum and maximum for the
fixed form. Both endpoints are attained by choosing the corresponding
block extremizer everywhere on each interval.

The replay reconstructs the entire two extremal exponent words, recomputes
their closed literal numerators, and verifies equality with these endpoint
form values. Only exact integer and rational arithmetic decides the
enclosures in the table.

## Why these are actual canonical norms on every completion

The reference calculation alone would not prove this: arbitrary changes
can alter canonical coefficients, signs and prime valuations. All three
must be preserved.

For a source numerator n_t, a fixed future row segment of total exponent
at least b determines n_t modulo 2^b, because its homogeneous multiplier
has odd numerator. A fixed segment of c preceding odd rows determines n_t
modulo 3^c, because the denominator powers of two are units there. D is
fixed throughout this law. For each form, fixed future segments covering
max(s_1,s_2)+1 binary bits and max(t_1,t_2)+1 preceding rows therefore fix
its exact branch. The forty specified blocks cover all these segments,
including segments that wrap past the deterministic closing row.

They also fix every exponent from row zero to the largest support label.
Each support state, and each fixed coefficient form, is consequently an
affine function of x_0. Every closed state increases with each free offset.
The replay sets all free offsets first to their minima and then to their
maxima and checks that every support floor height is identical at the two
extremes. The same height therefore holds throughout the cylinder.
Neither triangle in any row uses the all-equal-height fallback. Its
primitive vector is fixed up to sign as the one-dimensional kernel of
the sum and weight rows, regardless of the annular ordering. Both fixed
form signs agree at the two x_0 endpoints and so throughout the cylinder.
Exact branches, canonical coefficients and signs are therefore fixed.

This proves that the response extrema are extrema of the actual signed
norm difference, not merely of an auxiliary fixed-coefficient expression.
Label-block-only extrema also lie within (-2,2) in these examples, but
that weaker conditioning does not preserve all actual recipes and is not
used for the claim.

## Size and interpretation

There are 44936 climb blocks and 5396 descent blocks in either large word;
44904 and 5388 respectively remain free. Their number of completions is
4^44904*2^5388=2^95196. In the small word, 3647 climb blocks and 434 descent
blocks remain free, giving 2^7728 completions. Fixing 32 four-way and eight
two-way choices has probability 4^-32*2^-8=2^-72 in all three cases.
Thus close-gap probability conditional on this cylinder is exactly one.
The distinct gap also certifies that each completed source is proper:
on an integral source, distinct normalized integer values differ by at
least two.

This finite failure of residual-entropy decay does not contradict a
possible eventual recipe-rarity bound as K grows. No infinite sequence
of these cylinders or uniform asymptotic lower probability is proved.
Nonzero response and a long unused arc do not by themselves supply the
response amplitude needed by a small-ball estimate.

Verification: complete finite certificate at author tier 0. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/_index|exact replay]] recomputes
all extrema, primitive forms, branch coverage and forty fixed blocks.
The argument concerns rational sources; it is not a cycle exclusion for
3x+1 or either control map.
