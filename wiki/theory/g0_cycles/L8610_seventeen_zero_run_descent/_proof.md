---
name: theory/g0_cycles/L8610_seventeen_zero_run_descent/_proof
desc: "Seven affine identities, arbitrary zero-run composition, full-conductor integrality and original primitive rank."
tags: []
sources: []
created: 2026-10-27T23:15:00Z
updated: 2026-10-27T23:15:00Z
---

# theory/g0_cycles/L8610_seventeen_zero_run_descent/_proof

***

Write $F_v(y)=(3^k y+\rho(v))/2^a$ for a positive exponent word
of length $k$, sum $a$, and numerator
$\rho(v)=\sum_{i=0}^{k-1}3^{k-1-i}2^{v_0+\cdots+v_{i-1}}$.
The paired source boundaries satisfy

$$
x=18w+1,\qquad 2^{s+4}w'=3^{s+2}w+d_s,
\qquad (d_0,d_1,d_2)=(0,1,5).
$$

On an ordinary closed source, two preceding exponent-two steps give
$x=1\pmod {18}$. A positive rational closed source in the stated language
has $w>0$: its complete affine return has positive offset and multiplier
less than one. Positivity of its $3x+1$ cycle gives $2^A>3^K$.

## Three states and seven identities

Put $Z_{h,j,b}(w)=17\,2^h3^j w+b$ and use the states

$$
U=(1,0,3),\qquad J=(4,-1,5),\qquad H=(2,-1,1).
$$

The following is the whole construction; no maximal-graph assertion is
needed. A target string denotes its individual positive exponents.

| Initial state | Source label | Target string | Final state |
|---|---:|---|---|
| $U$ | 1 | 311 | $U$ |
| $U$ | 2 | 2121 | $U$ |
| $U$ | 0 | 1 | $J$ |
| $J$ | 1 | 5111 | $U$ |
| $J$ | 0 | 42 | $H$ |
| $H$ | 0 | 22 | $H$ |
| $H$ | 1 | 3111 | $U$ |

For every row $u=(h,j,b)$ to $u'=(h',j',b')$, direct coefficient
and constant comparison gives $F_v Z_u=Z_{u'}F_s$. Equivalently,

$$
k=s+2+j'-j,\qquad a=s+4+h-h',
$$

$$
\rho(v)=2^a b'-3^k b+17\,2^h3^{j'}d_s.
$$

For example, the $H$-to-$U$ row has $(k,a)=(4,6)$ and
$\rho(3111)=179=64\cdot3-81+68$.
The $J$-to-$H$ row has $(k,a)=(2,6)$ and
$\rho(42)=19=64-9\cdot5$.
Both count phases telescope on a closed state path.

The generators 1 and 2 use their respective loops at $U$.
For $c=1$, the generator $01$ uses $U,J,U$, with output $1\mid5111$.
For $c\ge2$, the generator $0^c1$ uses
$U,J,H$, then $c-2$ zero loops at $H$, then returns to $U$.
Its output is

$$
1\mid42\mid(22)^{c-2}\mid3111.
$$

Thus every allowed cyclic concatenation closes after exactly one source
lap. The generator 1 loses one block, 2 loses none, and $0^c1$ loses
three: for $c\ge2$ its output has $2c-1$ exponents above one against
$2c+2$ in the source; for $c=1$ the counts are one and four.

## Full-conductor closure and primitive rank

All state slopes and intercepts are positive. Thus every constructed
boundary is positive, as are intermediate positive-forcing steps.
Let $q$ be the source cycle's reduced denominator. It is prime to six:
the full numerator of a positive exponent word is odd and nonzero
modulo three, as is the conductor $\Delta=2^A-3^K$.
The coordinate $w=(x-1)/18$ and all target boundaries belong to
$(1/q)\mathbb Z[1/6]$.

The closed target has the same $K,A$ as the source, so its boundary
denominator also divides $\Delta$, prime to six. Intersecting the two
denominator restrictions shows that the entire target denominator
divides $q$. This uses the single full conductor, with all its prime
powers. In particular an ordinary source gives integer target boundaries.
Every intermediate target value belongs to $(1/q)\mathbb Z[1/6]$ and,
by its rotated closed-word equation, has denominator dividing
$\Delta$ as well. Its rotated numerator and conductor are odd, so
its numerator is odd after cancellation. Hence the positive exponents
are its native dyadic valuations, including in the ordinary case.

A positive source in this language must contain a label one. Otherwise
the language contains no zero, hence consists entirely of label two.
But $64w'=81w+5$ has no positive closed orbit. Consequently at least
one generator has a strict block loss. There is also a nonzero label,
so $A<2K$; the ordinary target is not a presentation of the fixed point
one. If the target word is primitive, its excess $A-K$ is unchanged
and its block count is smaller. If it repeats a primitive word $r>1$
times, the primitive excess $(A-K)/r$ is smaller. Either way the
original primitive lexicographic rank decreases.

## Rational calibration

Take

$$
V_7=(1,1,1,2,2,0,1,1,2,2,1,1,2,2,1,2,2).
$$

Use the loops at $U$ except for its sole zero and the following one,
which use $U,J,U$. The target chunks are

$$
311\mid311\mid311\mid2121\mid2121\mid1\mid5111
\mid311\mid2121\mid2121\mid311\mid311\mid2121
\mid2121\mid311\mid2121\mid2121.
$$

The source and target counts are $(58,92)$. The source has 34 blocks;
the target has 24. The displayed target word is primitive, as an exact
comparison against every proper divisor of 58 verifies. At this cut,

$$
w_0=\frac{924922910245674870829369853}{34518779985039466382127601},
$$

$$
Y_0=34w_0+3
=\frac{31550935288308064007344957805}{34518779985039466382127601}.
$$

Both are rational, not ordinary witnesses. The numerator cancellation
from the common conductor is seven in both original and target words.

## Controls and scope

The seven identities use multiplier three and positive unit forcing.
Changing the forcing to minus one or the multiplier to five changes
their constants; those identities are not asserted for either control.
The negative $3x+1$ cycles do not meet positive source closure.
The evidence reconstructs the positive $3x-1$ cycles through 5 and 17,
the positive $5x+1$ cycles through 13 and 17, and the negative $3x+1$
cycles through $-1,-5,-17$ without excluding them.

The language excludes zero runs ending at label two. This result does
not select a target for every paired ordinary source, and it makes no
rank assertion for a path using several source laps.
