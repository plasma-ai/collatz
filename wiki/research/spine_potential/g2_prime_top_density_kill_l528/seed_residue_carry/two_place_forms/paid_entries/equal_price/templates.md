---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/templates
title: Critical templates and unchanged-source tests
desc: Finite binary cylinders exclude three fixed translations of the critical word at every length; complete original histories delimit finite tie and translation tests.
tags: []
sources: []
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:15:00Z
---

# Critical templates and unchanged-source tests

***

## The critical word

For k odd steps let the cumulative halving sums be
A_i=floor(log_2(3^i)), i=0,...,k. This word maximizes the
deposit among words whose every prefix price exceeds one. For a
positive multiple d of four, the proposed translated word has

    C_W=C_V-d*3^k.

If realized, W(n)=V(n-d) with equal prices. The powers of two in a
candidate deposit can be decoded without branching: after subtracting
the determined earlier terms, the binary valuation of the positive
remainder forces the next exponent. Reject a nonpositive remainder,
a nonincreasing exponent, a nonzero final remainder, or a prefix
price at most one. This exact decoder rejects all 95 declared trials
21<=k<=64 and d=4,8,...,4*floor(k/16).

Three failures hold at every length. The formal critical binary-adic
source is

    z_*=-sum_(i>=0)2^floor(log_2(3^i))/3^(i+1).

Modulo 2^B only terms with A_i<B matter. This gives the following
finite certificates for z_*+d:

| d | B | z_* mod 2^B | Terms | First contracting odd / halving counts | Price |
| ---: | ---: | ---: | ---: | --- | --- |
| 4 | 33 | 7679663099 | 21 | 19 / 32 | 3^19/2^32 |
| 8 | 6 | 59 | 4 | 2 / 5 | 9/32 |
| 12 | 8 | 251 | 6 | 4 / 7 | 81/128 |

The halving count is less than B in each case, so the exact finite
residue determines every stated valuation. Every sufficiently long
critical word has this cylinder and therefore the displayed forbidden
prefix. For shorter words, the forcing difference

    U_k-1+(2/3)^k

is smaller than d. This follows from the deposit estimates in
[[theory/g2_divergence/L4738_equal_price_entry_bound/_proof|the equal-price forcing argument]]
directly, without needing a GE suffix. Thus more length cannot repair
these three fixed translations of this template. The formal z_* is
used only to certify finite residues; it is not an ordinary source.

Changing the word, rather than lengthening this template, is a real
repair: [[theory/g2_divergence/L4737_positive_prefix_tie_family/_index|the paired word family]]
does give smaller equal-price ordinary sources with positive prefix
prices. Neither result is a universal source-selection theorem.

## Complete entry banks

For a fixed original entry with k odd steps and A halvings, equality
of complete prices leaves only k earlier competitor odd steps after
the final GE suffix is factored. Its entry is y=2^s x+d with
0<=s<=A-k and 0<=d/2^s<287/115. For every such s,d and every
positive composition of A-s into k exponents, one can solve the
affine equation for the ordinary source and replay its valuations.
The three exact original histories in evidence/assets/inputs.json
have entry parameters (k,A)=(5,6),(12,16),(3,4). The complete banks
contain respectively 12,3988,8 algebra trials and no smaller positive
odd integral source, even before requiring a matching suffix.
The bank is independent of the number of later complete GE blocks.

A separate finite scan uses all 50000 sources n=3 modulo 4 with
3<=n<=200000. Each is followed while all odd-prefix prices exceed
one, with a failure cap of 256 odd steps. Every source exits by 85
odd steps; the longest is 35655. None of the 247812 retained states
gives two different originals at the same endpoint, odd count and
halving count. L4737's larger sources show why this finite observation
cannot be extended to a no-tie theorem. Without the prefix restriction,
483 and 469 already tie at 17 through exponents (1,7),(7,1), at
price 9/256.

## Fixed originals and their entire prices

The three original positive histories first reach 1 at shortcut times
536,1205,1548. Their initial entries have full prices
243/64,531441/65536,27/16. All eighteen stated inherited head
predecessors remain original forward states, with full relative gains
8/27,8192/59049,2/3. None supplies new payment. The originals start
with five, four and three consecutive odd steps; the inherited sources
start with two. They therefore miss every W_r source cylinder.

The direct fixed-input repair takes m=n-d for d=4,8,12 and follows
both complete actual histories, making no parity choices or source
replacement. All nine first meetings are after the retained GE tail
and are underpaid:

| Tail blocks | Drop | Original / competitor times | Endpoint | Q/P |
| ---: | --- | --- | ---: | --- |
| 12 | 4 | 530 / 408 | 20 | 2^122/3^77 < 1 |
| 12 | 8,12 | 530 / 305 | 20 | 2^225/3^142 < 1 |
| 24 | 4,8,12 | 1192 / 539 | 29 | 2^653/3^412 < 1 |
| 36 | 4,8 | 1542 / 1103 | 20 | 2^439/3^277 < 1 |
| 36 | 12 | 1542 / 1187 | 20 | 2^355/3^224 < 1 |

The retained tails end at times 90,184,256. Every original and
competitor is followed to 1; there is no unresolved horizon in this
test. These nine failures do not rule out other source differences,
early words or the conditioning of a hypothetical infinite minimum.
