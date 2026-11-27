---
name: theory/models_computation/L9697_neighbor_predecessor_obstruction
title: "L9697: forced neighbor predecessors exclude an entire block language"
desc: "Width matching determines a predecessor and a modulo-three filter; the A=(1,2), B=(1,2,4) language fails at every phase."
tags: []
sources: []
id: L9697
statement: "In a positive ordinary 3x+1 cycle let p->x have exponent a, let a_0 enter p, and put v=v_2(x+1), y=(x+1)/2^v. A width-matched neighbor target whose total exponent is reduced by one must have incoming exponent b=a+v-1 and predecessor q=(p+(2^a-1)/3)/2. The predecessor is an odd integer exactly when a is even; then x>1 implies q<p, y<x and 3q+1<3p+1. For a even, q is divisible by three exactly when (a=2 mod6 and a_0 odd) or (a=4 mod6 and a_0 even). For a odd, y is divisible by three. Thus every phase of any cyclic word in A=(1,2), B=(1,2,4), including every repetition, fails this literal target decoder. At its ordinary macro cuts x=48w-5 with w a positive integer, and A,B act by w->9w/8 and w->(27w+11)/128; their respective input conditions are 8|w and w=47 mod128."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:05:01Z
---

# L9697: forced neighbor predecessors exclude an entire block language

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9697_neighbor_predecessor_obstruction/_proof|_proof]]: The forced predecessor, two modulo-three exclusions, the ordinary cut lattice and the exact limit of repetition.

***

The [_proof.md](_proof.md) proves the necessary local filter and the
ordinary cut lattice. It also records why arbitrary successful finite
prefixes after repetition cannot supply a target return.

**Standing.** Author-recorded tier 0. The statement is conditional on
an ordinary source; it produces no ordinary nonterminal cycle.
It excludes one literal transformation on this language, not the language
itself. [[theory/models_computation/L9698_integral_delayed_block_descent/_index|L9698 supplies a complementary strict descent on a substantial part of it]].

## Verification

The [[research/models_computation/native_offset_descent/closed_decoders/evidence/_index|exact predecessor, macro-map, prefix and control checks]]
replay the finite witnesses. The all-phase assertion follows from the
displayed local congruences.

## Roadmap

The stated local obstruction is proved. Ordinary-source coverage by
other transformations remains open.
