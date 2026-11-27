---
name: research/g0_cycles/nonaffine_words/antiperiod_admission/half_consumer
desc: "The sound half-period decoder consumer and an exact full-E counterexample to automatic decoder membership."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/antiperiod_admission/half_consumer

***

## What the consumer proves

Let an original primitive nontrivial ordinary source have actual halves
U,V of counts (t,R), and put H=2^R-3^t, E=2^R+3^t. Define
B=C(U)+C(V), h=v_2(B), and c=B/2^h. If c is the carry of a positive
word W of counts (t,R), then W supplies a nontrivial ordinary cycle
of smaller original period.

Indeed ordinary admission gives H|B; H odd gives H|c. Every rotated
carry has the same reduced denominator, so its rational orbit propagates
as a whole integer orbit with exact exponents. The source slope gives
log_2(3)<R/t<2. No constant positive exponent word has a slope in this
interval; the target is therefore nonconstant. Its primitive period
divides t and is strictly less than the original 2t. No maximum guard
or repeated presentation is used.

At fixed (k,a), the decoder is exact: for k>1 subtract 3^(k-1) from
the proposed carry, require a positive even difference, take its exact
valuation e, divide by 2^e, and recurse at (k-1,a-e). Require positive
remaining letters and terminal carry 1. This is equivalent to literal
fixed-point realization, not a substitute for it.

## Full E cancellation does not supply the decoder

Take

    U=(1,1,3,2,1,3), V=(5,1,1,1,1,2), (t,R)=(6,11),
    C(U)=1441, C(V)=6995, H=1319, E=2777.

Then C(V)-C(U)=2E, but B=8436 has h=2 and odd part c=2109.
The decoder takes 12121 and ends with residual carry 9 instead of 1.
Thus the proposed first implication, from full E cancellation to
decoder membership, is false.

The source conductor is 1319, and at that native forcing its phases are

    5537,8965,14107,5455,4421,7291,
    2899,313,1129,2353,4189,6943.

The folded seed follows 2109 -> 3823 -> 3197 -> 5455 and joins the
period-twelve source. H has not cancelled. This is a rational/native
counterexample to the E-only assertion, not an ordinary-source
counterexample to a two-factor supplier.

[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|The paired-word language]]
extends this exact mechanism to arbitrary original period and normalized
minimum, while checking every eligible half cut. Its
[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|single-loop ordinary exclusion]]
requires the full H information and explicit additional inputs.

**Verification.** The argument and witness are author-recorded. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/_index|portable replay]]
checks the displayed values, terminal failure, literal merge and full
conductor.
