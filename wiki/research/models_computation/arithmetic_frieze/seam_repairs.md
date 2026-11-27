---
name: research/models_computation/arithmetic_frieze/seam_repairs
title: "One-seam arithmetic and a trajectory-based successor"
desc: "Exact closure and valuation conditions isolate the failed native return and the input needed for a period-changing repair."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# One-seam arithmetic and a trajectory-based successor

***

Use a closed source m x_j+c=q_(j+1)x_(j+1), with q_i=2^a_i,
c in {-1,1}, P_j=q_1...q_j, Q=P_(n-1), B=P_n and D=B-m^n.
Shift its first label by tQ, t a positive integer. Preserving all but
the final two native exponents forces

    z_j=x_j+t m^j Q/P_j,  0<=j<=n-2,
    z_(n-1)=(x_(n-1)+t m^(n-1))/2^b.

The exact return condition is

    c(2^b-1)=tD,  1<=b<a_n.

The [[theory/models_computation/L5623_native_one_seam_cycle_decoder/_index|faithful decoder theorem]]
proves that this gives a closed positive odd integer cycle, including
all actual valuations. It asserts neither nonterminality nor maximum
decrease. For t=1, x_0+Q is the auxiliary U exchange on the chart
with only X_0 still unmutated. Thus the condition is an arithmetic
return test of an actual exchange construction.

The coefficient-5 control transfers go in opposite directions:
(13,33,83) maps to (17,43,27), whereas the latter maps to (33,83,13).
The signed (5,7) control merely rotates. These complete tests forbid a
coefficient-blind strictly decreasing interpretation.

For coefficient 3, the
[[theory/models_computation/L5624_coefficient_three_seam_ineligibility/_index|dyadic ineligibility theorem]]
excludes t=1 at every length n>=2. For any t one needs D dividing
2^b-1, so b is a multiple of the order of 2 modulo D and t is odd.
The exponent budget b<=E-n excludes every E except the least with
2^E>3^n. The exact remaining test finds no eligible integer shift
through n=10000. The analogous test admits the actual m=5 transfer.
No all-length theorem for t>1 is proved here. A fractional t with odd
denominator cannot bypass the integer input: Q is dyadic and coprime
to odd D, so it cannot make the shifted label integral.

## Letting the native trajectory choose a different period

The failure b>=a_n does not make x_0+tQ nonintegral. For odd D>1,
take b=ord_D(2), t=(2^b-1)/D and follow the actual native orbit from
the translated integer, allowing the period to change. The old formal
closing exponent is zero or negative, so its claimed edge cannot be kept.
The exact first tests are:

| Source | Translated start and actual return |
|---|---|
| (19,31,49)/5 | 79/5 -> 121/5 -> 23/5 -> 37/5 -> 29/5 -> 23/5 |
| (23,37,29)/5 | 143/5 -> 217/5 -> 41/5 -> 1/5 -> 1/5 |
| (5,11)/7 | 19/7 -> 1/7 -> 5/7 -> 11/7 -> 5/7 |
| Native m=5 control at 13 | Returns the smaller (17,43,27) cycle. |
| Native m=5 control at 17 | Returns the larger (33,83,13) cycle. |
| Repeated terminal (1,1,1) | D=37, b=36, translated integer 29716530481 returns to 1; 88 odd labels precede the first repeat. |

The evidence recomputes all these trajectories with exact rational
arithmetic, a 512-label cap and a 4096-bit cap. Exceeding either cap
fails the witness check, rather than proving nonreturn.

The first example reaches a smaller rational cycle; the third returns
to the old one. Hence a uniform strict-return claim must use ordinary
integer input and coefficient 3 essentially. The required new input
would be bounded return to a strictly smaller nonterminal cycle for
these special translated integers, with the terminal source handled
separately, or a valid terminal-fiber implication. No exchange identity
here proves it. This is a trajectory-control problem, not a completed
mutation sweep, and no claim that it is weaker than cycle exclusion
has been established.

An independent number-theoretic question is whether the finite seam
ineligibility inequality holds for every n. Its first test is the exact
range through 10000. An all-length proof would rule out this operation;
it would not itself solve cycle exclusion or repair the native decoder.
