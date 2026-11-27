---
name: theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_proof
desc: "Author proof of L9017 with its native admission hypotheses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_proof

***

For the native-three coefficient 3^o/2^u, a live parity word has exactly one factorization
into primitive words. A nonempty word is primitive precisely when its
coefficient is greater than one and every proper nonempty suffix has
coefficient less than one. This is the defining proper-prefix inequality
after dividing by the coefficient of the whole word. Thus the last
primitive factor must be the shortest expanding suffix, which is unique.
Such a suffix exists for a live word. Remove it and apply the same rule
to the remaining live prefix. Conversely, a concatenation of primitive
words has all nonempty prefixes expanding. Equality of two distinct-time
coefficients cannot intervene, by coprimality of two and three.

Consequently, **if the forward orbit of z never repeats a state**, two
distinct direct primitive predecessors of z have disjoint ancestor sets.
Otherwise a common ancestor a would have two primitive paths to z. The
literal forward orbit of a has a unique visit to z: a repeated visit would
make the future of z periodic. Its parity word from a to z is therefore
the same for both paths, contradicting unique primitive factorization.
Under this hypothesis there is the exact recurrence

    A(z)=1+sum_(p a direct primitive predecessor of z) A(p).

The hypothesis holds on a divergent orbit and at every ancestor of one
of its states. This is enough for the proposed survivor argument. No
unconditional exclusion of positive cycles is being assumed or proved.
For an arbitrary endpoint the set-union definition of A(z) is retained;
the displayed disjoint-sum formula is not asserted without its hypothesis.

The factorization counterexample search checked all 32766 nonempty
binary words of length at most fourteen. Exactly 1608 were live. Each
live word had exactly one primitive factorization, and every other word
had none. The right-to-left construction agreed. The proof above, not
the finite search, supplies the general conclusion.
