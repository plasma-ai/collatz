---
name: theory/g2_divergence/L11545_positive_affine_cone/_proof
desc: A nonnegative-increment recurrence excludes only exact affine state cycles.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# theory/g2_divergence/L11545_positive_affine_cone/_proof

***

Set c=b-9a. Since \(9g-9=9/8\), exact transport gives

\[
c'=qc+h+a'(9/8-B_u),\qquad a'=qa/g.
\]

Here q,a' are positive and h and \(9/8-B_u\) are nonnegative.
Thus c remains nonnegative. In an exact cycle of m blocks, return of a
forces \(\prod q=g^m>1\). Iterating the displayed recurrence therefore
prevents c from returning unless c=0 and every nonnegative increment
vanishes. Then every target block is K and every source letter is odd:
an even source letter gives a strictly positive deposit h. But an all-odd
source block has q=27/8, so a grows by three per block. It cannot return.
This contradiction proves the no-cycle statement without bounding a,
the intercept, the count defect, or an odd denominator.

The first guarded three-letter transition from
\((2^{3-j}/27,0,I)\) gives the following ratios. The six-bit target
cylinder fixes the native source word because the initial binary denominator
is at most four.

| j | Next I: b'/a' | Next K: b'/a' |
| ---: | ---: | ---: |
| 3 | 13 | 13 |
| 4 | 40 | 121 |
| 5 | 364 | 121 |

All are at least nine. These finite rational substitutions and both source
guards are replayed by the shared evidence.

An affine identity and a literal join are different statements. For example
\(a=1/27,b=104/27\) lies in this cone and has the positive integer
diagonal X=Y=4. Reachability from any prescribed original bank is not claimed
for this example; it refutes the inference from cone membership alone to
no literal join. A proposed ordinary join must retain both original affine
coordinates and solve their integer equation, allowing unequal clocks.

Likewise, exact states can escape with bounded odd-count defect and unbounded
b. The theorem supplies no obstruction to bounded completion or full-D
exits. The native signed and quinary maps have different constants, and the
nonnegative deposit and target-bound equations used here do not transfer
unchanged. This proof is author-recorded only.
