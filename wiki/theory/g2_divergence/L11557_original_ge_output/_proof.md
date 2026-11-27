---
name: theory/g2_divergence/L11557_original_ge_output/_proof
title: "Originally paid outputs for every GE initial phase"
desc: "Complete author argument with ordinary guards and original-source scope."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# Originally paid outputs for every GE initial phase

***

For the positive shortcut map T(x)=(3x+1)/2 on odd x and x/2 on
even x, put d(x)=v2(x+1), J9(x)=(x+1)^9/2^(8d(x)), and
D(x)=sup_(h>=0)(3d(T^h x)-2h). A source is paid when its ORIGINAL J9 is smaller.
All clocks and gains in this argument start at the stated positive integers.
S denotes the divergent positive ordinary starts with cofinally bounded D.
Author-recorded proof; no independent verification or whole-target conclusion.

Put A=1110110, B=1101110, Z=n+1. In shifted coordinates

    F_A(Z)=(243Z+136)/128,
    F_B(Z)=(243Z+172)/128.

After the first block every shifted value is 5 modulo9. At every next GE
entrance it is divisible by4, hence is 32 modulo36. Two exact graphs are

    G(Z)=(17Z-76)/36,
    H(Z)=(91Z+40)/36.

Their same-label output words and deposits are:

| Graph | A output | B output | Output deposits |
| --- | --- | --- | --- |
| G | 0111110 | 1100111 | 307,324 |
| H | 1110011 | 0111110 | 216,307 |

For each edge R F_i = F_output R. Integrality of every next endpoint follows
from Z=32 mod36. Integral endpoints of odd-multiplier binary branch words
force all intermediate native parities. Both graphs are positive on these
positive inputs. These facts concern one ordinary source through the whole
continuation, not separately chosen finite lifts. G and its GE recoding are
held results; this step supplies the following complete original price split.

### 3.1 Original price in every initial case

Use the chosen graph at input clock7. If its next source bit is even, take
ONE halving of that graph value as the original m; otherwise take the graph
value itself. The following formulas are in SHIFTED coordinates M=m+1:

| First two input blocks | Graph | M in terms of original Z | d(n) | d(m), on whole continuation | paired source clock s at input t=7j |
| --- | --- | --- | --- | --- | --- |
| AA | G, then halve | (459Z-312)/1024 | 3 | 5 | 7j-8 |
| BA | G, then halve | (459Z-244)/1024 | 2 | 5 | 7j-8 |
| AB | H, then halve | (2457Z+2456)/1024 | 3 | 5 | 7j-8 |
| BB | G | (459Z-756)/512 | 2 | 2 | 7j-7 |

These are one-time ORIGINAL sources, with all their later clocks measured from
m. AA/BA have M<Z/2 and source depth at least input depth. BB has M<Z and equal
depth. For AB, Z>=40 gives M<(5/2)Z and therefore

    J9(m)/J9(n) < (5/2)^9 / 2^16 < 1.

All sources are positive. Actual binary guards, rather than formal divisibility
alone, give the displayed depths. In particular two finite input blocks alone
need not certify all seven output bits: the next input guard is consumed.
The two-block sample n=15527 gives m=6959 with depth4, not the whole-language
depth5. This is why the finite calibration omits the last unguarded output
block rather than pretending to have observed an infinite tail.

Both complete output alphabets have every odd run at most five, seams included.
Consequently, for the SAME m, D(T^s m)<=15 at every source clock, conditional on
whole GE. The original input block growth and positive graph slopes give an
unbounded source subsequence and hence divergence. Thus a complete J9 minimum
in S cannot have a whole GE word from its original start.

This is a restricted minimum exclusion, not GE_bin. The output need not have
a GE word. A later GE suffix of an arbitrary original n has an additional
original-price cost not supplied by this table.

### 3.2 The gain factor the earlier correction bound omitted

Let P_t=3^(O_n(t))/2^t and Q_s=3^(O_m(s))/2^s be gains from the TWO ORIGINALS.
At t=7j, j>=2, the exact ratios are

    P_t/Q_(t-8)=243/256       (AA,AB,BA),
    P_t/Q_(t-7)=243/128       (BB).

Input has 5j odd steps; source has 5(j-1). The removed graph prefix contains
only an even step, so no unrecorded odd-count change enters this calculation.
Interior ratios lie in the corresponding finite seven-phase set. These are
not gains restarted at the current chart. The finite test checks 98 such cuts
on each of 16 unchanged pairs, retaining both clocks and each full J9 price.

The whole original deposit bound is also explicit on this language. At graph
block cuts Y_(j+1)=(243Y_j+e_j)/128. With lambda=243/128,

    Y_j/lambda^j = Y_0 + sum_(i<j) e_i/(128 lambda^(i+1)),
    sum_(i>=0) e_i/(128 lambda^(i+1)) <= max(e_i)/115.

The bounds are 324/115 for G and 307/115 for H. If m is taken one step after
the graph origin, use that literal even-step prefix and its exact gain/deposit
to convert this finite bound to completion measured from m. All subsequent
terms remain; no refreshed endpoint price or deleted source head is used.
Explicitly, if C_raw is completion from the raw graph source and r initial
halvings are used to choose m, then C_m=2^(-r) C_raw, since the original gains
satisfy Q_(r+s)=2^(-r) Q_m(s). Thus the all-original bounds are

    C_m-(m+1) <= 209/230  (AA or BA),
    C_m-(m+1) <= 96/115   (AB),
    C_m-(m+1) <= 324/115  (BB).

These are complete sums conditional on whole GE, with the table's same m;
they are not J9 repricings or finite-tail observations.

This controls the restricted whole GE language with the same source throughout.
Nothing bounds P_input/Q_source on an arbitrary-H2 continuation once the graphs
are left. L11556 alone still does not provide that factor.

The graph G and its native recoding are already held in
[[theory/g2_divergence/L4924_guarded_original_graph_acquisition/_index|L4924]] and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/native_recodings|the native recodings account]].
The original price split and whole-origin gain/completion bounds are the
additional assertions here; no new attribution of G is made.
The unchanged native G graph is y=(17x-95)/36; H is y=(91x+95)/36.
For the signed map, H_G T_A - T_output H_G has constant residual10925/2304
on each edge; H has the negative residual. For native five the G residuals
are114481/2304 and125465/2304, again nonzero (H has their negatives).
The literal ternary-plus arithmetic is essential. No signed or quinary
cycle is excluded by the claimed conditional transfer.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
