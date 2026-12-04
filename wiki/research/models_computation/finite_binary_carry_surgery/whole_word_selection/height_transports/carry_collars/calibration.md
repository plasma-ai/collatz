---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/calibration
title: "Exact carry calibrations and counterexamples"
desc: "Source-only descents, complete collar controls, a failed local trap, and supplied-target scale optimization with the offset restriction explicit."
created: 2026-10-28T09:37:00Z
updated: 2026-10-28T09:37:00Z
---

# Exact carry calibrations and counterexamples

Use [[theory/models_computation/L9590_finite_ordinary_error_carries/_index|L9590]]
with the full native mx+s source and physical error c=n-2^e y.
The stronger offset-divided class requires eta=c/s to be dyadic.
At s=1 these coincide; at nonunit offsets the latter imposes an extra
congruence and is not necessary for native output.

## Source-only ordinary-error construction

At m=3,s=10289 the source through 19615 has type (17,10), X=19615,
N=90637 and complete maximum 141100. The prescribed radius is
R=19614. In the fixed order 0,1,-1,2,-2,... the first success is
c=107 after 214 seeds: 123 cap exits, 90 collar exits, one success.
The initial difference is 90530=2*45265. No target data enter this
construction. The output word and all its phases are

    10101101101100101
    45265,73042,36521,59926,29963,50089,80278,40139,65353,
    103174,51587,82525,128932,64466,32233,53494,26747.

The minimum is 26747 and maximum is 128932<141100. The physical
errors and exponents, in source odd-phase order, are

    c=(107,-1246,-1869,-3974,-5961,-7043/2,-2710,-4065/4,2334,3501),
    e=(1,0,1,0,1,-1,0,-2,0,1).

Thus max|c|=5961<X. Scale C=8 gives integral errors

    epsilon=(856,-9968,-14952,-31792,-47688,-28172,-21680,-8130,18672,28008).

With d_j=2^(3+e_j-1), the evidence checks every row

    C n_j-epsilon_j=2d_j y_j,
    sC+3epsilon_j-2^ell_j epsilon_(j+1)=2s d_j,

the full affine numerator, every native parity and the complete cap.
This removes an artificial nonunit obstruction to the carry test.
It is not a transfer to unit offset.

## Strict-interior offsets can succeed

The proposed obstruction max|eta|>=X/s for every distinct smaller
same-slope cycle is false. At offset 13 use

    source: 251,383,581,878,439,665,1004,502;
    target: 283,431,653,986,493,746,373,566.

The exact optimum in the dyadic eta class is 18<251/13, attained
by (18,27/4,21/2,16,12). The complete maximum-anchor collar test
with |eta|<=18 finds it from eta=18 without a target input, at
integral scale 8, giving maximum 986<1004. The fixed certificate
refutes the universal obstruction; no enumeration of all words is
claimed or required.

For comparison, offset 235 with source 893 and supplied target 1081
has minimum unrestricted |eta| radius 3/5, with values
(3/5,1/10,2/5). These eta values are not dyadic, whereas physical
errors 235eta are dyadic. If eta is required to be dyadic, its exact
minimum radius is 4, attained by (4,3/2,5/2). The complete collar
test recovers that target from the source alone. Neither version
divides an integer offset cycle into an integer unit source.

## A scale repair with a supplied target

[[theory/models_computation/L9593_dyadic_scale_minimax/_index|L9593]]
optimizes a supplied pair by a real interval intersection followed by
two neighboring allowed powers, rather than a scale census. For the
offset-10289 source through 19615 and supplied target through 20587,
the relevant exponent class is 5074 modulo 5144. The optimum uses
e=-70 and common integral scale 2^74. Its eta radius is

    10399969163860823044845/1180591620717411303424 < 9,

with complete maxima 141100>124306. The target word in this
alignment is 11001101110101100. Its full rows are reconstructed
from the two ordinary cycles and the stated exponent.

Here 9>N/s, beyond the strict interior range. More generally, once
the offset congruence is soluble, any supplied same-slope target can
be put in |eta|<B for B>N/|s| by taking a sufficiently negative
allowed exponent. This explains why a large-radius certificate or
an exact scale optimizer supplies no target-existence theorem.

## Local cap preservation is false at unit offset

The literal unit source segment 37,56,28,14,7 has odd gap 4 and
local odd maximum N=37. At radius R=2, seed c=2 gives y=35,e=0.
Its target odd iterate is 53, with e_next=-3 and

    c_next=7-53/8=3/8.

Both source odd labels exceed 3R, both carries stay inside the collar,
but 53>N. This refutes local automatic cap preservation even with a
radius below the source minimum. It is a local segment, not a claimed
closed nonterminal unit cycle.

At a hypothetical closed unit maximum N>5, its outgoing odd gap is
at least two and N=1 mod 4. Seed c=2 has next target odd phase
(3N-5)/2>N and next carry 6/2^ell<=3/2. If N=5 mod 8, seed c=1
has e=2,y=(N-1)/4 and joins the source at its next odd phase with
e=0,c=0. Source closure then takes it back to N, violating the strict
cap. These are exact seed exclusions, not a nonemptiness argument.

## Complete source-derived control searches

The ordinary-error radius is R=min(X-1,(N-1)/2). The following
domains are complete at every scale and winding by L9590.

| map and source minimum | R | seed decisions | result |
| --- | ---: | ---: | --- |
| 3x+71, 3985 | 3984 | 7969 | no accepted return |
| unit terminal, 1 | 0 | 1 | cap failure |
| 3x-1, 5 | 3 | 7 | no accepted return |
| 3x-1, 17 | 16 | 33 | no accepted return |
| 5x+1, 13 | 12 | 7 to first success | minimum 17, maximum 108<208 |
| 5x+1, 17 | 16 | 33 | no accepted return |

The offset-71 failure also agrees with the complete bounded native
graph retained in the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/selection_limits|height selection limits]]:
no smaller same-slope target exists there. No empty finite control
domain is extrapolated to unit-source nonemptiness or impossibility.
