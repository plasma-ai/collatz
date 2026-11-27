---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/image_obstructions
desc: Boundary counterexamples and bounded sparse, cofactor and paid near-node repairs delimit the open image-height problem.
tags: []
sources: []
created: 2026-10-27T19:00:00Z
updated: 2026-10-27T19:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/image_obstructions

***

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|actual-image sketch]]
has open cofinal index and shape bounds. These first tests have author
standing and do not supply either missing bound.

## Affine content and sufficient routes

For an affine lattice uniformly valued at least $K$ at $\rho$, put
$\mu=\min v_2(c_1)$ over nonzero leading coefficients, and
$v=v_2(M-\rho)$. If $v+\mu<K$, then

$$v_2\gcd\{P(M):P\in\Lambda\}=v+\mu.$$

Every evaluation $c_1(M-\rho)+P(\rho)$ has at least that order,
and a polynomial attaining $\mu$ has summands of different orders.
At the boundary only the lower bound $K$ follows. For $K\ge1$,
$\rho=1$, $M=1+2^K$ and $\Lambda=\mathbb Z(x-1+2^K)$ give
$\mu=0$, $v=K$, but evaluation content of order $K+1$.
[[theory/g1_tower/L3672_proportional_gap_leading_two_content/_index|The actual canonical source has bounded minimum leading order]];
this does not bound $v_2(M-\rho)$.

A uniformly valued polynomial of norm below $2^K/\max(1,M)$ must
vanish if $\rho=M$. This is the contradiction to exploit after proving
escape, not a refutation of a source-dependent escape theorem. A sufficient
condition's exclusion of some rational banks is likewise a consequence,
not a counterexample. No converse or strict weakness is established.

Field independence also does not automatically survive the projection.
In $\mathbb Q_2(t)$, extend $\pi$ by $\mathbb Q_2$-linearity and
take a dyadic number $\tau$ transcendental over $\mathbb Q$.
Then $X=M+(t^3-1)\tau$ has $\pi(X)=M$, while $1,X$ are linearly
independent over $\mathbb Q(t)$: a relation would put $\tau$ in that
number field. This refutes the generic projection implication only,
not a source-specific assertion about the actual theta values.
The inspected published multipoint windows and their hypotheses are
recorded in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_limits|the source-limit comparison]];
failure of those encodings is not a general obstruction at a height
ratio greater than one.

## Sparse centered combinations

Use fully primitive centered determinant generators at shifts
$c+10s$, $c=0,-n,-2n,-3n$, $0\le s\le n$, and align their
proved lower values to a common $K$. The tested class consists of
individual rows and $\mathrm{row}_i+u\mathrm{row}_j$, $i>j$,
$u\in\{-2,-1,1,2\}$.

| $n$ | $K$ | Best tested margin | Best margin with no root modulo three |
|---:|---:|---:|---:|
| 2 | 1614 | -21 | -24 |
| 4 | 12066 | -149 | -166 |

This does not cover all bordered determinants or integer combinations.
The positive reduced witnesses of
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape|the centered residue construction]]
remain valid. Large coefficients of a particular HNF lift do not
lower-bound all representations or refute a possible determinant
identity. The complete cofinal norm with escape remains unknown.

## Norm-cofactor descent

For $U=1$ and $m=4h+4$, multiplying by $N(A)/A$, then projecting,
gives the rational-root approximation obtained by fully clearing the
denominator of $\pi(C/A)$. Complete primitive content and compatible-bank
evaluation beyond the valuation give:

| $h$ | Exact value | Full norm bits | Margin |
|---:|---:|---:|---:|
| 1 | 185 | 1286 | -1101 |
| 2 | 331 | 2926 | -2595 |
| 4 | 702 | 7536 | -6834 |
| 6 | 1196 | 13953 | -12757 |

At $h=2$, the offset-minus-one margin is $-2595$ and the
multiplier-five margin is $-3956$. The elementary nineteen-cofactor
bound costs $133\log_2a$ at quadratic scale, in addition to the
base $9\log_2a$, giving surplus coefficient
$299/20-142\log_2a<0$ at $a=3$. This is a negative sufficient
estimate, not an upper bound for actual primitive margins. Further
content and integer nonvanishing remain separate obligations.

## One paid near-real root

The equation $A_U(1-2^{-k})=0$ and the five descent conditions
have rank 25 in these tests, leaving 35 input coordinates. Weighted
reduction including the new denominators gives:

| $(h,k)$ | Best tested primitive margin with no root modulo three |
|:---|---:|
| (2,2) | -101 |
| (4,4) | -194 |
| (4,16) | -205 |
| (6,6) | -307 |
| (6,36) | -321 |

These rows escape but fail on paid size. Closeness in all embeddings
is not free: if $\beta\ne1$, $D(1-\beta)$ is integral, and
$|1-\sigma(\beta)|\le\epsilon$ at all twenty embeddings, then

$$1\le|N(D(1-\beta))|\le(D\epsilon)^{20},\qquad
D\ge\epsilon^{-1}.$$

Other multiplicities and coupled conditions require their own paid
construction; these finite tests do not refute them.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|bounded-repair evidence]]
reconstructs every displayed table. The source-specific index upper
bound and ordinary shape estimate remain the live quotient continuation.
