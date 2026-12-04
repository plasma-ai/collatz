---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/selection_limits
title: "The unproved arithmetic supplier and its exact obstructions"
desc: "Formal reducibility, small residual resultants, raw trace closure and positive mixtures do not force a smaller native unit cycle; the signed full-numerator repair retains its open input."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# The unproved arithmetic supplier and its exact obstructions

For coprime (p,k), the normalized source height polynomial has one
monomial in each residue modulo k. It is divisible in Z[x] by
G_k=1+x+...+x^(k-1). However G_k(theta) is a unit modulo D, since
(theta-1)G_k(theta)=theta^k-1=1. All nontrivial source divisibility
lies in the residual R=H/G_k. Merely locating the compulsory geometric
factor supplies no native integrality.

## Formal factors and residual size

At offset 71, the source through 3985 has word
111011111010101110100011100, type (27,17), D=5077565, and normalized
minimum 3985/71>5. Its canonical H has degree 53 and residual

    R=x^37-x^36+x^33-x^32+x^27-x^26+x^24-x^22+x^20-x^19
      +x^17-x^15+x^14-x^12+x^10-x^9+x^7-x^2+1.

The residual is irreducible over Q by the retained exact polynomial
check. A source-integrality implication forcing an additional useful
formal factor has not been proved. This offset example has conductor
71, not 1, so it refutes only an offset-uniform factor assertion.

If D divides R(theta), then D divides Res(R,x^k-2). This necessary
condition would exclude the source if the nonzero resultant were
strictly smaller in absolute value than D. That word-uniform bound is
false. Exact values are:

| source word | D | Res(R,x^k-2) | Res(R,x^p-m) |
| --- | ---: | ---: | ---: |
| 11100, m=3 | 5 | 9 | 7 |
| offset 71 source, m=3 | 5077565 | -192861129725955 | -27823140646528257325 |
| 3x-1 source through 17 | -139 | -54905 | -104389 |
| offset 10289 source | 72023 | 155575 | 187621 |

The gcd with D of each of the offset-71 resultants is 71515; for the
negative native control it is the full 139. The size comparison alone
therefore cannot distinguish the required positive unit case.

The repair is arithmetic in the quotient algebra, permitting scalar
division and binary carries rather than requiring formal reducibility.
[[theory/models_computation/L9589_positive_height_transport_obstructions/_index|L9589]]
shows exactly why positive multiplication without scalar division is
too rigid in coprime type. Signed four-term and difference-quotient
repairs can create power vectors, but signs do not preserve the decoder
or caps. The retained signed certificates instead check every obligation.

## A finite range is not existence

The complete two-phase range in
[[theory/models_computation/L9587_two_phase_divisor_selector/_index|L9587]]
uses a changed coordinate to list every possible weight. On the
offset-71 source all 16 phase directions meet an adjacent-power
obstruction before the native test. Other offsets fail either power
closure or native phase divisibility. Nothing about finiteness forces
an accepted parameter at unit offset.

More strongly, the complete native graph strictly below 52174, the
maximum of the offset-71 source, contains only the terminal offset
cycle through 71 and the cycles through 29 and 31 of type (10,5).
There is no smaller cycle of the source's type (27,17). This is an
obstruction to every same-type native descent on that offset source.
It does not exhibit a nonterminal unit cycle.

## Torsion averages and the whole positive cone

The native carry family in
[[theory/models_computation/L9588_threefold_height_carries/_index|L9588]]
passes power closure and the full native divisor. Raw trace closure is
not automatic: the offset-13 source through 131 has reduced trace
(7,13,10,7,13), and division by 3 does not make a power vector.

Even arbitrary nonnegative rational multipliers cannot repair both
that source and the offset-10289 source: L9589 exhausts their complete
smaller native target sets and proves that every unique quotient is
signed. This is an all-degree obstruction on those sources. Allowing
signed quotients succeeds on both, so the obstruction is not a general
ban on arithmetic transport.

Choosing the balanced target by itself is also insufficient at unit
offset. Its primitive height polynomial G_k0 is a unit modulo its
primitive D0. If D0>1 it cannot be a native unit cycle. Hence a quotient
aimed at that target must fail the native condition on any hypothetical
unit source. The successful offset carries are not transferred by
dividing their labels by s.

## Exact remaining input

The open statement is a consequence of (K-3I)U=C with ordinary positive
integer U/C and complete source closure that forces a nontrivial
dyadic/native transport, with every signed slack paid when necessary,
or rules out the residual source profiles. Formal factorization, the
resultant bound above, raw trace positivity, and independent residues
do not supply it. This is unknown, not refuted by the offset witnesses.

The scalar and signed repairs have actual successful first tests. The
next mathematical task is therefore source-dependent full numerator
valuation and cap-slack selection, not a larger insertion-parameter
census and not selection of a target already known to be smaller.
