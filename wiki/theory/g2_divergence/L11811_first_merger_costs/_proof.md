---
name: theory/g2_divergence/L11811_first_merger_costs/_proof
title: "Proof by complete smaller-source graphs"
desc: "Finite future closure, shortest-path lower bounds and independent endpoint enumeration certify every inverse length."
tags: []
sources: []
created: "2026-10-29T10:20:45Z"
updated: 2026-10-29T10:31:57Z
---

# Proof by complete smaller-source graphs

***

For each positive original $m\le263259$, follow its literal shortcut orbit
until a vertex already in the certified graph is reached, or until the
current path repeats. The only new cycle found is $(1,2)$. Every stored
edge is checked against $T$, every target is a stored vertex, and all
$263259$ starting integers are included. The resulting graph has $418334$
vertices. Induction in the construction order certifies the complete future
of every specified original. This finite computation makes no universal
convergence assumption.

For a selected $n$, seed every $m=1,\ldots,n-1$ with distance zero and
propagate along the directed graph with edge cost equal to the parity of
its input. The reachable set is exactly the complete smaller-source union.
A zero-one shortest-path algorithm computes the minimum number $A_n(r)$
of odd letters in any word from a smaller original to $r$. The checker
verifies every Bellman inequality
$$
A_n(Tx)\le A_n(x)+(x\bmod2)
$$
and a literal path attaining each reported minimum. The inequalities
bound the labels above by every competitor's cost, while the attaining
path gives the opposite inequality. Thus the cost is exact.

For odd-run cost, replace the state $x$ by $(x,\varepsilon)$, where
$\varepsilon$ records the preceding output bit, initially zero. Charge
one exactly when the next bit is one and $\varepsilon=0$. The same
algorithm and certificate give the minimum number of maximal blocks of
ones. This minimum need not be attained by the minimum-odd word.

Independently, traverse the graph's reverse edges from each stated endpoint.
The endpoints are outside the only cycle; their ancestors in this graph
form a finite directed tree. Record every visited $0<m<n$ and its unique
literal word to the endpoint. Every smaller original occurs in the graph,
so this enumeration misses no possible inverse length. The complete lists
agree with the shortest-path minima. A smaller original cannot revisit a
noncyclic endpoint, so one word per original suffices.

## The first endpoint for 247131

The source word is $1101$, with $O_4=3$, and $T^4(n)=417035$. No source
position before four lies in the complete smaller union. Its full paid
endpoint bank is:

| $m$ | $L$ | $A$ | Odd runs | Literal word |
|---:|---:|---:|---:|---|
| 160347 | 43 | 28 | 11 | 1101110110111111011101110111010010001011100 |
| 180391 | 40 | 26 | 10 | 1110110111111011101110111010010001011100 |
| 240521 | 42 | 27 | 11 | 101110110111111011101110111010010001011100 |

All words end in $11100$. Reversing this suffix consumes the three
source odd divisions in five steps, giving $2n+1=494263$. The remaining
prefixes have respectively $(25,10),(23,9),(24,10)$ odd-count/run costs.
Hence the minimum extra-odd count is 23 and the minimum number of odd
runs after that canonical pivot is nine. The minimum total run count is
ten. These are different cost notions.

## The first endpoint for 263259

Here the source word is $11011101$, with $O_8=6$, and
$T^8(n)=749675$. No earlier source position is in the smaller union.

| $m$ | $L$ | $A$ | Odd runs |
|---:|---:|---:|---:|
| 109567 | 21 | 15 | 4 |
| 146089 | 23 | 16 | 5 |
| 164351 | 20 | 14 | 4 |
| 194785 | 25 | 17 | 6 |
| 219134 | 22 | 15 | 4 |
| 219135 | 22 | 15 | 3 |
| 246527 | 19 | 13 | 4 |
| 259713 | 27 | 18 | 7 |

Every literal word is retained in the fixture file and replayed forward.
For each reversed word the checker retains
$y=\alpha n+\beta$ and tests every odd division. After $A>O_8$ it clears
$3^{A-O_8}$, derives the unique congruence on the unchanged $n$, and tests
it. The first six odd divisions reach $16n+17$ at inverse clock 12 for
seven paths; the path from 219135 reaches $32n+35$ at clock 13. Thus
changing the path changes the pivot and its ensuing congruences.
The minimum-odd witness is 246527 with word $1111111101010011100$;
its literal output length remains 19. The three-run witness is 219135
with word $1111111111100010011100$. Neither cost dominates the other.

## Full-future depth and scope

The checker follows each source into the actual $1,2$ cycle and computes
$$
D(r)=\sup_{s\ge0}\bigl(3v_2(T^s(r)+1)-2s\bigr).
$$
One full cycle in the retained tail suffices: each later copy subtracts
four from its envelope contribution. Both stated endpoints have depth two
and $D=6$, so they are genuinely present dominated over their whole future.
The sources first drop below their originals at clocks 10 and 26.

These facts refute a general local rule granting one extra odd division at
an already-paid shallow endpoint, and the ten-run example refutes a local
nine-total-run cover there. They do not refute the rule conditional on
being a least divergent H2 original: both sources have smaller actual
futures and both converge. The complete graph includes native-control
checks at their separately documented finite domains; none of the generic
inverse algebra excludes the known control cycles.
