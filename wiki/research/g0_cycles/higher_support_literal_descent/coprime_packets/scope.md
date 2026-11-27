---
name: research/g0_cycles/higher_support_literal_descent/coprime_packets/scope
desc: "The native-53 fixed-chart failure, finite binary bridge tests and the exact limits of local clock restrictions."
tags: []
sources: []
created: 2026-10-29T13:59:38Z
updated: 2026-10-29T13:59:38Z
---

# research/g0_cycles/higher_support_literal_descent/coprime_packets/scope

***

## The fixed chart does not supply every positive native source

For $T_b(X)=(2X+11b)/9$, native 53 through 103 has primitive counts
$(17,29)$, minimum 103 and maximum 757. Its exact word is

$$
(1,2,2,2,1,1,1,1,2,2,3,1,3,1,1,2,3).
$$

The anchors 181, 307, 487, 757, 289, 199 and 325 give integer seeds
105, 133, 173, 233, 129, 109 and 137 respectively. No rotation gives a
literal target with the original counts. With
$D=2^{29}-3^{17}$ and rotated source carry $N$, the putative target carry
is $(2N+11D)/9$. Unique carry decoding at anchor 181 encounters the
nonpositive tail $-95190$ after five exponents. The evidence checks all
seventeen rotations, including the seven integral seeds.

This refutes a forcing-uniform fixed-chart supplier. It does not refute
an ordinary-only selector using full unit admission. In particular, an
integral seed and a positive transient are not a closed target.

## Complete numerical payment can escape a restricted formal test

For changed counts the common-divisor calculation gives

$$
\gcd(2^A-3^K,2^{A'}-3^{K'})
\mid \gcd(2^n-1,3^n-1),\qquad n=|KA'-AK'|.
$$

When $n=0$ it is vacuous. For $n>0$, work modulo the common divisor:
both 2 and 3 are units. Raising the two return relations to powers
$K',K$ gives $2^{AK'-A'K}=1$; using $A',A$ gives
$3^{KA'-K'A}=1$. This bounds a shared conductor. It does not force
an ordinary target, whose conductor is one, to keep the source counts.

For example the native-5 source $(19,31,49)$ has word $(1,1,3)$,
and $T_b(X)=(X-3b)/4$ gives the fixed target 1 of word $(3)$ at $b=5$.
The identity

$$
L_{3,b}(T_b(X))-T_b(X)
=L_{(1,1,3),b}(X)-X=\frac{-5X+19b}{32}
$$

pays the changed-count seam. Likewise, imposing a single formal source
relation instead of the full numerical source admission is an additional
restriction on a construction, not an obstruction to all constructions.
No conjectural monotonicity of formal poles is a premise of the packet
theorem.

Even a formal polynomial payment can decrease the actual rational
maximum away from the pole: 1212221221222 maps to 1122122122213 at
counts (13,22). Their normalized clock polynomials have quotient
$1+T-T^3-T^4+T^6$. The source minimum is $7870111/2599981$, while
maximum $17018285/2599981$ decreases to $16958381/2599981$.
The evidence verifies the exact polynomial identity and all rational
phases. This does not prove or refute an ordering theorem at the pole.

## Synchronous mixtures and their exact scope

Let $E_i(t)$ be the cyclic $t$-letter exponent sum at source phase $i$,
and $F(t)$ the target prefix sum. A same-count clock representation
satisfies

$$
\sum_i c_i2^{E_i(t)}=2^{F(t)},\qquad
c_i(t)=c_i2^{E_i(t)-F(t)}.
$$

The row masses are one. The actual source equations supply the target
edges, and equal full counts close the weights and the values. Smooth
denominators plus full closure give ordinary admission. Nonnegative
weights on at least two distinct phases give strict maximum descent.
This is the existing
[[research/g0_cycles/higher_support_literal_descent/source_filters/filters|source-filter consumer]].

For a primitive source over {1,2}, a positive average of 2 and 4 can be
a power of two only at an endpoint. Every supported phase must have the
same exponent at each transported row. Two supported shifts would give
a proper source period, so only a physical shift remains. This is a
positive-cone restriction, independent of arithmetic denominators.
The gap-two law from 113 to 122 is already L2540 and does not repair it.

The paid packet $E_0C\to F_0C$ is outside the positive smooth-vector
restriction: its unique synchronous vector has negative entries and
common denominator $4091921579596$, with part coprime to six
$1022980394899$. The evidence solves its exact clock matrix, checks
every transported row and the seam, and verifies these properties.
The separate boundary chart still pays the target. Requiring every
synchronous coefficient to be positive or smooth would discard this
successful construction.

[[theory/g0_cycles/literal_compensation/L10635_fixed_local_clock_rigidity/_index|The fixed-law theorem]]
applies to one finite linear coefficient law on every {1,2,3} window.
Choosing coefficients from the entire source, restricting its language
by ordinary admission, or changing charts lies outside its hypotheses.

Two finite repairs test consecutive three-phase laws with source letters
1 through 6 and primitive integer coefficient triples whose first entry
is even. Positive entries in [1,128] give 749934 triples and 2167
distinct candidate window graphs, with no changed return of primitive
length at most 10 and minimum above forcing. Signed nonzero entries in
[-48,48], positive total slope and the exact pointwise interval guards
give 158147 triples and 556 graphs, with no changed return of length at
most 12 and source minimum above three times forcing. The checked graph
predicates and exclusions are retained in the evidence. These statements
describe those searches, not all local laws or all integer sources.

## Exact finite binary bridge tests

The successful second interior $J_b(X)=(X+2b)/3$ commutes with exponent
2 and has paid entry and exit in the packet theorem. Its source entry
uses exponent 4. To test whether changing between such interiors removes
this restriction, take the 35 states consisting of $T_b$ and

$$
J_{u,b}(X)=uX+(1-u)b,\qquad u=2^h3^j\in(0,1),
\quad -5\le h\le3,\ -3\le j\le1.
$$

For every ordered pair, use source words over {1,2} of length 0 through
7. Equality of slopes determines the target counts. Decode the target
carry exactly; empty source or target pieces are allowed when the
identity holds, but an empty-to-empty edge is discarded. Retain a bridge
only when every target prefix is strictly below the source block maximum
for every $X>3b$. The check compares affine lines on all breakpoints of
the source envelope and its final ray, so it is not a height sample.

There are 2712 retained edges, 1846 containing a source exponent 1.
Only six of those edges lie on a closed graph path. All six are
self-loops at $J_{3/4,b}=L_{2,b}$ and their targets are physical rotations.
Their source words are 22221, 222212, 222221, 2222122, 2222212 and
2222221. Concatenating these words puts at least four twos before each
one. From a peak $M$, $r\ge4$ twos and a one give

$$
2b+\frac32\left(\frac34\right)^r(M-b)<M\quad(M\ge3b).
$$

Thus this finite graph supplies no new binary source return above $3b$.
Neither the state range nor the source length is a universal restriction.

A further test changes the centre to $23b/5$, the fixed point of (1,2,2).
Use $J_b(X)=uX+(1-u)23b/5$ for slopes $u=2^h3^j\in(0,1)$ with
$-5\le h\le3$, $-3\le j\le2$, and require its constant coefficient
to lie in $\mathbb Z[1/6]$. There are eight states. Binary source words
of lengths 1 through 7 give ranked entries from $T$ at two states,
but no ranked exit to $T$. The checked whole-ray thresholds are
$1,3,10,100,1000$ times $b$; the target word is nonempty in this test.
There is no paired packet in this domain.

These failures motivate source-conditioned boundaries, other centres,
longer bridges or changed-count point returns. They do not establish
that a new centre will work. The successful all-length two-chart
extension remains available, while the ordinary source-coverage link
is open. The exact domains and witnesses are regenerated by the
[[research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/_index|retained evidence]].
