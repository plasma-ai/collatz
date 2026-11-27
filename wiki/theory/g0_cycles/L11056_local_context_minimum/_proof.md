---
name: theory/g0_cycles/L11056_local_context_minimum/_proof
desc: "A common smooth congruence and local growth bounds give minimum lower bounds without a global spread assumption."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:10:00Z
---

# theory/g0_cycles/L11056_local_context_minimum/_proof

## Literal alphabet and ordinary source

Use the paired anticycle of
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|L2729]],
with eleven or twelve fixed edges prepended. Its S maps are

$$
A(S)=\frac{pS+q}{r},\qquad B(S)=\frac{PS+Q}{R},
$$

where $p=3^{27}$, $r=2^{43}$, $q=265188496472939$,
$P=3p$, $R=2r$ and $Q=660012150190657$.
For odd J and m blocks of type B the half totals are
$t=27J+m$, $a=43J+m$, and the physical odd period is $n=2t$.
The construction has full integer U. Ordinary S gives ordinary physical
phases by the dyadic/odd-denominator intersection. Positive closure implies
$3^t<2^a$, and hence $m<J$ and $n<56J$.

Distinct boundary positions have distinct S values. Equal S at equal
reflection signs repeats a physical phase; at opposite signs it repeats
a phase after the half shift. Either contradicts the primitive physical
word. Reflection changes the signs of h and U but leaves the S maps
unchanged, so contexts may cross the half seam.

## Common congruence and transport

The exact commutator is

$$
(p-r)Q-(P-R)q=-2^{17}3^{31}\cdot26852353.
$$

The [cyclic block identity](../../../research/g0_cycles/full_u_weighted_selection/constructions.md)
writes $\delta(S_{i+1}-S_i)$, with $\delta=2^a-3^t$, as a sum of
integer smooth monomials times this commutator or its negative. Since
$\delta$ is prime to six, ordinary S implies

$$
G=2^{17}3^{31}\mid S_{i+1}-S_i.
$$

Thus G divides every difference of boundary values. Suppose two boundaries
share f following and b preceding block symbols. The forward-transported
difference is $3^l(S_i-S_j)/2^F$, where $F\ge43f$, and is also divisible
by G. Its binary divisibility forces $2^{F+17}\mid S_i-S_j$.
Backward transport similarly forces $3^{B+31}\mid S_i-S_j$, where
$B\ge27b$. Combining the two coprime conditions gives

$$
G2^F3^B\mid S_i-S_j.                                  \tag{1}
$$

The G factor remains after both transports. All endpoints belong to the
same ordinary S circuit.

## Local real bounds

Put $c=Q/(P-R)$ and $Z=S+c$. Exact arithmetic gives $0<c<126$.
B acts as $Z\mapsto(P/R)Z$. A acts as
$Z\mapsto(p/r)Z+d$ with $d>0$. Moreover

$$
B(S)-A(S)=\frac{p(S+17)}{2r}>0
$$

at positive S. Therefore every forward block and every backward block obey

$$
Z_{i+1}\le(P/R)Z_i,\qquad Z_{i-1}\le(r/p)Z_i.           \tag{2}
$$

Let u be the physical minimum and choose the boundary of a block containing
it. At that boundary the two physical starting phases are $(S+15)/2$ and
$(S-15)/32$, interchanged on the reflected sheet. Every physical prefix
has nonnegative forcing and S coefficient greater than $1/64$. The
[finite evidence](evidence/_index.md) reconstructs all prefixes; their
least coefficients are $3^{27}/2^{48}$ for A and $1/32$ for B.
Consequently

$$
S_b\le64u+15,\qquad Z_b<64u+141\le205u<2^8u.            \tag{3}
$$

Only $u\ge1$ is used in the last comparison. The same argument applies
at every possible minimum root, with its own containing block.

## The two local windows

Suppose $J\ge513$. Select the 513 distinct consecutive boundaries from
333 positions before b through 179 positions after it. Exact comparisons
give

$$
(r/p)^{333}<2^{69},\qquad(P/R)^{179}<2^{69}.
$$

By (2) and (3), every selected Z is below $2^{77}u$. There are at most
$2^9=512$ contexts with four preceding and five following block symbols,
so two selected boundaries share a context. Their S difference is nonzero.
By (1) its absolute value is at least

$$
G2^{215}3^{108}=2^{232}3^{139}>2^{452}.
$$

The difference is also smaller than their largest positive Z, which is
below $2^{77}u$. Hence $u>2^{375}$.

For $5\le J<513$, select five boundaries, three before b and one after.
Both $(r/p)^3$ and $P/R$ are below two. There are only four contexts with
one symbol on each side. A nonzero difference from a repeated context is
divisible by $G2^{43}3^{27}>2^{151}$, but is below $2^9u$.
Thus $u>2^{142}$.

## Conditional period corollary

Assume the explicit ordinary minimum premise

$$
u<\frac{2^{35}}3 n^2\qquad(n<2^{65536}).                \tag{4}
$$

Its derivation and dependency scope are identified in
[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_proof|L11055's minimum-premise section]].
This proof does not independently verify it. If $5\le J<513$, then
$n<56J<2^{15}$, and (4) contradicts $u>2^{142}$.
If $J\ge513$ and $n\le2^{170}$, (4) gives $u<2^{375}/3$, again a
contradiction. The positive $J=1,3$ words are A, AAA and AAB up to rotation.
A has a fixed point strictly between 226 and 227; AAA has the same point;
AAB is L2729's three-block case. The finite checker also exhausts this
complete small base directly. This proves the stated conditional exclusion.

## Integrality and limits

Ordinary S is used in the divisibility and nonzero integer spacing in (1).
Full U identifies the paired source used in (3). Positive unit forcing
gives the prefix and shifted-growth bounds; (4) is an additional ordinary
premise only for the period corollary. No global spread hypothesis or
leastness comparison is consumed.

The native $3x-1$ and $5x+1$ controls do not belong to this literal
alphabet or inherit its constants. Their absent even-even antecedents
provide no sign or multiplier separation. The general commutator identity
is replayed on them without producing a false strict cut.

This author proof gives no arbitrary-source block decomposition and no
unbounded-period exclusion for the alphabet. The
[[research/g0_cycles/full_u_weighted_selection/local_contexts|local-context analysis]]
states the exact remaining selection gap and the limited scope of the
uniform-window ceiling.
