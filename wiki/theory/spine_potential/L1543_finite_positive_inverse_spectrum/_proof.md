---
name: theory/spine_potential/L1543_finite_positive_inverse_spectrum/_proof
desc: A finite source interval and increasing cycle-repeat costs prove local finiteness; the minimum divergent completion determines global scope.
tags: []
sources: []
created: 2026-10-26T10:05:00Z
updated: 2026-10-26T10:05:00Z
---

# theory/spine_potential/L1543_finite_positive_inverse_spectrum/_proof

***

For v in E(y) the predecessor is

```text
m_v(y)=(2^s*y-C_v)/3^p=c(v)*y-C_v/3^p.                   (1)
```

The full conductor makes this an integer. As in
[[theory/spine_potential/L1542_positive_source_height_envelope/_index|L1542's integer guard]],
integrality at both endpoints forces the actual parities, and invariance
of the nonpositive integers forces m_v(y)>0. The empty word and words
without odd symbols are included. Consequently

```text
1<=m_v(y)<=c(v)*y.                                       (2)
```

## Fixed-endpoint bounded-cost finiteness

Under c(v)<=C there are only finitely many possible positive sources,
namely m<=floor(Cy). Each word from a given source is its unique actual
prefix at a hitting time of y. If y is not periodic, it is hit at most
once. If it is periodic with least period a and odd count b, successive
hits multiply c(v) by 2^a/3^b>1. The strict inequality follows from the
positive +1 carry around the cycle. Therefore only finitely many of
these hits have coefficient at most C. Summing over the finite source
set proves the assertion without assuming any source converges.

The empty word has cost one. The finite nonempty set of costs at most
one therefore contains a positive minimum V(y); (2) gives V(y)>=1/y.
If 3 divides y, an admissible word cannot contain an odd symbol: after
the last odd branch, all later even branches keep a unit residue modulo
three. Only even words remain, and their costs 2^s have minimum one.

This argument is not an effective last-hitting-time bound. It neither
decides which of the finitely many sources reach y nor bounds the
coefficient at their first hit uniformly in y.

## Properness and minimum completion

Suppose infinitely many distinct endpoints y satisfy h(y)<=R. Choose
one minimizing word for each. Equation (2) puts their positive sources
in a fixed finite interval. One source reaches infinitely many distinct
endpoints, hence is not eventually periodic and must tend to infinity.
Thus no divergence implies properness of h.

Conversely suppose n diverges, with finite completion L(n) supplied by
[[theory/spine_potential/L1542_positive_source_height_envelope/_index|L1542]].
Its actual prefix to y_t=T^t(n) is an admissible word of cost 1/A_t,
so

```text
h(y_t)<=y_t/A_t<=L(n).
```

Since y_t tends to infinity, properness fails. This proves both
directions of the stated equivalence.

Choose n_* attaining the minimum divergent completion L_*; L1542
proves its existence without a uniqueness claim. Every predecessor
m_v(y_t) shares that divergent tail. Concatenating the predecessor word
with arbitrarily long actual suffixes gives

```text
L(m_v(y_t))=c(v)*L(y_t)=c(v)*A_t*L_*.
```

Minimality of L_* forces c(v)>=1/A_t. The original prefix has equality,
so V(y_t)=1/A_t. The physical values equal y_t/A_t and increase to
L_*. The empty word further implies A_t>=1. No coefficient-improving
word is supplied by this argument; obtaining one would contradict the
hypothetical minimum divergent completion.

## Controls

For 3x-1, the positive cycle 5,7,10 supplies words (110)^j ending at 5
with costs (8/9)^j. Infinitely many lie below budget one; the infimum
is zero and unattained. Both the source inequality (2) and the direction
of the positive-cycle multiplier use the plus sign.

The local-finiteness argument remains valid for 5x+1. For example,
1 follows 1100 to 2 with minimum coefficient 16/25; repeated hits
increase it by 32/25. Local finiteness alone therefore cannot distinguish
the divergence questions for multipliers three and five. The finite
completion premise used above is available here only for three.

The evidence checks complete spectra for (y,C)=(2,1),(2,2),(5,1),(23,1).
Their numbers of words are respectively 3,9,2,2 and their largest odd
counts 2,4,1,1. Every source allowed by (2) is run to a first repetition,
with subsequent cycle hits accounted for exactly. These finite examples
test the conventions; the proof of local finiteness is the argument above.
