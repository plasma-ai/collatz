---
name: theory/models_computation/L8435_ternary_mean_supplier/_refutation
desc: "Exhaustive bounded native-orbit checking gives a finite counterexample with no arbitrary clock cutoff."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8435_ternary_mean_supplier/_refutation

Take q=295 and the native word w=0101011011. Its actual cycle is

    X=(3854,1927,3038,1519,2426,1213,1967,3098,1549,2471).

These distinct rows verify primitive period 10; there are six odd
letters. The minimum 1213 exceeds 3q=885. The length-five cyclic
factors 01010 and 11011 have two and four odd letters, so the word
is unbalanced. It also avoids cyclic 00 and 111.

Enumerate every multiset of three indices from {0,...,9}. A mean
that is nonintegral cannot satisfy the conclusion. The only mean
at the source maximum, 3854, cannot be in a cycle with strictly
smaller maximum. The remaining integral entrances, counted with
their index multisets, number 75. For each, follow the native
map T_295 until it either leaves (0,3854) or repeats a value.
This procedure terminates after at most 3853 distinct states.
If it repeats at a value different from its entrance, the entrance
is transient, not periodic. If it repeats at its entrance, it
would be a strictly smaller cycle.

The retained [entry point](evidence/main.py) computes all cases
exactly and finds no return to an entrance. It also checks the
24 integral entrances from three distinct phases alone. The
finite domain is all index multisets, and the state-space argument
removes any unproved return-time bound. This is a computational
refutation of the stated universal claim.

The failure is specific to denominator three. On the same source,

    (4 X_0+X_3+X_4+X_6+2 X_8)/9 = 2714

lies on the cycle (2714,1357,2183,3422,1711), whose maximum
3422 is below 3854. Every term is an actual row of X and every
output branch preserves q=295. This is not an ordinary unit
counterexample or a universal weight-selection theorem.
