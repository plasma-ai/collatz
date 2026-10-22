---
name: theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_proof
desc: |
  A positive leading-prefix cycle and a finite quotient of the carry
  circulation lattice produce integer flows. A common circulation
  realizes them as positive words, and an all-one loop pumps their
  matching profiles without inventing a Collatz orbit.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_proof

Fix `K,s` as on the
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|statement card]],
and put `M=2^K`. The first bit and terminal state may be recorded as
one-hot vectors. The transition vector then has `2M` coordinates.
Its balance is the unit source at the initial state minus the unit
sink at the final state.

## Actual guarded segments and their exact carry graph

Choose `S>=max(K+7,s+3)`. Every positive integer

\[
 n=2^S A-5,\qquad A\ge1,                            \tag{1}
\]

has the three actual parities `110`, and

\[
 T^3(n)=\frac{9n+5}{8}=9\,2^{S-3}A-5.              \tag{2}
\]

The two odd depths are two and one; the third input is even. All
three inputs exceed one and satisfy the depth-two guard. Both
endpoints are `-5 modulo 2^s`.

Read the fixed low `S` bits of `n`, representing `2^S-5`, and the
fixed low `S-3` output bits, representing `2^(S-3)-5`. Their last
`K` bits are all ones. The remaining multiplication-by-nine carry
is eight. Thus the continuation starts at
`(q_in,q_out,k)=(M-1,M-1,8)` and has edges

\[
 f=(9e+k)\bmod2,\qquad
 (q_i,q_o,k)\longmapsto
 (2q_i+e,2q_o+f,\lfloor(9e+k)/2\rfloor).             \tag{3}
\]

Memory coordinates are reduced modulo `M`. At a finite endpoint,
the last input bit must be one. The carry is then in `{4,...,8}`;
append its complete binary expansion to the output. This gives
exactly (2), including its most significant one.

This graph is `H_(9,M)` of
[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|L957]],
with its states written in reversed binary order:

\[
 r\longleftrightarrow
 \bigl(\operatorname{rev}_K\lfloor r/9\rfloor,
       \operatorname{rev}_K(r\bmod M),\lfloor r/M\rfloor\bigr).
 \tag{4}
\]

The root is `9M-1`. A digit `e` sends
`r` to `floor((r+9Me)/2)`, agreeing with (3). The projections onto
the input and output window graphs are the two projections of L957,
up to this fixed coordinate reversal.

## A finite cycle of admissible leading boundaries

Make a directed graph whose vertices are the possible terminal input
states, namely odd `q modulo M`. Each accepting carry state gives
an edge from its input state `q` to the output state after flushing
the carry. Give that edge weight
`g=bitlength(k)-3`, which is zero or one. It is exactly the output
bit-length increase for every finite word ending there.

This finite graph has a cycle of positive total weight. To see
this without assuming a Collatz orbit, iterate the real multiplication
`x -> (9/8)x`, normalizing each mantissa into `[1,2)`. Start with an
irrational mantissa. No iterate is a rational partition boundary.
Record its first `K` leading bits and the zero-or-one increase in
binary exponent. Each recorded edge occurs in the finite graph:
arbitrarily large integers of the form (1) approximate that mantissa,
and (2) then has the specified next leading bits and length change.
The sum of the exponent changes is unbounded, since `9/8>1`.
If every cycle of the finite graph had weight zero, removing cycles
would bound that sum by the number of vertices. Hence some finite
cycle has positive weight.

Fix one such cycle. Write its accepting states as `z_0,...,z_(q-1)`,
with terminal input states `p_j` and flushed output state `p_(j+1)`.
Indices `j` are cyclic. Let its weights be `g_j`; then
`sum g_j>0`. Strong connectivity supplies a fixed path from the
carry root to each `z_j`.

## A finite quotient gives an integral profile cycle

Let `C` be the integral circulation lattice of the binary window
graph and let `e_*` be its all-one self-loop. Set

\[
 P=C/\mathbb Z e_* .                                \tag{5}
\]

This is a free abelian lattice: the length map sends `e_*` to one,
so subtracting `ell(c)e_*` identifies (5) with the length-zero
circulations. Matching transition vectors modulo `e_*` means
matching every coordinate except that one loop count.

By L957 the paired carry-circulation image has finite index in the
equal-length pair lattice. The latter projects onto `P x P`:
one can adjust either representative by `e_*` to equalize lengths.
The projected image `J` therefore has finite index in `P x P`.
Choose a positive integer `d` such that

\[
 dP\times dP\ \subseteq J.                          \tag{6}
\]

Its projection onto its first factor is all of `P`, also by L957.

For phase `j`, complete transition profiles with initial bit one
and terminal state `p_j` form an affine copy `A_j` of `C`; signed
profiles are allowed temporarily. Quotient it by `Z e_*`, and
then by `dP`. There are finitely many resulting classes. The fixed
root-to-`z_j` path gives one pair of profiles in `A_j x A_(j+1)`.
Adding a signed integral carry circulation gives exactly the
translate of `J` of possible pairs in the quotient by `e_*`.
Every input class has an output class, because the input projection
of `J` is onto.

Thus the finite graph of pairs `(phase j, profile class modulo dP)`
has at least one outgoing edge at every vertex. It has a directed
cycle. Its length is a positive multiple of `q`, and it visits the
phases in their prescribed order.

Choose one integral profile representative for each vertex of this
finite cycle. These choices can be used consistently on all its
edges. Indeed an edge was witnessed by some representatives; changing
either one by a multiple of `dP` preserves the allowable pair by
(6). Consequently every edge of this finite cycle has an integral,
possibly signed, carry flow with the required root-to-endpoint
balance and the prescribed matching profiles modulo `e_*`.
No denominator was cleared by treating several paths as one: the
finite quotient and integral input surjectivity supply actual
integer flows with unit boundary balance.

## Positivity and realization as finite positive words

Add the same sufficiently large integer multiple of the all-one
carry circulation to every flow in the cycle. Every edge count
then becomes positive. The two projected circulations are identical
and are the same for every phase, so every profile match is preserved.
The root-to-endpoint balances are unchanged.

Each resulting directed multigraph is connected and has precisely
the balance of a path from the root to its prescribed endpoint.
It therefore has an Euler trail using every counted edge. For
completeness, add an edge from endpoint to root when they differ;
the graph is then balanced and connected. Following unused edges
forms circuits, and any unused circuit can be spliced at a visited
vertex. Removing the added edge gives the required trail. For
equal endpoints the same circuit argument applies directly.

Prepend the fixed low input word and flush the final carry on the
output. Each trail is one finite canonical positive integer `n_i`
and its actual endpoint `y_i=T^3(n_i)`. Every intermediate step
has the required cap, by (1)--(2). The adjacent input and output
profiles agree except possibly in the all-one loop count. Their
first bits and final states agree, and their residues modulo `2^s`
are all `-5`. Write

\[
 P_K(y_i)=P_K(n_{i+1})+b_i e_* .                     \tag{7}
\]

The first and terminal entries in (7) are understood as unchanged.
The integer `b_i` may be negative. Summing transition counts around
the cycle gives

\[
 D=\sum_i b_i
   =\sum_i\bigl(\operatorname{bitlength}(y_i)
                -\operatorname{bitlength}(n_i)\bigr)
   >0,                                               \tag{8}
\]

because the phase cycle repeats a positive number of times and
its weights have positive sum.

## Pumping and the rank contradiction

At the carry root the digit one is a self-loop, outputting one
and preserving carry eight. Insert `r>=0` copies there. The new
actual segment starts and ends at

\[
 n_i(r)=2^{S+r}A_i-5,\qquad
 y_i(r)=9\,2^{S+r-3}A_i-5.                          \tag{9}
\]

Both profiles gain exactly `r e_*`, and all required residues and
three-step guards are preserved. Choose a starting parameter large
enough that the successive updates `r -> r+b_i` remain nonnegative
around one cycle. They then remain so on every repetition, because
the total update is `D>0`. Equations (7)--(9) identify the output
profile at one leg with the next input profile, while the parameter
at a fixed phase grows by `D` on every full circuit.

Suppose the proposed real-valued rank is weakly decreasing on all
guarded steps. Each actual three-step segment weakly decreases it,
and each profile-and-residue identification leaves it unchanged.
Hence its values on `n_0(r+jD)` are nonincreasing. These integers
tend to infinity, contradicting coercivity.

For a strict rank into any well-founded order, each actual segment
strictly decreases the rank, and the same identifications produce
an infinite descending chain. That is equally impossible.

These are contradictions about a proposed rank's information loss.
The equalities in (7) are not equalities of integers, so the proof
does not construct an infinite Collatz orbit. Every actual segment
has depth cap two, and therefore also lies under every cap `B>=2`.
This proves the stated scope and no divergence exclusion.
