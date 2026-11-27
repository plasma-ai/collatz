---
name: theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent/_proof
desc: "Exact buffered word identities, denominator cancellation from one ordinary source, and strict descent from its original primitive period."
tags: []
sources: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent/_proof

***

Use the paired returns and conventions of the [statement](_index.md).
Composition is written in functional order; a chronological source block
$A^nB$ has map $B\circ A^n$. All identities below are identities of
affine maps on $\mathbb Q$, checked by their two coefficients.

## The packet mechanism

Suppose affine charts $T,S$ and positive exponent words $P,H,Q_E,V_E$
satisfy

$$
S=L_P\circ T,\quad S\circ A=L_H\circ S,\quad
T\circ E\circ A=L_{Q_E}\circ S,\quad
T\circ E=L_{V_E}\circ T. \tag{1}
$$

Then, for every $n\ge1$,

$$
T\circ E\circ A^n
=L_{Q_E}\circ L_H^{n-1}\circ L_P\circ T
=L_{P H^{n-1}Q_E}\circ T. \tag{2}
$$

For $n=0$ the target word is $V_E$. Thus $A$ need not have its own
literal loop at $T$. A single entry word changes to the interior chart,
the interior handles any number of $A$ returns, and an exit word restores
the boundary chart. Formula (2), not a finite sample of run lengths,
proves the universal assertion.

## Certificate for the A/B class

Take

$$
T(Y)=\frac{1313Y+1181}{108},\qquad
S(Y)=\frac{1313Y+1217}{288}.
$$

The fixed words are

```text
P = (3)
H = (1,2,1,2,1,1,1,1,3,1,1,2)
Q_B = (1,2,1,2,1,1,1,1,3,1,1,3,1,1,4,1,1,1,1,1,1)
V_B = (4,1,1,4,1,1,1,1,1,1)
```

Their respective counts are $(1,3),(12,17),(21,30),(10,16)$;
their carries are $1,1077941,36004917887,922259$.
Substitution in $L_w$ verifies the four identities (1), with $E=B$.
Consequently $A^nB$ has target counts $(12n+10,17n+16)$.
Every cyclic A/B word containing B parses into these blocks, allowing
zero A runs. An all-A positive source cannot close, since $A_b(Y)>Y$
for $b,Y>0$.

## Certificate for the A/C class

Take

$$
T(Y)=\frac{6889Y+1813}{972},\qquad
S(Y)=\frac{6889Y+3625}{3072}.
$$

```text
P = (2,1,3,2)
H = (1,1,1,1,1,1,3,3,1,2,1,1)
Q_C = (1,1,1,1,1,1,3,4,1,1,1,2,1)
V_C = (2,4,2,1,1)
```

Their counts are $(4,8),(12,17),(13,19),(5,10)$ and their carries
are $151,889969,3485011,2045$. They satisfy (1) with $E=C$.
The target for $A^nC$ has counts $(12n+5,17n+10)$.
Any cyclic A/C word with C has this parsing. The all-A case is again
impossible for a positive closed source.

## A common chart for mixed B and CB exits

Put $D=B\circ C$, so that D denotes the chronological block CB and

$$
D(Y)=\frac{14348907Y+76606667}{67108864}.
$$

Its counts are $(15,26)$; physically it makes TWO strand exchanges.
Take

$$
T(Y)=\frac{168205Y+165277}{34992},\qquad
S(Y)=\frac{168205Y+197965}{18432}.
$$

```text
P = (1,1,1,2,2)
H = (1,3,1,1,1,1,1,1,1,2,1,3)
Q_B = (1,3,1,1,1,1,1,1,2,1,1,5,3,1,1,1,1)
V_B = (2,1,1,2,1,5,1,1,1,1)
Q_D = (1,3,1,1,1,1,1,1,4,3,3,2,1,2,1,1,2,1,3,1,1,1)
V_D = (3,1,4,1,3,1,2,1,1,2,1,3,1,1,1)
```

The counts of these six words are, respectively,
$(5,7),(12,17),(17,26),(10,16),(22,36),(15,26)$.
Direct substitution verifies (1) for BOTH $E=B$ and $E=D$, using the
same $T,S,P,H$. In particular, the entry-plus-exit counts are
$(22,33)$ for AB and $(27,43)$ for ACB, as required.

If every C in the cyclic source word is immediately followed by B,
replace each CB by D. These pairs are disjoint. The resulting cyclic
word over A,B,D parses into $A^nE$, with $E\in\{B,D\}$, unless it
is all A. Formula (2) supplies each complete target block. Parsing
does not change the actual physical source: each D is still expanded
as C then B when checking its two strands.

## Full source closure pays the normalizer

For native forcing $b$, replace every chart $uY+t$ by $uY+bt$,
every map $L_w$ by $(3^{|w|}z+bC(w))/2^{\sum w}$, and each source
return by its $b$ version. All coefficient identities remain valid.

Choose a packet boundary as the cyclic starting point of the actual
paired source. The light coordinate $Y$ is an integer phase of this
one source. After its half traversal the physical strands exchange
and the light value returns to $Y$. Concatenating the constructed
target blocks therefore gives a full word $W$ with

$$
|W|=v,\quad \sum W=a,\quad
L_{W,b}(T_b(Y))=T_b(Y).
$$

The positive source product formula implies $2^{2a}>3^{2v}$, so
$D_0=2^a-3^v>0$. Thus

$$
T_b(Y)=\frac{bC(W)}{D_0}. \tag{3}
$$

All three boundary normalizers, $108,972,34992$, have only primes
2 and 3. Because $Y,b$ are integers, the reduced denominator of
$T_b(Y)$ divides the relevant normalizer. By (3) it also divides
$D_0$, which is coprime to 6. Hence $D_0\mid bC(W)$ and the target
start is an integer. The charts have positive slope and intercept,
so this start is positive.

This also proves ALL intermediate edges. For cyclic rotations of W,

$$
2^{w_i}C(\operatorname{rot}_{i+1}W)
=3C(\operatorname{rot}_iW)+D_0.
$$

Since $D_0$ is odd, divisibility of $bC(W)$ by $D_0$ propagates
through every rotation. Each $bC(\operatorname{rot}_iW)$ and $D_0$
is odd; every quotient is therefore a positive odd integer. These
quotients satisfy every target edge and the last edge back to the
first. Their odd parity makes each positive exponent the EXACT
2-adic valuation. No transient or endpoint-only integrality is used.

## Nontriviality and original rank

The target primitive odd period is at most $v<2v$, the ORIGINAL
primitive period of the source. A larger maximum cannot undo this
strict lexicographic decrease. The proof never repeats the source.

When $b=1$, a nontrivial source cannot contain 1, so all its odd
phases exceed 1. Its product formula gives

$$
2^{2a}=\prod_{i=0}^{2v-1}(3+1/x_i)<4^{2v},
\qquad a<2v.
$$

If the target were the fixed odd phase 1, all of its exact exponents
would be 2, giving $a=2v$, a contradiction. The target is therefore
nontrivial. A globally least hypothetical nontrivial ordinary source
cannot lie in any of these actual paired-return classes.

## Exact scope of the witnesses

The evidence reconstructs complete primitive native sources and targets
from their paired words, without a cached orbit as a premise:

| Class | Cyclic actual return word | Original and target primitive odd periods |
| --- | --- | --- |
| A/B | $A^2B^{27}$; $A^3B^{42}$; $AB^{14}A^2B^{27}A^3B^{42}$ | $588,294$; $912,456$; $1804,902$ |
| A/C | $AC^2$; $A^2C^3$; $AC^2A^2C^3A^3C^4$ | $44,22$; $78,39$; $234,117$ |
| Mixed | ACB; ACBBB; $A^2CB^{16}$ | $54,27$; $94,47$; $378,189$ |

Each target has the same nonunit rational conductor as its source.
The mixed target with counts $(27,43)$ has coprime totals, while its
source totals are $(54,86)$. This is not a construction from an
original source with coprime totals. The normalized difference
quotients of these fixtures are dyadic, and the sum quotients are
not all dyadic. Only the conditional proof uses full ordinary source
admission. General source coverage remains open.
