---
name: theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/nonnegative_case
desc: "A positive block forces positive typical rate in a nonkilling nonnegative tropical component."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/nonnegative_case

***

## Positive-block lemma

**Proved here.** Let C be a strongly connected component of the union support
graph of finitely many nonnegative max-plus matrices. Suppose no digit word
kills the product restricted to C. If any internal edge has positive weight,
there is a nonempty word z for which every finite entry of its restricted
product is at least 1. Consequently its uniform-word typical rate is positive.

Proof. In the finite Boolean support monoid restricted to C, choose an
idempotent E in the minimal ideal and a nonempty word e representing it.
There is no zero element, since no word kills C. The finite monoid EME is a
group: if h is in EME, minimality gives E=a h b; sandwich by E and use the
fact that a one-sided inverse in a finite monoid is two-sided.

Every E edge factors through a reflexive E point: factor it into arbitrarily
many E edges using E=E^2; a repeated point is reflexive by transitivity.
List every reflexive point as q_1,...,q_r. Strong connectivity
gives a path from q_i through the positive edge and back to q_i; let v_i be
its word. The product of e v_i e has a q_i-to-q_i path of weight at least 1.
Its support is a group element of EME. A positive power z_i=(e v_i e)^h_i
has support E and still has such a positive q_i loop. For every other
reflexive q_j it has a nonnegative q_j loop, because its support is E.

The word z=e z_1 ... z_r e has support E. Given any E edge a->b, factor it
through q_i. Use e to enter q_i, stay at q_i through all z_j, gain at least
one on z_i, and use e to exit to b. Thus every finite entry for z is >=1.

For any word w, write f_min(w) and f_max(w) for its smallest and largest
finite product entries. No killing ensures these exist. Nonnegative weights
give f_min(w)>=0, and splitting a contributing path gives

    f_min(xy) >= f_min(x)+f_min(y).

Partition a uniform random word into aligned blocks of length |z|. Each
block equal to z contributes at least one. Hence

    E f_max(w_n) >= 2^(-|z|) floor(n/|z|).

The subadditive expectation limit therefore gives
Lambda_C >= 2^(-|z|)/|z| > 0. Conversely, if Lambda_C=0, **every internal
edge has weight zero**. This conclusion uses nonnegative weights.

## Bounded periodic family

**Proved here from the support transport in L1201 C,E,F.** Let X0 be a
reachable terminal recurrent support state with rate alpha(X0)=0 for the
fixed suffix s=S1 a e z used there. Let tau reach X0. Choose a nonempty word
p containing e and a killing word for each killable component, and then a
return word to X0. Such a return exists because X0 is in a terminal SCC of
the support automaton. Then X0 p=X0 and all words tau p^k s have the same
final configuration.

Consider any contributing weighted path on tau p^k s. It changes support SCC
at most D-1 times. A component sojourn longer than 2|p| contains a full p.
It cannot lie in a killable component. If it lies in a nonkilling component
C, its passage through e factors through an occupied reflexive class in C.
The group transport takes that class, still in C, to the fixed final e.
Its row has the path through the suffix z to the final support that the
original contributing path witnesses. It is therefore one of the classes
included in alpha(X0), not an unrelated unobserved component. Thus
Lambda_C<=alpha(X0)=0. By the positive-block lemma, every edge internal to C has weight zero.

All positive contributions lie in bounded prefix/suffix pieces, at most D
short sojourns, and at most D-1 crossing edges. With M the largest weight,

    V(L tau p^k s R) <= boundary_constant + M (|tau|+|s|+2D|p|+D).

uniformly in k. These are binary numerals of unbounded length. Properness
fails. The exit-relevance argument is needed; unrelated positive-rate components cannot simply be discarded.

## Consequence

L1201 F, before any strict-removal use, forces a minimum terminal
configuration with alpha=0 from weak descent on its actual finite expanding
segments. Unguarded literal weakness supplies that descent. The two preceding arguments
then contradict properness. Thus **nonnegative max-plus binary automata
cannot provide the weak proper certificate**, conditional on the specified
L1201 C--F premises. No strict rule, nontrivial-cycle exclusion, or promotion
of the source's verification standing is involved.
