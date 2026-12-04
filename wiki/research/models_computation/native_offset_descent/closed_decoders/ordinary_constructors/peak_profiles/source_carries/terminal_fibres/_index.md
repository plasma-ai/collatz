---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres
title: "Finite terminal fibres and the closed-source gap"
desc: "Fixed entries and arbitrary finite histories do not force nonterminality; exact source-future guards reject the constructed fibres but remain unproved for every reached state."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-12-04T04:12:38Z
---

# Finite terminal fibres and the closed-source gap

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/construction|construction]]: An exact recurring affine row yields arbitrarily long finite ordinary histories followed by a smaller terminal target; their full P/Q future rejects the decisive branch.

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/evidence/_index|evidence/]]: Exact integer and rational checks; the prose states the infinite reductions and remaining limitations.

***

The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/_index|ordinary source-carry construction]]
uses P=12122,Q=1212122,A=PPQ,B=PQ and
z=(13x-319)/93312. The source is one positive ordinary closed orbit,
with actual residue z=10 modulo 13 and incoming Q. The target must
stay strictly below its unchanged complete maximum M and avoid 1.
This page separates that missing implication from finite ordinary paths.

[[theory/models_computation/L9724_pumped_terminal_fibres/_index|L9724]]
proves that the fixed allowed entry 16z+27 can reach 1 before the
source leaves P/Q, despite every target production being smaller than
an actual source production. Repeating an exact (75,119) row permits
arbitrarily long finite source futures, and additional ternary congruences
permit any finite A/B past. These are finite traversals, not ordinary
recurring cycles. Its whole-future repair bounds the decisive target
exponent by three on every such prefix and excludes its terminal endpoint.

[[theory/models_computation/L9725_terminal_congruence_density/_index|L9725]]
explains the arithmetic flexibility through a seven-value terminal basis.
It has no height assertion for arbitrary residue classes. The proof pages
of the two claims contain the proofs and native height accounting. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/construction|construction page]]
and [literal witness checks](evidence/main.py) keep the tests and the
remaining scope. All conclusions are author-recorded.

## Debt is a sufficient route, not a necessary count constraint

For t matched odd steps put sigma_t=B_t-A_t and
h(u)=log2(1+1/(3u)). Telescoping gives

    sigma_t=log2(y_0/y_t)-log2(x_0/x_t)
            +sum_(j<t)h(y_j)-sum_(j<t)h(x_j).

A bounded positive integer target is eventually periodic, of some type
(n',E'). Thus sigma_t/t tends to E'/n'-E/n. It is terminal exactly
when this limit is 2-E/n: every nonterminal ordinary cycle has labels
at least three and E'/n'<=log2(10/3)<2. A subterminal rate together
with an all-depth height bound would therefore suffice for descent.

For a fixed initial affine coupling, two-sided bounded debt also suffices
for a closed coupling: source phase, target integer label and debt then
range over a finite set, and b_t=y_t-alpha_0*2^(-sigma_t)*x_t is
fixed by that tuple. Coefficient denominator restrictions must be
justified from the initial coupling; the coefficients need not be units.
No theorem here forces bounded debt or equality of the two cycle ratios.

Growing debt does not erase the source. For integer y, 0<z<2^K and
y=2^(-K)z+b, the identity z=2^K*(ceil(b)-b) recovers z exactly.
A rational countercontrol is supplied by the following 3x+5 integer
cycles divided by five:

    187,283,427,643,967,1453,1091,1639,2461,1847,
    2773,2081,781,587,883,1327,1993;
    23,37,29.

Their rational 3x+1 types are (17,27),(3,5), and their complete maxima
are 8324/5 and 116/5. The coupling starts y=4x-145. At 51k matched
steps its debt is 4k, slope 4/16^k and offset
23/5-(4/16^k)*(187/5), which is dyadic. Strict nonterminal descent
and unbounded debt coexist. This refutes the rational extension of a
necessary-debt claim, not an ordinary 3x+1 cycle conjecture.

## Tests of the entire source period and of multiple entries

For the rational complete source words AABBBBB, ABBABBB, ABABBBB,
AAABBBBBBBB and ABBBABBBABB, every cut and the seven seeds
(s,b)=(4,27),(7,223),(8,447),(9,849),(10,1731),(10,1761),
(11,3643) give 301 entries H=2^s z+b. Exact native continuation
finds 185 height failures and 116 height-safe prefixes through 5000
odd steps, with no target closure. Six further literal boundary inputs
retain their entire source window and a complete near-critical period:
one fails height at 1028, and five survive 5000 with debts 1974--2188.
The [evidence inputs](evidence/assets/period_boundaries.json) retain the
six words and states. These sources are rational; their failures do not
refute the ordinary closed-source hypothesis and their finite successes
do not prove all-depth control.

On the explicit base terminal ray, seed (11,3643) joins seed (4,27)
after thirteen odd steps and also reaches 1 at step 96. The other five
eventually exceed the particular local payer 3x_0+1, first at a
production numbered 23, 328 or 900. This is not a comparison with an
unknown closed source's global maximum; several failures occur after
the finite source already escapes. The ensemble at its global scope
remains open.

## A separate family with an entry chosen from the source

For comparison, put D0=5077565=2^27-3^17, N0=65536 and t=4719546.
For k=287526+1001140j, j>=0, let

    r_k=(N0+t*2^k)/D0,
    H_k(z)=2^(-k)z+1-r_k/2^k.

Exact modular powers give 2^1001140=1 modulo D0 and
N0+t*2^287526=0 modulo D0. Also 2*13*3^7 divides t. Hence
r_k is positive integral, 10 modulo 13 and has an integral incoming Q;
x_k=(93312r_k+319)/13 and its incoming-Q preimage are positive odd.
For the rational A fixed point z0=N0/D0,

    r_k-z0=t*2^k/D0,
    0<1-r_k/2^k<1,
    H_k(z0)=1-t/D0>0,
    H_k(r_k)=1.

The actual source shares any prescribed m native A blocks once k>=27m,
by the dyadic difference from z0; the original coordinate adds seven
bits. All target productions equal four and are below an actual source
production. Over m blocks the counts are (17m,27m) versus (17m,34m).
These states are not asserted reachable from any fixed seed. This is a
finite-source counterexample to entry-only sufficiency; L9724 separately
supplies the fixed-entry construction. The evidence verifies the modular
progression and literal native prefix without expanding 2^k. Neither
family asserts ordinary source closure.

## Exact remaining links

1. **Open:** every terminal-producing zero reached from a specified
   entry on one closed ordinary source has a usable forbidden source
   prefix, or some other full-period obstruction to terminal absorption.
   L9724 proves this only for its explicit infinite pumped family.
2. **Open:** the selected actual native continuation stays below the same
   M at every depth. Local payers and finite successful prefixes do not
   supply the assertion.
3. **Open:** short peak profiles, completely failed grouped divisibility
   tests and the complement of all certified source alphabets admit a
   successful selector or another smaller ordinary nonterminal cycle.

Together these are the universal supplier equivalent to L526 by least
maximum and vacuity. No weaker keystone is asserted. No additional
recognized open-problem implication is known. Finite terminal density
does not refute a construction whose proof uses the entire closed source.
The native forbidden-prefix mechanism has exact successful tests;
its all-state version and the simultaneous height assertion remain the
next mathematical input. No negative-real exclusion, arbitrary graph
size argument or converse Z-number bridge replaces that input.
