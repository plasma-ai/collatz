---
name: theory/g0_cycles/L10330_three_ascent_first_run_slice/_proof
desc: "The three-ascent residue estimate holds for every first ascent length at most 32, with all later lengths and descent exponents unrestricted."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10330_three_ascent_first_run_slice/_proof

***

By [[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_index|the necessary cone]],
any counterexample with fixed $a$ must satisfy all the strict inequalities
there. In particular it lies in the finite outer bounds

$$
1\le b\le\lfloor(50a-1)/11\rfloor,\qquad
1\le c\le\lfloor(80a-1)/11\rfloor,\qquad
4\le e+f\le\lfloor(16a+27)/7\rfloor.
$$

The last formula is the largest integer strictly below $16a/7+4$.
The checker enumerates these bounds for $1\le a\le32$, keeps
$d=b+c-2a>0$ and the four sharper strict cone inequalities, and tests
every $e,f\ge2$ left. This produces exactly 8,005,940 tuples.

For each tuple it recomputes the modular inverse and least positive
residue $v$. It verifies both literal positive cofactor equations,
the two strict occupancy inequalities used by the cone proof, and
$3^d\le2^dv^2$ by integer comparison. Every tuple passes.
The tuples outside the finite cone are excluded by the theorem, not by
a computational cutoff. This proves the stated slice at author
computational standing.

The maximum ratio within the enumerated cone is $27/4232$, at
$(a,b,c;e,f;v)=(1,2,3;2,2;23)$. This is not a maximum over the
discarded infinite region. The cone checker additionally verifies
2,547,564 normalization instances.

The finite slice maxima are not monotone in $a$: at $a=12$ the maximum
is $27/2580395960588552$, attained at $(12,12,15;3,2;17959663)$,
whereas at $a=13$ it is $3/87315918823778$, attained at
$(13,9,18;5,3;6607417)$, and the latter is larger. Thus monotone
slice maxima cannot supply an induction from this computation.
