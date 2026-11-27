---
name: research/g0_cycles/integral_return_folding/binary_descent
desc: "The open binary denominator-descent conjecture and a complete finite census with retained target witnesses."
tags: []
sources: []
created: 2026-10-27T15:17:26Z
updated: 2026-10-27T15:17:26Z
---

# research/g0_cycles/integral_return_folding/binary_descent

***

Let w be a word on {1,2}, of length K and sum A, with
K<A<2K and 2^A>3^K. Put Delta=2^A-3^K and g=gcd(N(w),Delta),
where N is the ordinary affine numerator. The following
[[theory/g0_cycles/L2445_binary_denominator_descent/_index|proposed
denominator-preserving supplier]] is **open**:

> There is a positive word t of the same length and sum, containing
> a letter at least three, with g dividing N(t).

A binary source has exactly A-K exits. Such a target has at most A-K-1.
The [[research/g0_cycles/integral_return_folding/global_folds|exact
whole-word criterion]] then supplies an admissible affine map from the
source to the target. If the source is one primitive ordinary turn,
conductor cancellation makes the target ordinary, and its primitive
exit count strictly decreases. Because A<2K, the target is nontrivial.
This would close the binary part of the
[[research/g0_cycles/integral_return_folding/_index|least-exit sketch]],
not its nonbinary or whole-source gap.

The restriction A<2K matters. The repeated trivial source (2,2) has
N=Delta=7. Its only nonbinary positive targets of length two and sum
four are (1,3) and (3,1), with numerators five and eleven. Neither is
divisible by seven. This refutes the assertion without the restriction.

## Complete finite evidence

For every K<=20, enumerate every binary word in each parameter cell
K<A<2K, 2^A>3^K, and collect its exact gcd with Delta. There are
77 such cells and 206 distinct pairs of a cell and a gcd class.
Every class has a retained nonbinary target of the same totals with
numerator divisible by that gcd. This includes classes represented by
repeated words; they are not discarded as uninteresting or left at a
search limit. A target for a primitive root can sometimes be repeated
to obtain the displayed witness, whose numerator is checked directly.

The exact inputs are `evidence/assets/binary_targets.json`. Each entry
contains K,A, one binary source for the class, its gcd, and the complete
target word. The checker independently enumerates all binary sources,
compares the resulting class set with every retained cell, and verifies
each literal target. The discovery search and its resource limits are
not premises.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/binary_descent.py
```

The result is finite exploratory evidence at author standing. It is not
an asymptotic statement, a weaker-keystone classification, or a proof
that all binary words descend. The gcd criterion transfers denominators
as well as ordinary sources, so an eventual proof would need to survive
positive rational controls. In particular, the general rational
smaller-exit supplier is false; the binary restriction is substantive.
The 3x-1 cycle through five has A/K=3/2, outside the positive-conductor
3x+1 domain, and the other specified comparison cycles contain letters
outside the binary alphabet. They are not excluded by this statement.
