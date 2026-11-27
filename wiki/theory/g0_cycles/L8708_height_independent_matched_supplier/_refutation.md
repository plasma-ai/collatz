---
name: theory/g0_cycles/L8708_height_independent_matched_supplier/_refutation
desc: "Complete source reconstruction and denominator coprimality defeat every specified height-independent rectangle test."
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8708_height_independent_matched_supplier/_refutation

The exact word is the `coprime_contents_61` array in
[the retained inputs](../../../research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/assets/words.json).
It was selected by rearranging and transferring padding in finite
calibrations. Its selection procedure is not a premise: the replay
reconstructs the complete source directly from this array.

Starting with $C=0$, $k=e=0$, append each label $a$ by

$$
C\leftarrow3^{a+4}C+2^e(3^{a+4}+2^{a+1}),\quad
k\leftarrow k+a+4,\quad e\leftarrow e+a+8,
$$

where the first assignment uses the old $e$. Set $D=2^e-3^k$,
$h=\gcd(C,D)$ and $x_0=(C/h)/(D/h)$. The physical word alternates
$1^a(3,1,2,1)$ and $1^a(1,2,1,5)$ over two copies of the
odd padding word. Its literal rows reconstruct every numerator $n_i$
over the same denominator $q=D/h$, and close exactly.

The checked data are

| property | exact value or enclosure |
| --- | --- |
| return count and padding sum | $N=61$, $A=173$ |
| half counts | $k=417$, $e=661$ |
| distinct physical values | $834$ |
| least physical value | $160<\min_i n_i/q<161$ |
| exceptional valuations | $v_{43}(D)=1$, $v_{43}((C+D)/258)=0$ |
| all opposite-pair rectangles | $\binom{417}{2}=86736$ |
| rectangles with exact $H=0$ | $58115$ |

Every one of the four contents of every rectangle is coprime to $q$.
For every exact-zero rectangle the endpoint-plane affine form of $H$
has all three coefficients zero. These are exhaustive computed facts,
checked with integers and exact rational arithmetic by
`evidence/main.py`; the word, hypotheses and full index ranges are
checked before drawing the conclusion.

## Why every one-path lattice is nonempty

The denominator $q$ is prime to six. The actual $R_B$ matching slopes
are powers of two and their offsets are dyadic. Substitute any one of
the four actual connecting paths into the endpoint equations. All resulting
integrality, parity, incoming and content conditions are linear
congruences on its initial endpoint, with moduli supported only on
two, three and the four contents. The closed rational source satisfies
all those equations in the localization where $q$ is invertible.

For completeness, take a common multiple of the congruence moduli,
also containing the connecting path's power of two and all endpoint
dyadic denominators. Increase the powers of two and three if needed
when clearing the substituted equations. Because this integer is
prime to $q$, the rational starting coordinate has an ordinary integer
residue modulo it. An integer in that residue class yields an integer
terminal coordinate on the literal path and satisfies every endpoint
congruence. Thus the full affine integer section is nonempty. The
argument applies to each of the four choices of path separately.
It does not assert that those separate sections combine into an
ordinary closed cycle.

For a zero rectangle, the plane form $H\equiv0$ remains zero after
any path restriction. Its nonempty section therefore has image
$\{0\}$, so zero is permitted. Nonzero rectangles cannot satisfy
the claim's zero-exclusion alternative. Neither stated alternative
occurs anywhere on this source, proving the refutation.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/_index|same-source height test]]
excludes this word using a real-height comparison. Hence this
counterexample identifies the need for a further input; it is not
a general impossibility result for matched arithmetic.
