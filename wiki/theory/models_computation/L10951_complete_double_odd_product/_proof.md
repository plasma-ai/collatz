---
name: theory/models_computation/L10951_complete_double_odd_product/_proof
desc: "A finite arithmetic product retains source, first image, second image, unit residues and canonical halt guards."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10951_complete_double_odd_product/_proof

***

Read the canonical binary word of one positive source n LSB first. Force
its first digit to be 1 and require a final high 1 and length at least two.
The product computes y=S(n), z=S(y), using two multiplier stages. Each
stage has carry c in {0,1,2}, initially 1, and a Boolean seen flag,
initially false. An incoming digit b gives

    t=3b+c,    output=t mod 2,    new_carry=floor(t/2).

Discard zero output digits until the first 1; emit every later digit.
This strips exactly the power of two from 3n+1. Each emitted y digit is
immediately fed into the second stage, which uses the same rule. Emitted z
digits are its odd-part output. At source termination, emit all remaining
bits of the first carry, still stripping initial zeros if necessary and
feeding emitted y bits into stage two; then flush every bit of the second
carry. No padded high zeros are read as canonical digits.

For each of n,y,z retain its residue mod 3 and current binary phase mod 3,
initially (0,1). An emitted digit b updates (r,p) to
(r+pb mod 3,2p mod 3). Retain source length capped at two, y length capped
at two, and the last source digit. Thus the state fields are

    c1,seen1,c2,seen2,
    residue_n,phase_n,residue_y,phase_y,residue_z,phase_z,
    source_length_cap2,y_length_cap2,last_source_digit.

The initial state is (1,0,1,0,0,1,0,1,0,1,0,0,0). After the forced first
digit it is (2,0,1,0,1,2,0,1,0,1,1,0,1). Starting there, follow both
binary transitions from every reachable state. A preflush state accepts
exactly when source_length_cap2=2, last_source_digit=1, and residue_n is
nonzero. Flush as above; require positive canonical outputs and nonzero
residues of y,z. Mark the terminal as a halt image exactly when its flushed
y_length_cap2=1.

## Exactness and finite exhaustion

Induction on processed source digits proves the multiplication identity:
emitted raw bits plus the current carry at the next place equal 3 times
the processed source prefix plus 1. Removing its initial zeros is precisely
odd-part extraction. The same induction holds for stage two on the actual
emitted y digits, including the first flush. Residue updates count exactly
the places in the respective canonical output words. Thus every accepting
path comes from the single canonical integer read on its input, and its
outputs are exactly S(n),S(S(n)). Conversely every odd unit n>1 has an
accepting path. Both outputs are units since 3n+1 and 3y+1 are 1 mod 3
before division by powers of two. Positivity and oddness follow directly.

All fields have finite stated ranges. Breadth-first exhaustion of this
specified transition system, with no height bound, gives 289 states,
578 digit transitions and 96 accepting preflush states,2 marked with y=1.
The executable evidence reconstructs this entire finite graph and separately
tests 1546 literal inputs, including every odd unit below 4096 and structured
inputs up to 100 bits. The induction proves the all-height relation; the
finite exhaustion proves its counts; the literal tests check the implementation.

## Coupled readers and the missing cone

Attach finite natural readers to n,y,z, advancing each only when its own
digit is emitted and including each canonical flush. A reader supplied in
MSB form can be converted to LSB matrices by transposition and exchanging
its initial and final vectors. Tensor products realize products and direct
sums realize sums. Hence q(n)r(S(n)) has a finite natural representation.
The 1 test and its complement are regular, so the halt-gated function
f(1)=0, f(n)=1+F(n) also has such a representation.

To test payment of a product term attach q(n),r(y),q(y),r(z) simultaneously.
Their paired tensor coordinates give the terminal linear form
q(n)r(y)-q(y)r(z). Include a constant coordinate for a required unit margin.
At y=1 the halt gate gives payment automatically; at other terminals the
chosen weighted sum must be at least one. This requires a new construction:
finitely generated rational cones containing all initial vectors, closed
under every transition, and satisfying all terminal inequalities. The
finite arithmetic graph does not imply that such cones exist or that every
true inequality admits a finite cone certificate. L10950's fitted function
already fails at 17 -> 13, so it cannot supply those cones.
