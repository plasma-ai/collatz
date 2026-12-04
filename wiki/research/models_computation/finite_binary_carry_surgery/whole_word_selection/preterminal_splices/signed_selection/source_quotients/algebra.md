---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/algebra
title: "Certificate classes and their exact limits"
desc: "Formal identities, factor carriers, local polynomial denominators and their separating counterexamples."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Certificate classes and their exact limits

***

Use S_w,F_w and the torsion coordinates of [[theory/models_computation/L9622_torsion_exponent_coordinates/_index|L9622]].
Its entire integral ring is necessary: [[theory/models_computation/L9625_component_cycle_transfer/_index|L9625]] refutes
transmission through an arbitrary positive real component. In the coprime
case the universal factor R_k is a unit at the entire required modulus,
but that says nothing about every other cyclotomic factor.

## Formal identities and factor carriers

[[theory/models_computation/L9623_formal_cycle_certificate/_index|L9623]] classifies affine and polynomial formal
certificates: the target is a power of a same-signature formal descendant.
It includes only the stated Laurent polynomial expressions. Numeric
inverses conditional on source divisibility are outside that classification.

For a given coprime source, factor s_w over Z[t], ignoring Laurent units.
Put into h every irreducible factor, with its full multiplicity, whose
value at tau has nontrivial gcd with N. Put the remaining factors into c.
Then s_w=h*c and gcd(c(tau),N)=1 by construction. Literal source closure
forces h(tau)=0 modulo N; hence every legal same-signature word whose
polynomial is divisible by h is native integral. This is a complete
finite identification of a sufficient carrier, not proof of another
legal multiple or of a smaller maximum. The modulus must divide
2^p-m^k; arbitrary odd moduli do not support these coordinates.

Two exact native successes keep this sufficient channel useful. At
offset 359, the source 111011110100000 through 113 has signature
(15,8), effective modulus 73 and maximum 4582. The target
000111010011101 has maximum 1990. Their common exponent factor has
degree 18; after removing R_8, its degree-11 factor is noncyclotomic.
The source cofactor is a unit at the whole effective modulus 73.
At offset 281, the source 10010110000 through 37 has signature
(11,4), effective modulus 7 and maximum 592. The target 00010100101
has maximum 328, with a Phi_6 carrier. Both source and target retain
all native integer phases. These are effective-modulus native transfers,
not ordinary unit transfers.

Their ordinary representation costs are retained as well. Use the actual
source arc 0:M->M/2 and rotate each target to its minimum Z:

| d | Z | U | Delta | J | h and full interval | Native e | Unit-prefix e |
| ---: | ---: | --- | ---: | ---: | --- | ---: | ---: |
| 359 | 209 | 11101001110100 | 26207 | 54562974 | 2082 in (1186,2291) | 4018 | 3493 |
| 281 | 41 | 1010010100 | 1967 | 501585 | 255 in (0,296) | 64 | 15 |

For d=359, A_U=6561,S_U=15257 and |U|=14. The native canonical
prefix maximum is (27*2^4018-103133520)/52488; the separate unit-prefix
maximum is (27*2^3493-287280)/52488, both after three steps.
For d=281, A_U=81,S_U=287 and |U|=10. Those maxima are
(3*2^64-219180)/162 and (3*2^15-780)/162, both after one step.
Each seed is (2^e-d*S_U)/A_U and ends at 2^(e-|U|), with d=1 only
for the separate unit-prefix calculation. Both native seed shifts are
integral and negative. These exact costs are distinct from target heights.

The complete carrier control checks include the terminal unit source,
all four original negative/coefficient-5 cycles, and the declared
offsets 5,13,233,235,281,359. For the native source through 1489 at
offset 233 no other word passes this carrier test; for the source
through 1907, 11 other words pass but none has a smaller maximum.
This is a specified-class failure, as L9626 demonstrates.

Cyclotomic factors can carry the modulus. At (p,k)=(13,8), D=7*233,
tau=122 modulo D and tau=3 of order 6 modulo 7. The legal native word
0000111111101 has a Phi_6 factor carrying 7. The general cyclotomic
degree bound is phi(n)<=degree, not n<=degree. For example the legal
word 11000 of type (5,2) has exponent polynomial t^5+t^2 with a Phi_6
factor although its degree is 5. This is not a nonterminal unit
signature; it refutes the unrestricted degree assertion only.

## Tested repairs and their scope

The untwisted S-unit channel also has exact examples. At signature
(15,8) the pairs

    001010101011101 -> 001100110101011,
    001011010010111 -> 001101010101101

have ratios in both directions in Z[beta][1/6], beta^8=32768.
Their complete rational unit maxima respectively decrease from
157798/26207 to 113716/26207 and from 144028/26207 to 107398/26207.
They are not formal descendant pairs. The exact ratio, inverse and
every rational phase are reconstructed by the evidence. If an ordinary
source satisfies the required modulus, the untwisted identity transmits
it; these rational calibrations do not assert such a unit source.

Formal descendants can also decrease the rational maximum: the exact
type-(15,8) pair 000110011110011 -> 000011011011011 has
s_source dividing s_target and maxima 199540/26207 > 197200/26207.
Therefore neither this channel nor the S-unit channel is ruled out by
a general height ordering. Their bounded frequencies do not decide the
unit-source existence implication.

A sign twist can create an S-unit relation. The counterexample refuting
[[theory/models_computation/L9631_twisted_cycle_transfer/_index|L9631]] changes the evaluation prime and loses native
integrality. Exact tests at signatures (13,8) and (15,8) give respectively
8 and 23 unordered reduced-norm pairs, and 10 and 16 ordered sign-twisted
S-unit pairs. These are complete counts at those two signatures, not an
unbounded statement about embeddings or norms.

Allowing a carrier to divide a doubled word does not itself pay the new
factor H=Q+A. For source 000011111101 of type (12,7), the noncyclotomic
factor is

    h=t^19-t^18+t^14-t^13+t^12-t^11+t^9-t^8+t^7-t^6+t^5-t^3+t^2-t+1.

It occurs in no other same-signature necklace. Of all 81752 necklaces
of type (24,14), 36 exponent polynomials carry h, one is a square and
35 are not. Only the square has numerator divisible by H=6283.
For example 000000001111110111111101 carries h but has residue 5058
modulo H. This is a complete finite failure of this particular repair.
It is not a prohibition on arithmetic new-factor payment. Indeed the
source equality S_w=D*X always implies S_w+2*A*X=H*X; source labels
can transmit information beyond a bare divisibility class.

[[theory/models_computation/L9624_full_ring_cycle_transfer/_index|L9624]] repairs transmission at the original prime by
allowing polynomial denominators. [[theory/models_computation/L9626_isolated_source_descent/_index|L9626]] is a genuine
native descent beyond the three earlier sufficient classes. Its exact
HNF criterion solves the specified-pair question. Its local valuation
description is source-dependent and determines all lifting depths, but
it still constrains the same legal coefficient vector. No independence
of residues or existence of a legal capped solution follows.

The source quotient of [[theory/models_computation/L9627_integral_source_quotient/_index|L9627]] makes this limitation
explicit: for regular sources the arithmetic certificate is equivalent
to native integral closure of a supplied target. For the singular source
through 1489, its certificate even preserves a 7-adic order of three
although literal native closure asks for only one factor 7. No blanket
method obstruction follows from either observation.
