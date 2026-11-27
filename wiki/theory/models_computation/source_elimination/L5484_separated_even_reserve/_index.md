---
name: theory/models_computation/source_elimination/L5484_separated_even_reserve
desc: "A uniform inverse-ancestor barrier for literal prefixes whose even letters follow at least two consecutive odd letters."
tags: []
sources: []
id: L5484
statement: "Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Let n be a positive odd integer and let w be a nonempty literal forward word of n of the form (O^a1 E)...(O^ab E)O^c, where b,c>=0 and every ai>=2. Put t=length(w), q=number of O letters in w and d=v3(n). There is no positive integer m<n and no r>=0 such that T^r(m)=T^t(n) and the first r steps of m contain at most q+d odd steps. The inverse clock r is unrestricted."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:55:00Z
updated: 2026-10-27T02:29:44Z
---

# theory/models_computation/source_elimination/L5484_separated_even_reserve

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_proof|_proof]]: An affine defect comparison and its small positive carry exceptions prove the all-clock original-reserve barrier.

[[theory/models_computation/source_elimination/L5484_separated_even_reserve/evidence/_index|evidence/]]: Exact smaller-source comparisons, a broader-grammar counterexample, signed boundaries and native control cycles.

***

The [proof](_proof.md) is author-recorded at tier 0. It compares two
inverse paths at the same odd-step count, using the exact affine defect
X=2^h Z+c. A finite set of exceptional carry states and an infinite forced
predecessor chain prove the comparison for arbitrary word length. The
original integer's valuation then permits the additional d odd inverses.

This includes all finite words made from OOE and OOOE, and prefixes of
those words. It does not exclude a fixed positive integer following that
grammar forever. Such a branch, an exit from the grammar, and an inverse
path spending beyond q+d are distinct remaining cases in the
[[research/models_computation/recursive_source_guards/_index|original-source coverage sketch]].

For a canonical-rank application, the odd count must include the complete
literal path from the candidate's least representative. The statement names
one literal meeting value; it is not an unproved extension to every member
of that meeting's quotient fiber.

The condition on odd runs is essential to this proof. A literal no-EE
counterexample with clocks 36 and 34, multiplier 3/4 and companion
(3n+11)/4 is retained in the proof and [evidence](evidence/_index.md).
Thus merely forbidding consecutive even steps does not give this barrier.

The result complements
[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253's inverse-reserve barrier at a different, guarded packet exit]].
Neither result prevents a merger at a later meeting or after the stated
original ternary allowance is exhausted.

## Roadmap

The stated all-clock barrier is closed at author standing. Its complement
requires an inverse word beyond the reserve or a changed meeting; the
[[research/models_computation/recursive_source_guards/_guard_closure|same-original guard recursion]]
retains those possibilities without asserting global coverage.
