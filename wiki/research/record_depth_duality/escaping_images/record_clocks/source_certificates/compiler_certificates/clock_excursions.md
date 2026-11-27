---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/clock_excursions
desc: "Signed native carries escape a finite inverse-floor plateau; closure counterexamples and occurrence costs leave source-aware coverage unpaid."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T22:56:33Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/clock_excursions

***

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry|endpoint-history method]]
has an exact recurrence, but a bounded native clock cannot supply
uniformly growing source floors. The
[[theory/models_computation/L9581_bounded_native_clock_floors/_index|clock-floor bound]]
requires unboundedly small intermediate slopes or unbounded block
lengths. The following construction retains temporary signed
excursions, including an excess of output odd steps over the input
odd steps consumed so far.

## Signed carry identity

Write qY'=pY+D_e, p=3^h,q=2^b. Consume input backwards and use
a native inverse block w of length b, H odd symbols and offset B.
For a partial map

    F(Y)=(3^max(s,0)Y+c)/3^max(-s,0),

put K=max(s,0)+h, J=max(-s,0)+H. Its next state is

    s'=K-J,
    c'=[3^max(s,0)D_e+q c-3^max(-s,0)B]/3^min(K,J).  (1)

Retain integral c'. If the numerator is not divisible by that
power of 3, the corresponding inverse is not dyadic at any dyadic
input: the coefficient of Y has at least that ternary valuation.
A final s>=0 pays the complete odd budget. The complete original
input cylinder and native parity replay remain part of the
certificate; no intermediate source is replaced.

At depth j, s_j=hj minus consumed output odds. Temporary negative
s can be repaid. For E_9 the backward (input, native word) pairs

    (1,100),(1,001),(0,100),(0,011),(1,111),(1,110),
    (1,011),(1,100),(1,011),(1,111),(1,001),(1,110),
    (1,101),(0,111),(0,111),(0,111)

give successive states

    (1,2),(2,11),(3,44),(3,53),(2,22),(2,26),(2,29),(3,98),
    (3,107),(2,38),(3,121),(3,128),(3,134),(2,44),(1,14),(0,4).

This proves the positive-carry base identity used by
[[theory/models_computation/L9582_native_nine_eighths_pump/_index|the exponential E_9 pump]].
Its increasing signed deficit is necessary to evade the bounded-clock
theorem. The displayed factors have no occurrence cover on all formal
nonperiodic codes, and their zero prefixes already have a stronger
direct divisibility bill. They identify a mechanism, not a paid
ordinary-integer exclusion or a characteristic hard-factor construction.

## Failed closure inductions

Call a positive dyadic rational safe if every dyadic native inverse
history stays at least 1. Denominator descent decides safety exactly.
The E_9 maps A_0(Y)=(9Y+5)/8 and A_1(Y)=(9Y+7)/8 do not preserve it:

| Safe x | Map | Image as an affine native word at 1/2 |
| --- | --- | --- |
| 1803/1024 | A_0 | 21347/8192 = T_111111010010(1/2) |
| 537/256 | A_1 | 6625/2048 = T_1111101100(1/2) |
| 569/512 | A_0 | 7681/4096 = T_11110110010(1/2) |
| 569/256 | A_1 | 6913/2048 = T_1111011100(1/2) |

The last two safe inputs are units modulo 3, so that restriction
does not repair closure. These rational states are not asserted to
occur along the E_9 orbit of 1 or any infinite ordinary integer orbit.

Requiring a forward native word to avoid consecutive even steps
also fails. Set

    W=11101101101101110101010101010101,
    V=11111111111101010001110100100.

W has length 32 and 20 odds, while V has length 29 and 19 odds.
Exact affine composition yields

    T_V(3(Y+1)/8)=T_W(Y),
    T_W(1)=8883448573/2147483648.

The new predecessor at Y=1 is 3/4<1, and the corresponding source
floor is Y>=5/3. This identity has literal native integer paths on
the complete original cylinder, checked at two lifts. The affine
evaluation at 1 is not called an actual integer trajectory. No
global shortest-counterexample assertion is made.

## Finite repairs and the live continuation

Exact signed ternary searches with -4<=s<=6, |c|<=3000 and depth
at most 60 test equal-length native blocks. Restricting E_9 inputs
to no 000/no 111 reaches 5914 states and gives no floor above 3.
The binary macro reaches 1707 states and gives no floor above 0.
Allowing native lengths b-1,b,b+1 and signed dyadic exponent v,
with -3<=s<=4, -3<=v<=3, |c|<=1500 and depth at most 60, reaches
10700 states for E_9 without triples and 3124 for the binary macro,
again without such gains. These are exact finite searches inside
the stated rectangles, not no-go theorems outside them. The E_2187
word-10 witness is retained in the endpoint-history account.

The next construction must allow unbounded signed excursions and
pay their gain on codes avoiding the zero runs in the pump. A carry
growth or occurrence-cover theorem on the no-triples language is a
precise proposed continuation, already first-tested by these finite
searches. It remains unrefuted; enlarging another bounded rectangle
alone cannot prove unbounded gain. Actual-source coverage, original
endpoint costs and each grammar's separate clock still need proof.

No claim here excludes a control cycle. The 3x-1 cycles through
5,17 and 5x+1 cycles through 13,17 remain intact, and they are not
strict divergent record paths. All statements have author standing.
