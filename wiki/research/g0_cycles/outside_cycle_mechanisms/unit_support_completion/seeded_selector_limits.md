---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/seeded_selector_limits
desc: |
  Linked cut identities and full old-conductor cancellation leave new normalization open; exact mirror bounds delimit complete transported suppliers.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/seeded_selector_limits

***

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|fixed-seed argument]]
has a valid consumer: an ordinary higher-mean rearrangement of a maximal-mean
nontrivial positive unit-3 source is impossible. Its open supplier is full
integral normalization of one such rearrangement. The scalar/pair rank cost of
the one fixed row is justified, but it yields no exponential distinct-row excess.

## The linked source digits

[[theory/g0_cycles/unit_support/L10156_linked_padding_defects/_index|L10156 gives the exact sum of all linked cut defects]].
For seeds b_i after source row i, B=sum b_i, put

    L_i=sum_(j>i)(1+b_j),
    F_i=sum_(j<=i)(a_j+2b_j)-2b_i.

Then the padded start satisfies

    D_B(x'_0-n_0)
      =-sum_i(n_(i+1)-q)(4^b_i-3^b_i)3^L_i 2^F_i.

The right side is integral on an ordinary source. The missing statement is that
the complete D_B divides it, not that its individual factors or summands have
the expected signs. The event identity K=(2^s-m)C-D is valid for every multiplier
and fixed seed; it is a representation of the same integrality test.

Even complete old-conductor cancellation does not settle the new conductor.
On the offset-59 ordinary source word (1,2,2,2,2,1), the old conductor is 295
and ord_295(4/3)=116. Splitting 116 seeds across two source periods cancels
all of 295 while leaving the explicit nontrivial denominators in L10156.
This control refutes sufficiency over ordinary offset data; it does not refute
the missing implication on an unknown positive unit source.

Coprime conductors do not erase source information: D*n=C and gcd(D,D')=1
give n=C*D^(-1) modulo D'. Nor does writing a normalization using only its
word prove that no conditional selector can use the original integrality.
Source equations still correlate all the cut digits. A new theorem about those
correlations would be needed; the displayed identities alone give none.

## Complete transported suppliers and their mirrors

[[theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions/_index|L10155 certifies the following all-length mirror obstructions]]
by exact integer-minimum bounds and complete finite orbit checks.

| Ordinary map | Relevant extremal mean | Fixed seed exponent | Consequence |
| --- | --- | --- | --- |
| 3x-1 | nontrivial minimum 3/2 | 1 | every seeded extremal word is nonintegral |
| 5x+3 | nontrivial maximum 5/2 | 3 | every seeded extremal word is nonintegral |
| 3x+5 | largest mean below 2 is 5/3 | 2 | every seeded extremal word is nonintegral |
| 3x+13 | largest mean below 2 is 8/5 | 2 | every seeded extremal word is nonintegral |

The minimum bound concerns the orbit's minimum, not every state. For example,
the negative cycle (5,7) contains 7 although 3+2*sqrt(2)<7. The 5x+3 maximum
cycle (3,9) is nonprimitive; its use classifies all ordinary cycles. The separate
primitive cycles through 43,53,61 have mean 7/3. Their seed rearrangements are
excluded for B>=t, but no maximal-primitive-mean theorem or all-B<t exclusion
is asserted. The q=5 and q=13 sources used above are primitive.

A complete supplier whose hypotheses and deductions transport to one of these
false suppliers is refuted. An intermediate shared identity is not thereby
refuted: a unit-lattice, sign or multiplier condition may enter later. Raw
integer states and normalized states n_i/q must remain distinct. The
[[theory/g0_cycles/unit_support/L7896_primitive_offset_support/_index|normalized valuation deficit in L7896 survives common scaling]],
even when every fixed-seed prime is placed in the raw source support.

## Exact standing

The source-conditioned supplier remains unknown. Its universal successful form
is equivalent to the target through the maximal-mean consumer; this is not an
independently confirmed weaker keystone. The linked digits, mirror bounds and local
prime checks do not prove that every selector is impossible. A frequency of
zeros at individual primes is not a conclusion about simultaneous vanishing at
every prime power of the entire conductor.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|mixed-index alternative]]
retains exact factor equalities and source successors. Its local modular,
primitive-prime, norm and rational-correspondence tests leave full simultaneous
ordinary closure open. No unproved S-unit theorem is promoted or used to turn
these failures into a target conclusion.
