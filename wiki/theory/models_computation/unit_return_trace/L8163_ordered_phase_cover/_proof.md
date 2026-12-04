---
name: theory/models_computation/unit_return_trace/L8163_ordered_phase_cover/_proof
title: "An ordered-phase mechanical cover at narrow spread \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# An ordered-phase mechanical cover at narrow spread — proof

***

An exponent a>=3 at an input at most M would give
x_next<=(3(2h+1)+1)/8<h for h>2. Thus all exponents are one or two.
Neither can occur alone: exponent one strictly increases positive inputs,
and exponent two strictly decreases inputs greater than one.

Suppose an exponent-one input u is larger than an exponent-two input v.
Their outputs must lie in [h,M]. Hence

    v >= (4h-1)/3,
    u <= (2M-1)/3 <= (4h+1)/3.

Two distinct odd integer inputs v<u cannot both lie in this interval of
length 2/3. Thus exponent-one inputs form the lower block in sorted order,
and exponent-two inputs the upper block. Within either block the affine
map is increasing. The largest exponent-two output is at most
(3M+1)/4<=(3h+2)/2, while the smallest exponent-one output is at least
(3h+1)/2. If these two output blocks overlapped in the wrong order, two
distinct odd outputs would lie in an interval of length at most 1/2.
So every exponent-two output is below every exponent-one output.

Let b be the size of the exponent-two input block. In zero-based sorted
rank, successor is therefore j -> j+b modulo r. A primitive cycle requires
gcd(r,b)=1. The twos occur at ranks j>=r-b, exactly the wraparounds of
this rotation. Along the orbit this is

    a_t=1+floor((j_0+(t+1)b)/r)-floor((j_0+tb)/r),

the gap-one mechanical coding.
[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|The rotation denominator theorem excludes this primitive positive-three mechanical family]].

A finite rational test enumerates all 32737 positive binary profiles
through length 16. Of these, 427 satisfy h>1,M<2h and are mechanical;
347 are primitive and have the fixed rank shift. This tests the ordering
mechanism but does not replace the ordinary-integer spacing argument
needed for the half-unit refinement M<=2h+1. The conclusion is specific
to the displayed spread; no wider order cover is claimed.
