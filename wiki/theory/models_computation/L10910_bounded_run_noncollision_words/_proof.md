---
name: theory/models_computation/L10910_bounded_run_noncollision_words/_proof
title: "Computable bounded-run words without early collisions \u2014 proof"
desc: "Bounded runs do not force close repeated windows: a computable binary word avoids all early collisions at every length at least 64."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Computable bounded-run words without early collisions — proof

***

Take independent fair bits b_j and encode 0 as 01 and 1 as 10.
The output has no constant run longer than two. For fixed i<j and n,
let A_(i,j,n) be equality of the two length-n output windows.

If j-i is even, at least floor(n/2)-1 complete encoded pairs require
b_k=b_(k+d) with a fixed d>=1. These edges form disjoint chains and
have that many independent constraints, even for overlapping windows.
If j-i is odd, comparison of each complete pair with the opposite
alignment forces two consecutive bits of the input to agree. The
complete pairs give a consecutive constant input block and at least
floor(n/2)-1 independent constraints. Discarding boundary constraints
in either case gives the convenient common upper bound

```text
Pr(A_(i,j,n)) <= 2^(2-floor(n/2)).
```

There are fewer than 32n^2 pairs in the stated interval. The union bound
therefore gives

```text
Pr(some forbidden collision)
 <=128 sum_(n>=64)n^2 2^(-floor(n/2))
 =8861/16777216 <1.
```

The equality follows by pairing n=2m and 2m+1 and summing the geometric
series and its first two derivatives. Thus the good set has positive
measure. It is closed, since every forbidden event depends on finitely
many bits. Measures of its intersection with any finite input cylinder
are computable: enumerate the finitely many events below a cutoff, and
use the displayed computable tail as an absolute error bound. Starting
at a cylinder of positive good measure, dovetail lower approximations
for its two children until one is certified positive, and select it.
At least one child has positive measure, so this procedure terminates
at every stage. Compactness gives a good infinite output along the
nested cylinders. This proves computability as well as existence.
An eventual period would give equal windows at fixed late starts for
all sufficiently large n, contrary to the conclusion.

The evidence checks the overlapping-event bound on 126 exact cases.
A separate 8192-letter seeded example has distinct early windows at
all lengths 64 through 960. Its one finite native source has 57343 bits.
This finite source is not asserted to extend the infinite constructed
word, nor does the construction give any infinite ordinary survivor.
