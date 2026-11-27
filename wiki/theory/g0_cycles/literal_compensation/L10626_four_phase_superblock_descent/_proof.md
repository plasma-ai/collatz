---
name: theory/g0_cycles/literal_compensation/L10626_four_phase_superblock_descent/_proof
desc: "Author proof of L10626, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10626_four_phase_superblock_descent/_proof

***

## Literal maps and the actual source

For a positive word $w=(e_0,\ldots,e_{k-1})$, set

$$
C(w)=\sum_{i=0}^{k-1}3^{k-1-i}2^{\sum_{j<i}e_j},\qquad
L_{w,b}(z)=\frac{3^kz+bC(w)}{2^{\sum e_i}}.
$$

All words are chronological. Each paired return takes the ordered pair
$(8Y+b,Y)$ to $(R_b(Y),8R_b(Y)+b)$, exchanging physical strands.

| Return | Heavy word | Light word | $R_b(Y)$ | Half counts |
| --- | --- | --- | --- | --- |
| A | $(2,1,2,1,2,3,1,3,1,1,2,1)$ | $(1,1,1,1,1,2,2,1,1,1,1,1)$ | $(531441Y+607537b)/131072$ | $(12,17)$ |
| B | $(2,1,2,1,3,1,1,3,4,1)$ | $(1,1,1,1,2,2,1,2,1,1)$ | $(59049Y+70025b)/65536$ | $(10,16)$ |
| C | $(2,1,2,1,7)$ | $(1,1,1,1,3)$ | $(243Y+83b)/1024$ | $(5,10)$ |

These identities follow by affine composition. The heavy exponent total
is the listed half total plus 3; the light total is that total minus 3.
The source hypothesis means both simultaneous paths are actual paths of
one original primitive integer cycle. After an odd number of exchanges
the first path ends at the starting light phase and the second at the
starting heavy phase. Their concatenation is the full source word.
In particular the composed light map $R_b$ fixes the actual integer $Y$.

## Seven full return identities

Let $T_b(Y)=(445Y+205b)/48$. For each label block $Q$ below, let $R_{Q,b}$
be chronological composition of the light maps. The following positive
words satisfy $T_b R_{Q,b}=L_{w_Q,b}T_b$ as affine functions.

The exact seven word arrays are in
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/assets/packets.json`,
under `superblock.blocks`. Their lengths and exponent totals are

| $Q$ | Counts of $w_Q$ |
| --- | --- |
| ABC, ACB | $(27,43)$ |
| BBB | $(30,48)$ |
| BBC | $(25,42)$ |
| CBC | $(20,36)$ |
| CCC | $(15,30)$ |
| ACCC | $(27,47)$ |

For example,

$$
w_{ABC}=(1,1,1,3,1,1,1,1,1,4,3,1,2,1,3,3,1,1,2,1,1,3,1,1,1,1,2).
$$

Here is a finite arithmetic specification of every identity, which the
evidence checks independently from the arrays. If
$R_{Q,1}(Y)=(3^kY+c)/2^a$, the required target carry is

$$
C(w_Q)=\frac{445c+205(2^a-3^k)}{48}.
$$

The arrays have the stated positive letters, length $k$, total $a$ and
exact carry. These two affine coefficient equalities prove the identity
for every $Y,b$. Concatenation therefore proves it for arbitrary strings
of the seven blocks, without a bound on the number of blocks.

## Four actual phases

The source heavy phase $X=8Y+b$ has its next two actual phases
$X_1=6Y+b$, $X_2=9Y+2b$, since its first two exponents are $(2,1)$.
All four selected positions are distinct in the primitive source.
Direct substitution gives

$$
T_b(Y)=\frac{15Y-142X+3X_1+172X_2}{48}.
$$

Every coefficient is nonzero and their sum is one. This representation
uses the adjacent actual source equations; by itself it would not prove
any target edge. The preceding full return identities supply those edges.

## Integrality, positivity and original rank

Concatenate the target words to a word $w$ of counts $(v,a)$. At the actual
source phase,

$$
L_{w,b}(T_b(Y))=T_b(R_b(Y))=T_b(Y).
$$

A positive source implies $2^{2a}>3^{2v}$, so
$D_0=2^a-3^v>0$ and $\gcd(D_0,6)=1$. The reduced denominator of $T_b(Y)$
divides 48 because $Y,b$ are integers. It also divides $D_0$ because it is
the literal fixed point $bC(w)/D_0$. Thus the target start is an integer.
Every prefix is a dyadic rational from that integer start and, by cyclic
rotation of the return, has denominator dividing $D_0$. Hence every
prefix is integral. Positivity follows from $T_b(Y)>0$ and all positive
forcing maps. Each phase is odd: its successor is integral and
$3z+b=2^e z'$ with $e\ge1$, so $z$ is odd. The displayed exponents are
therefore exact, and the full seam has already been proved.

If $b=1$ and the source is nontrivial, all its odd phases exceed one.
Multiplication of the edge ratios gives $2^{2a}<4^{2v}$, hence $a<2v$.
A target consisting only of the fixed odd phase 1 would have every
letter 2 and $a=2v$. Thus the target is nontrivial. Its primitive odd
period is at most $v<2v$, below the ORIGINAL source period irrespective
of its maximum. No source repetition enters this argument.

## Closed fixtures, controls and limits

The evidence closes the native source and target for ABC, ACB,
ABCACBABC, ABCBBBCCC and ACCCABC. ABC has conductor 1170495537221,
source minimum $11660787465595/1170495537221$ and target minimum
$18895990788931/1170495537221$ at unit normalization. Its periods are
54 and 27. ABC and ACB are not rotations of the same physical source.
The mixed word ABCACBABC has primitive periods 162 and 81. These are
complete rational/native fixtures, not ordinary counterexamples.

The finite ordinary ABC paths start at light 2187093607103 and heavy
17496748856825 and end at light 1896057200357 and heavy 15168457602857;
every exponent on both paths is exact. They prove local realizability,
not ordinary closure. The evidence also checks ACB, CCC and ACCC paths.

The controls $3x-1$ through 5,17, negative $3x+1$ through $-1,-5,-17$,
$5x+1$ through 13,17, and $3x+59$ through 217 are replayed with their
original periods. They do not have the stated original paired block
decomposition. Their images under the displayed chart are respectively
$505/12,460/3,-5,-505/12,-460/3,2995/24,1295/8,9055/4$.
The multiplier-5 maps also fail the multiplier-3 identities. No repetition
is used to manufacture eligibility. These checks locate the hypotheses;
they do not eliminate the original coprime-total branch of L526.

Ordinary admission is used exactly at integer $Y,b=1$ and at full closure.
The result does not remove odd factors from a native forcing, classify all
crossing excursions or supply a target outside this source grammar.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
