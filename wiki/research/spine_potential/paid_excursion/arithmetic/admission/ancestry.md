---
name: research/spine_potential/paid_excursion/arithmetic/admission/ancestry
desc: "A sufficient ancestor-count price, with complete finite failures of normalized and local-balance versions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:05:38Z
---

# research/spine_potential/paid_excursion/arithmetic/admission/ancestry

***

The ancestry repair tries to pay depth by the number of distinct smaller
ordinary predecessors, rather than by a residue-density estimate. Let
Anc(z) contain z and all its ancestors in the native primitive graph,
and put A(z)=|Anc(z)|. Positivity gives A(z)<=z. Therefore

    (8/5)^D(z) <= C A(z)

would imply L9005. This is an actual sufficient supplier, still **open**.
It does not follow from the already proved strict order of the graph.

### Non-overlap

[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017 supplies unique primitive factorization and disjoint ancestor branches under a nonrepeating future]].
Under that hypothesis A(z)=1+sum_p A(p). The general definition remains
a union of ancestor sets; no cycle exclusion is assumed.

### First test of the proposed exponential charge

The exact finite graph through endpoint 8192 has 4243 edges. All 8192
possible smaller sources reached their first coefficient dip within the
cap of 4000; their construction used 28459 literal shortcut steps. Every
primitive predecessor is smaller than its endpoint, so this certifies
the complete ancestor graph at every endpoint in the range. Primitive
tests and liveness comparisons use integer cross-products.

The normalized charge with C=1 is **false**:

    z=4616, D(z)=17, A(z)=26,
    (8/5)^17 / A(z) = 1125899906842624/9918212890625.

A deepest chain is

    27,31,47,71,91,103,155,167,251,283,319,479,719,
    911,1367,2051,3077,4616.

The JSON keeps each native primitive word and every intermediate count.
The number of ancestors here is a count of actual smaller positive
integers, not a count of cylinders or paths with multiplicity.

The natural balanced-branch repair also needs an input it does not have.
At z=319 the two direct predecessors are 283 and 223, with ranks nine
and zero and words 110 and 111110010. An extra branch need not bring a
second subtree of comparable depth. There is also a unary suffix of
length eight ending at 6560:

    255,383,575,863,1295,1943,2915,4373,6560,

all of whose edges are the word 1. That endpoint has only nine ancestors
including itself. The computation found no overlapping direct-parent
ancestor sets in its finite range; that observation is not substituted
for the hypothesis in the disjointness proof.

**Failure point and repair scope.** The graph gives a sum at branch
points, whereas rank takes a maximum. Strictly increasing states and
disjoint branches do not give a lower bound for the sum in terms of the
maximum depth. The examples refute C=1 and the stated local balance
inferences only. They do not refute the existence of a larger uniform C
in the ancestry supplier, or L9005. Pure repeated runs can be paid by
the existing repetition toll; a quantitative cover saying that sparse
or unbalanced branching forces sufficiently long paid repetitions is
unproved. No such cover is inferred from these finite examples.


## Complete payment and transport

The [[research/spine_potential/paid_excursion/paid_ancestry/_index|mixed ancestry supplier]]
uses the full repeated-interval suffix payment and the original-source
equal-factor payment of L9019. Its missing step is ancestry amplification
conditional on both payments being small. Exact side-parent gadgets do
not automatically inherit a positive fraction of input ancestry (L9021).
Copying a whole old prefix has an exponential original-source admission
cost (L9022); a longer gadget with any fixed output word budget has a
positive finite-shadow obstruction (L9023). Those counterfamilies have
paid repeats, so the conditional mixed supplier is still open.
