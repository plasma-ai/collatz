---
name: research/models_computation/finite_binary_carry_surgery/offset_calibration
title: "Least-offset cycles and the bounded-basin test"
desc: "Complete native-offset cycles calibrate transported suppliers; the isolated 2617 basin defeats a stronger geometric repair without becoming a unit counterexample."
tags: []
sources: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:00:49Z
---

# Least-offset cycles and the bounded-basin test

***
For positive odd s, the identity T_s(x)=s*T_1(x/s) holds on odd-denominator
rationals and on 2-adic integers. An integer T_s cycle normalizes to a
rational unit cycle with reduced denominator dividing s. Its binary
expansion is finite exactly when that denominator is 1. Thus literal
unit injection together with a finite zero high boundary is additional
information, but no theorem restricts every use of that information to
a particular common-divisor transfer.

## Complete least-heavy controls

Let E=2*(odd count)-(period). Complete finite graphs below each source
maximum give these controls:

| s | minimum | maximum | period, odd count | smaller cycles |
| --- | ---: | ---: | --- | --- |
| 71 | 3985 | 52174 | 27,17 | three zero-excess cycles |
| 149 | 667 | 11596 | 42,26 | (149,298) |
| 991 | 6481 | 53756 | 42,26 | (991,1982) |
| 2617 | 10339 | 33122 | 15,9 | (2617,5234) |

The three smaller offset-71 cycles are (71,142) and

    29,79,154,77,151,262,131,232,116,58;
    31,82,41,97,181,307,496,248,124,62.

Every source has minimum at least 3s and positive excess. These are
least-heavy cycles of their literal maps, not merely minima in a bounded
period search. For 149,991,2617 the only smaller cycle is the scaled
terminal one. The positive normalized lower bound, zero-excess cycles
below the maximum, and an escape-aware minimality potential can therefore
hold without a smaller heavy output. A proof that transports all of its
hypotheses to these sources cannot force such an output. This does not
classify all possible source-dependent uses of offset 1.

The three controls 71,149,991 admit no cyclic partition into two or more
rotations of a common shorter equal-type block; all dividing block counts
and cyclic cuts are tested. The two type-(42,26) controls share

    D=2^42-3^26=25*149*991*502829.

Their unit conductors are 149 and 991. Both word numerators therefore
vanish modulo 25*502829; comparing them there is vacuous. Modulo the full
D their gcds with D differ, which precludes a unit-multiple relation
between those two particular residues. Neither calculation is a general
prohibition on changed numerators selected from whole source labels.

## Strengthening the control to the entire bounded basin

For a source C of maximum M, let B(C) contain all integers in [1,M]
whose literal orbit stays there and enters C. It is exactly reverse
closure from C under 2y and the positive odd inverse (2y-s)/3.
For a hypothetical nonterminal unit source, B(C) excludes 1 and 2.
This is stronger than merely requiring the source minimum to exceed 2.

For the 149 and 991 controls the basin minima are 395<3*149 and
2745<3*991. The 71 basin minimum is 2301>3*71, but it has additional
smaller zero-excess cycles. Thus those three examples alone do not test
the conjunction of a unique smaller terminal cycle and basin minimum
at least 3s.

[[theory/models_computation/L5218_isolated_offset_basin/_index|L5218 supplies the missing counterexample]].
For s=2617 the complete bounded basin is exactly the 15 source vertices,
with minimum 10339>3s, and the only smaller cycle is (2617,5234).
Hence the strengthened offset-uniform basin-floor proposal is false.
The source's normalized unit point is 10339/2617, not an integer.

A basin minimum m is odd. If m>s, then 3m+s is 2 modulo 4, since
otherwise two forward steps reach (3m+s)/4<m within the basin. It has
no smaller positive odd inverse neighbor. At s=1 these local facts give
m congruent to 3 or 7 modulo 12. A transient basin minimum may be
divisible by 3; coprimality of cycle vertices cannot be extended to all
bounded ancestors. These local restrictions do not supply a small basin
point.

## Escape is not absorption

Cycle minimality excludes smaller bounded nonterminal cycles, not escape
from the bounded graph. At every even M>2, T_1(M-1)=(3M-2)/2>M.
Thus bounded absorption below M is not an automatic unit property.
Allowing escape and later return makes absorption an additional,
unproved convergence assertion. The
[[theory/models_computation/L5209_minimal_cycle_seam_rank/_index|minimality potential]]
correctly retains escape anchors; it does not justify replacing them by
eventual terminal return.

The target and its whole-source supplier remain open. The
[[research/models_computation/finite_binary_carry_surgery/block_extraction|conditional block transfers]]
and [[research/models_computation/finite_binary_carry_surgery/source_row_reassembly|integer row constructors]]
pay integrality and complete height for specified structures. The missing
implication is that a hypothetical closed unit source supplies one of
those structures, or another jointly valid construction.

From the repository root, [the common evidence entry](evidence/main.py)
reconstructs each control and exhausts its literal bounded graph. For 2617
it also checks every inverse branch and the full basin equality. Discovery
searches and saved output are not premises of these finite conclusions.
