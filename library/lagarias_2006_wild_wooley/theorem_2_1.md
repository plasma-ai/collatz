---
name: lagarias_2006_wild_wooley/theorem_2_1
title: "Theorem 2.1: effective Wooley membership"
desc: |
  Decidability and a generator-product witness for each positive rational in the Wooley semigroup.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T19:32:29Z
---

# Theorem 2.1: effective Wooley membership

[[lagarias_2006_wild_wooley/_index|Source digest]]

***

Let `W0` consist of nonempty finite products of
`g(n)=(3n+2)/(2n+1)`, for integers `n>=0`, with repetition allowed.
This is the paper's Wooley semigroup without a unit: the empty product is
not included, and `1` is not a member. It does not include the additional
`1/2` generator defining the wild semigroup.

There is one effectively computable procedure that, given any positive
rational `r`, decides whether `r` belongs to `W0`. In the affirmative case the
procedure also exhibits a representation of `r` as a product of generators.
There is no assertion of polynomial running time; the paper remarks on p. 5
that the algorithm appears to require at least exponential time.

**Read status: claims checked; proof not verified.** The statement and its
proof are Theorem 2.1 on p. 4 of the
[May 2005 version](https://arxiv.org/pdf/math/0411141v2); Section 1 specifies
the no-unit convention. The proof first uses `g(n)>3/2` to bound the length
of a possible product. Ordering the generator indices then permits a finite
bound on the smallest index, followed recursively by bounds on the remaining
indices. This is a proof pointer, not an independent verification record or
an implemented checker. On 2026-10-07 the statement was corrected to the
print's quantifier order, one procedure for all inputs `r`, where it had
read as a separate procedure for each `r`.

The theorem supplies an effective algebraic relaxation useful for constructing
rational-product witnesses. Such witnesses are not orbit certificates, and the
length-bound argument cannot simply be reused after adjoining `1/2`, since
that generator contracts rather than expands.
