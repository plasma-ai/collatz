---
name: theory/g0_cycles/L11055_bounded_spread_block_exclusion/_proof
desc: "Two-sided block spacing, exact physical prefix bounds and the retained ordinary minimum estimates exclude every order with boundary spread at most five."
tags: []
sources: []
created: 2026-10-28T22:40:00Z
updated: 2026-10-28T22:40:00Z
---

# theory/g0_cycles/L11055_bounded_spread_block_exclusion/_proof

## Literal source and minimum premises

Use the anticycle in L2729's `evidence/assets/anticycle.json`, from
$(h,U)=(4,15)$ to $(-4,-15)$. Prepending eleven or twelve fixed
$\alpha=1$ edges gives the blocks

$$
A(S)=\frac{pS+q}{r},\qquad B(S)=\frac{PS+Q}{R},
$$

where $p=3^{27}$, $r=2^{43}$, $q=265188496472939$,
$P=3p$, $R=2r$, and $Q=660012150190657$.
For $J$ odd blocks, $m$ of type B, the reconstructed physical word has
half totals $t=27J+m$, $a=43J+m$ and full odd period $n=2t$.
Reflection changes the signs of $h,U$ but leaves $S$ and its forcing
sequence unchanged. The construction has full integer U. If S is ordinary,
the physical phases are ordinary by the dyadic/odd-denominator intersection.

The proof assumes the following minimum estimates for nontrivial positive
ordinary cycles, with physical minimum $u$:

$$
u\ge33,\qquad
u<\frac{2^{35}}3 n^2\quad(n<2^{65536}),\qquad
u<\frac{2^{18433}}3 n^{17/3}\quad(n\ge1).                 \tag{1}
$$

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 gives the global estimate]].
Its proof's finite range gives the middle estimate as follows. With full
exponent sum $s$, its sector index is $N=2n-s<n$, and the positive
logarithm satisfies

$$
\Lambda>2^{-35}/N>2^{-35}/n,\qquad \Lambda<n/(3u).
$$

When $n<2^{65536}$, also $N<2^{65536}$, so that finite argument applies.
This consumes
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920's finite continued-fraction certificate through L2921's finite-range proof]].
The lower bound $u\ge33$ follows there from fifteen explicit first descents.
These are author-recorded premises, not new independently verified inputs.

## Boundary size and distinctness

At a positive boundary the physical starting values are
$(S+15)/2$ and $(S-15)/32$; at a reflected boundary they are swapped.
Every physical prefix has a positive slope and nonnegative forcing term.
The least coefficient of S over both strands and all prefixes is
$3^{27}/2^{48}$ for A and $1/32$ for B. Both exceed $1/64$.
The [finite checker](evidence/_index.md) derives these constants from every
literal exponent, including both endpoints. Therefore each physical value
inside a block starting at $S_b$ is at least $(S_b-15)/64$.
The block containing the physical minimum has

$$
S_b\le64u+15<128u.
$$

If $S_{\max}\le5S_{\min}$ at the block boundaries, it follows that

$$
S_{\max}<2^{10}u.                                      \tag{2}
$$

All $J$ boundary S values are distinct. Equality at boundaries of the
same reflection sign repeats a physical phase. At opposite signs it repeats
a phase after shifting by the half period. Either repetition contradicts
the primitive physical exponent word. This uses the same paired source and
the exact boundary states $(4,15)$ and $(-4,-15)$.

## Long contexts in both directions

Suppose $J\ge5$ and choose $L$ by
$4^L\le J-1<4^{L+1}$. There are at most $4^L$ possible words of $L$
blocks before and $L$ blocks after a boundary. Two of the $J$ boundaries
therefore share that complete context.

For a common forward block word of length L, the denominator of its affine
map is divisible by $2^{43L}$ and its numerator slope is a power of three.
Ordinary forward phases force $2^{43L}$ to divide the initial S difference.
Common backward transport similarly forces $3^{27L}$ to divide it.
The difference is nonzero by primitivity, so ordinary S gives

$$
S_{\max}>|S_i-S_j|
\ge2^{43L}3^{27L}>2^{85L}.                              \tag{3}
$$

The last strict comparison uses $3^{27}>2^{42}$. Reflection does not
alter these S maps, so contexts on opposite sheets are eligible.

Since positivity implies $m<J$, the physical period satisfies
$n=2(27J+m)<56J<2^{2L+8}$.
If $n<2^{65536}$, (1) and (2) imply

$$
S_{\max}<2^{45}n^2<2^{61+4L}<2^{85L},
$$

because $L\ge1$ and $81L>61$. If $n\ge2^{65536}$, then $L\ge32765$,
and the global estimate instead gives

$$
S_{\max}<2^{18443}n^{17/3}
<2^{(55465+34L)/3}<2^{85L},
$$

because $221L>55465$. Both contradict (3).

For odd $J<5$, positivity allows only A at $J=1$, and AAA or AAB up to
rotation at $J=3$. A has the nonintegral fixed point $q/(r-p)$, strictly
between 226 and 227. AAA has the same fixed point. AAB is
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|L2729's three-block nonintegral case]].
The finite checker also reconstructs all five positive words in these two
lengths. This proves the conditional bounded-spread exclusion.

## Every mechanical balanced order

Let $\theta=\log(r/p)/\log(3/2)$. Exact power comparisons give
$1/3<\theta<1/2$, and prime factorization makes $\theta$ irrational.
For odd J put $m=\lfloor\theta J\rfloor$ and

$$
b_i=\lfloor(i+1)m/J\rfloor-\lfloor im/J\rfloor.
$$

Use A for zero and B for one. Every cyclic arc of $k\le J$ blocks has
a B count differing from $km/J$ by less than one. Since
$0<\theta J-m<1$, all these arc slopes lie between $4/9$ and $3/2$.
The full slope $\Pi=(p/r)^J(3/2)^m$ lies in $(2/3,1)$.

Write $d_A=q/r$, $d_B=Q/R$. Each closed boundary S is a sum of J
terms $d_b$ times suffix slopes, divided by $1-\Pi$. Consequently

$$
\frac{S_{\max}}{S_{\min}}
<\frac{27}{8}\frac{d_B}{d_A}<5,
$$

where $d_A<d_B$ and $4Qr<5qR$ are exact integer comparisons.

If $\gcd(J,m)=1$, the physical word is primitive: it has exactly J
occurrences of exponent seven, so a repetition count would divide both J
and $2(27J+m)$, whose gcd is one. The proved exclusion applies.
If $d=\gcd(J,m)>1$, then d is odd and the mechanical order repeats the
reduced order with $J'=J/d$, $m'=m/d$. Moreover
$0<\theta J'-m'<1/d$, so $m'=\lfloor\theta J'\rfloor$.
Its paired word has the same rational physical cycle and coprime counts.
Thus the imprimitive presentations are excluded as well.

## Scope and controls

The integer spacing contradiction consumes ordinary S in both directions.
Full U identifies the boundary pair and transfers ordinary S to the same
physical source. Positive unit forcing enters the literal prefix estimate
and the ordinary minimum premises. A rational full-U source need not meet
ordinary S; an arbitrary order need not meet the spread hypothesis.

The native $3x-1$ and $5x+1$ cycles are outside this fixed unit-source
alphabet and the consumed minimum estimates. Their lack of the primitive
even-even antecedent is not a sign or multiplier separation. No competing
ordinary cycle is constructed and leastness is not consumed.

The proof is conditional on (1) at its retained author standing. It gives
neither an arbitrary-source decomposition into this alphabet nor a spread
bound on every admitted ordinary source. Those remain gaps in the
[[research/g0_cycles/full_u_weighted_selection/_index|complete same-source half-target sketch]].
