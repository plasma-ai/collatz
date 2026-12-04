---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/controls
title: "Native controls and offset calibration"
desc: "All-r insertion exclusions, rational-source failures, original native maps and full-height controls."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Native controls and offset calibration

***

The ordinary source premise is literal integer closure, as exposed by
[[theory/models_computation/L9627_integral_source_quotient/_index|L9627]]. Rational unit sources of minima 19/5 and 5/7
have nonintegral quotient coefficients. They cannot provide actual
ordinary source cuts for the projection rules. The terminal unit cycle
has no positive projected odd seed; its repetitions also show why
regularity cannot be assumed. The component counterexample L9625 keeps
this same terminal source.

## Original all-r exclusions

For the original terminal-block insertion test, the full candidate
divisor is q^r*Q-a^r*A. The retained exact controls are:

| Control | Q | A | q | a | Fixed numerator | First divisor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3x-1 through 5 | 8 | 9 | 2 | 3 | -4 | -11 |
| 3x-1 through 17 | 2048 | 2187 | 2 | 3 | -2224 | -2465 |
| 5x+1 through 13 | 128 | 125 | 32 | 25 | 36 | 971 |
| 5x+1 through 17 | 128 | 125 | 32 | 25 | 48 | 971 |
| Rational unit 19/5 | 32 | 27 | 4 | 3 | 14 | 47 |
| Rational unit 5/7 | 16 | 9 | 4 | 3 | -2 | 37 |

In the positive cases q>a and Q>A, so the positive divisor strictly
increases with r. In the negative cases a>q and A>Q, its absolute
value strictly increases. The first absolute value already exceeds the
nonzero fixed numerator, excluding every r>=1. For the terminal unit
cycle the numerator is zero and the output remains terminal. These are
all-r conclusions, not extrapolation from a finite panel.

For the offset-235 source 893,1457,2303,3572,1786, w=11100 and D=5.
The edited numerator budget is 5*(893-235)=3290. The complete range
4^r*32-3^r*27<=3290 is r=1,2,3, and only r=1 divides the budget. It gives

    445,785,1295,2060,1030,515,890.

The full maximum falls from 3572 to 2060. This is native offset-235
arithmetic; replacing the source by its quotient by 235 does not make
it an ordinary unit source. L9628 constructs this output directly from
the source's phase 893, with its full signed proper arc and seed cost.

## Controls for the enlarged constructions

The evidence applies the full-ring certificate, centred seeds and literal
odd projection to the original 3x-1 cycles through 5 and 17 and the
5x+1 cycles through 13 and 17, always using the original offset and
multiplier in dynamics. It does not interpret the coefficient-3 centred
identity as an identity for multiplier 5.

Independent complete finite-height graphs below the control maxima
recover only the allowed smaller native cycles: below 10 for 3x-1,
only the fixed point 1; below 136, that fixed point and the cycle through
5. Below 108 for 5x+1, only the cycle {1,3,8,4,2}; below 208,
that cycle and the cycle through 17. These checks preserve known native
cycles rather than allowing a universal signed/coefficient-free descent.
For offset 233, L9629 records the complete all-period obstruction.

The older ordinary seed for U=11011010 is also replayed: its least unit
exponent is 158 and its endpoint is 2^150, so the retained endpoint has
151 bits. Every new cost calculation includes all prefix heights.
