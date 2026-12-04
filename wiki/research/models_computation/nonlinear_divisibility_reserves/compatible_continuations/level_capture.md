---
name: research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/level_capture
title: "Height capture and the level-exit reserve"
desc: "A finite level-search rank has an exact criterion, quantitative stopping consequences, and three conditional block bounds."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Height capture and the level-exit reserve

***

[[theory/models_computation/L9929_level_exit_reserve/_index|L9929]]
defines Lambda_N(x) as the maximum height in the source's first N(x)
actual steps, stopped at 1. Its finite exit search G gives
S_N(x)=2^Lambda_N(x)+G(x), S_N(1)=0. It is total without any
termination assumption. For all original sources, strict payment is
equivalent to HRC_N (every future height is already captured) together
with absence of a nonterminal positive cycle.

This changes the needed inequality from a squared-height score to a
height maximum. It does not eliminate a stopping bound: global payment
implies sigma(x)<=2^Lambda_N(x)-2<=2^(h(x)+N(x))-2. For
N(x)=4^(h(x)^2), both HRC_N and cycle exclusion remain open.

## Comparison with the quadratic score window

Put P(h)=4h^4+4h^3+3h^2, the proved upper bound for F_2 in
[[theory/models_computation/L9927_quadratic_window_core_reserve/_index|L9927]].
If F_2 pays every odd unit core, its normalized full unit rank at
height h is at most h+P(h). Indeed, the initial odd run is a prefix
of the full core, so its odd lift is bounded by F_2, and even powers
contribute only their halving count. A nonunit reaches a unit after
at most h+1 steps, at height at most h+1. Thus every source has

```text
sigma(x)<=2h+2+P(h+1).
```

For h>=3 this is less than 4^(h^2). One can bound its left side
by 13(h+1)^4; the inequality holds at h=3 and persists because
the exponential ratio is 4^(2h+1), larger than the polynomial
ratio ((h+2)/(h+1))^4. The h=2 cases x=2,3 are literal finite
paths. Hence each N-window contains the halt: HRC_N and cycle
exclusion follow, and S_N pays. No converse or strict separation
between these two candidate payment statements is proved.

## Finite tests and the correct compressed diagnostic

The finite table below includes **all 2046 odd inputs from 5 through
4095**, of which 1364 are ternary units. It is not the unit-only
table attached to F_2. Here N=floor(c h^2).

| c | A level rise inside the first core | Actual S_N core-payment failures | Score-window core failures |
| --- | ---: | ---: | ---: |
| 1/4 | 68 | 64 | 88 |
| 1/2 | 111 | 82 | 131 |
| 1 | 7 | 6 | 5 |
| 2 | 0 | 0 | 0 |

A level rise causes a failed single T-edge, but may be followed by
a larger compensating drop inside the core. At c=1 the actual path
41->62->31 has Lambda values 11,12,10 and endpoint ranks
2049,1025. Its cost2 leaves positive margin1022. Counting internal
rises as failed compressed payments would give the wrong diagnosis.

At N=4^(h^2), the declared 721 original inputs include all 191
literal packet edges and yield 462129 distinct checked T-edges.
The minimum core margin is zero, at 7->13 of weight4. These are
finite tests only. The evidence checks that every sampled stopping
suffix fits inside its stated huge window before using the shorter
suffix computation; it does not assume a general stopping oracle.

On the signed 3x-1 cycles through 5,17 and 5x+1 cycles through
13,17, respectively, S_N is constant at 32,512,512,256. The
finite fallback therefore rejects global strict descent on each.

## Three separate conditional prefix consequences

Use each original positive integer and retain the full parity, entry
and halt guards. The block recurrences in original coordinates are

```text
GE:      128 n' = 243 n + c,   c in {251,287},
110/101:   8 n' =   9 n + c,   c in {5,7},
eleven: 2048 n' =2187 n + c,   c in {2363,2491}.
```

For a prefix of B complete blocks with ratio p/q, positivity gives
n_B>(p/q)^B n_0 for B>0. Under HRC_N, put
D=Lambda_N(n_0)-h(n_0)+1. Since n_B<2^Lambda and
n_0>=2^(h(n_0)-1),

```text
B log_2(p/q)<D<=N(n_0)+1.
```

The exact inequalities 243^10>2^9*128^10,
9^6>2*8^6 and 2187^11>2*2048^11 give, respectively,
B<10D/9, B<6D and B<11D. They are conditional consequences
of HRC_N for the three distinct languages. They do not establish
HRC_N, the old signed R_* floor, MF, NF or HA, or any converse
to full-unit payment. Cycle exclusion is not needed for this
conditional prefix calculation, since all three block maps grow.
