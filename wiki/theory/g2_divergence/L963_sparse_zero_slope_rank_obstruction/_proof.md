---
name: theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_proof
desc: |
  Actual multiplier loops equate periodic max-plus rates. The exact
  order of nine modulo powers of two supplies arbitrary long one-runs;
  their excess weight contradicts the uniform single-one-block bound.
tags: []
sources: []
created: 2026-10-21T16:02:37Z
updated: 2026-10-21T16:02:37Z
---

# theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_proof

Assume the weak inequalities in the
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|statement]].
The persistent state zero gives `R(n)>=bitlength(n)`. Every row and
terminal column arising from a fixed context is finite, because every
digit matrix has a finite diagonal. Matrix multiplication below is
max-plus multiplication unless specified otherwise.

## Rates of periodic words on actual positive segments

For a finite-dimensional max-plus matrix P with finite diagonal, let mu(P) be
the greatest mean weight of a directed cycle in its finite support
graph. Finite initial and terminal vectors give

\[
 uP^t v=t\mu(P)+O(1).                          \tag{1}
\]

For the upper bound, delete cycles from a maximal path. The remaining
simple path has bounded length and weight, while every deleted cycle
has mean at most mu. For the lower bound, start on a cycle attaining
mu, repeat it, and use the finite self-loop there to pad the fewer
than d remaining steps. The finite initial and terminal entries
allow this starting and finishing state. This proves (1), including
reducible matrices and signed weights.

For a length-L bit block w with `L>=K`, start its memory at the last
K bits of its periodic repetition, in the declared reading order.
After the block that memory returns to itself. Let P_w be its digit
product from that memory, and write mu(w)=mu(P_w).

Fix odd `L>=K`, put `D=2^L-1`, and regard `0<=w<D` as an L-bit
integer block, retaining all padding zeroes. Set

\[
 k=\lfloor9w/D\rfloor,\qquad z=9w-kD.
 \qquad 9w+k=z+2^L k.                          \tag{2}
\]

This is a multiplication-by-nine loop at carry k. It can be inserted
arbitrarily many times in an actual guarded positive `110` segment.
For completeness, choose `S>=max(K+3,8)`. The fixed low input and
output words represent `2^S-5` and `2^(S-3)-5`, and the remaining
input W is sent to `9W+8`. Clear the initial carry eight with four
zero input bits, then read the four-bit integer `ceil(16k/9)` to
reach k. Repeat the loop, clear with four zeroes, and read `1111`
to reach carry eight with last input bit one. Flush all four bits
`0001` of that carry. The complete integers satisfy

\[
 n=2^S A-5\ \longmapsto\ T^3(n)=9\,2^{S-3}A-5. \tag{3}
\]

Their three input depths are two, one and zero, and all inputs exceed
one. Both ends are canonical positive words. The first copy of a
periodic block can be absorbed into its fixed context; every later
copy starts at its periodic memory. The finite rows and columns
ensure that (1) exposes every core cycle on both sides. Weak decrease
therefore implies `mu(z)<=mu(w)`. Since D is coprime to nine,
multiplication by nine permutes all its residues. Consequently

\[
 \mu(9w\bmod D)=\mu(w).                        \tag{4}
\]

Equation (4) compares necessary inequalities from separate actual
segments. It does not identify their integer endpoints as one orbit.

## A long actual maximal-depth run needs a one slope above one

Let Q=`2^K-1`, and let gamma be the largest diagonal entry of
`A_(Q,1)`. It is at least one. If gamma were at most one, a long
constant-one product would have weight at most its length plus a
constant: the steady matrix is lower triangular, every diagonal
is at most one, and a path makes at most d-1 strict state changes.
The finitely many initial memory transitions do not affect this bound.

For fixed S>=8 and increasing m, the integer `n_0=2^(S+3m)-5`
has low-first word `110` followed by ones. Thus `R(n_0)<=3m+O(1)`.
But the one actual sequence of m guarded macros (3) ends at
`n_m=9^m2^S-5`. Its rank is at least `m log_2(9)+O(1)`, which is
larger eventually because `9>8`. Hence gamma>1 is necessary.
Choose a state i with steady one diagonal gamma. It is not state
zero, whose diagonal is one.

## Powers of nine provide arbitrarily long profitable one-runs

For every integer a>=0,

\[
 v_2(9^{2^a}-1)=a+3.                           \tag{5}
\]

The base case is `9-1=8`. Squaring `1+2^(a+3)u`, with u odd,
raises this valuation by exactly one, proving the induction.
It follows that nine has order `2^(m-3)` modulo `2^m` for m>=3.
There are exactly that many residues congruent to one modulo eight,
so its powers fill that entire group.

Fix `h>=max(K+2,3)`. For every sufficiently large m there is an
integer a>=1 such that

\[
 9^a\equiv2^m-2^h+1\pmod{2^m}.                \tag{6}
\]

The prescribed low bits are one, h-1 zeroes, and then m-h ones.
Choose odd L large enough that `L>=K` and `9^a<2^L-1`. Repeated
use of (4), with no modular wrap on these powers, gives

\[
 \mu(1)=\mu(9^a).                             \tag{7}
\]

Let M>=1 bound the absolute values of all finite digit entries.
The cyclic product for the block one has one lower triangular
factor and L-1 upper triangular factors. During the upper factors
any path changes state strictly at most d-1 times, and every other
zero step has weight at most one. The one lower factor has bounded
weight. Thus every entry of that product is at most L+C, where,
for example, `C=(d+1)(M+1)` is independent of L. Every cycle mean
is at most the largest entry, so

\[
 \mu(1)\le L+C.                               \tag{8}
\]

In the block for `9^a`, follow the state-zero path except around
the prescribed one-run. On the zero at position h-1, move from
state zero to i; this upper triangular entry is finite. Stay at i
for the first K ones while the memory settles. Stay there for the
next `m-h-K-1` ones, each of weight gamma. On the last prescribed
one, move back to state zero through its finite lower triangular
entry. Every other step has weight one. This is a closed internal
state path in P_(9^a), irrespective of all unprescribed higher bits.
Its mean per block gives

\[
 \mu(9^a)\ge
 L+(m-h-K-1)(\gamma-1)-(K+2)(M+1).              \tag{9}
\]

As m grows, the excess on the right of (9) exceeds C, since
gamma>1. Equations (7) and (8) contradict (9). This excludes the
stated rank family in every finite memory and dimension.

The proof uses actual positive finite segments and their necessary
rank comparisons. It asserts neither an actual infinite orbit nor
an exclusion of bounded-depth divergence. Allowing a zero diagonal
above one removes the uniform bound (8), so that case remains outside
this argument.
