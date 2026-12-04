---
name: theory/models_computation/L9928_window_block_prefix_bounds/_proof
title: "Three conditional bounds on native block prefixes: proof"
desc: "Global quadratic-window core payment would bound the lengths of three native block languages by explicit quadratic source-height bounds."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Three conditional bounds on native block prefixes: proof

***

Use the total window rank of
[[theory/models_computation/L9927_quadratic_window_core_reserve/_index|L9927]].
All block words below denote literal parities of one positive integer,
including their continuation and halt guards.

There is an exact finite-word refutation test for F_2, not just the bare
statement that a successful rank excludes an infinite word. Let two native
blocks have common length ell, multiplier p/q>1, and positive affine
constants. At each actual block start x_i>=3,

```text
x_(i+1) > (p/q)*x_i.
```

For a prefix of r symbols within a block write its exact affine map as
(3^a*x+c)/2^r. Therefore its ratio to the block start is at most
(3^(a+1)+c)/(3*2^r). Take C to be the maximum of these rational bounds
over r=0,...,ell-1 and the two words. Direct symbolic calculation gives:

| Language | ell | p/q | C | Least s with (p/q)^s>=C |
| --- | --- | --- | --- | --- |
| 1101110 / 1110110 | 7 | 243/128 | 127/24 | 3 |
| 110 / 101 | 3 | 9/8 | 8/3 | 9 |
| 11110111000 / 11110110100 | 11 | 2187/2048 | 2231/192 | 38 |

For any source window length N, put b=floor(N/ell). Suppose the actual
source has at least b+s consecutive native blocks. Every value through
time N is at most C*x_b: previous block starts are smaller than x_b, and
all within-block ratios satisfy the same bound. But

```text
x_(b+s) >= (p/q)^s*x_b >= C*x_b,
ell*(b+s) > N.
```

The score at this later block boundary is strictly larger than every
score in the source's N-window. If the source is a unit, the boundary is
an actual odd core, and all intermediate complete cores are units. A
telescope of payment for the window rank, using its lower bound phi at
the final boundary, is therefore impossible: at least one core edge in
this finite literal prefix fails. This proof does not require the orbit
to terminate after the prefix.

In particular, global payment for F_2 would imply the following separate
quantitative bounds for B complete native blocks from a unit core m:

```text
GE_bin:                 B <= floor(2h(m)^2/7) + 2;
110 / 101:              B <= floor(2h(m)^2/3) + 8;
the eleven-step pair:    B <= floor(2h(m)^2/11) + 37.
```

These are conditional consequences, not proved all-input bounds. For an
initial nonunit in an added language, its next block boundary is a unit;
apply the corresponding statement there. An infinite native itinerary
would thus contradict global F_2 payment. None of these consequences is
a proof of GAP1 in the reverse direction, or a uniform lower bound for
the signed R_* clock, MF, NF or HA. In particular no argument here
replaces an input-height-squared bound by the switch-uniform input needed
for those separate floors.

The first test is structural, not a larger source census. For each
language, `evidence/util/peak_capture.py` under the finite-window research owner constructs one canonical positive integer
with an alternating literal prefix of b+s blocks, takes the deliberately
short constant window N=2ell, and identifies unpaid core edges on that
same path. It checks the native equations, including n=36t-5 and
128t'=243t-d for GE, n+6 for 9/8, and n+17 for eleven. The three source
window maxima and later boundary scores are respectively
1862<1971, 1446<1477, and 199817<200249. These are failures of the
short constant-window tests, not counterexamples to F_2's quadratic
window. All ordinary-source parity and no-halt guards are replayed.
