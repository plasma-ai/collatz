---
name: theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/return_rank
desc: |
  A finitary alternative proof by first-return generation, ordered partial injections and strict loss of original source states.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/return_rank

***

This is an author-recorded alternative argument for the bounded statement
of [[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]],
not an independent review of its canonical proof. It does not use that
proof's provisional finite-fibre, continuous-rank or circle-jump steps.
The external input is the published
[[../library/berthe_et_al_2015_acyclic_connected_tree_sets/theorem_4_7|first-return generation theorem]],
whose statement and left-return convention are checked, but whose proof
has not been independently verified here. No quantitative lifetime follows.

## Finite rank loss

Let S be a finite totally ordered set and let f_U,f_V be strictly
increasing partial self-maps, with no common fixed point. For a factor
w in the binary irrational Sturmian language let D(w) be the set of
original entering states that read all of w while staying in S.
A left first return r satisfies that r w is legal, begins with w,
and contains exactly two occurrences of w. For the empty word use
one-letter returns U,V.

If D(w) is nonempty, at least one first return r satisfies

    D(r w) is a proper subset of D(w).

The inclusion holds because r w begins with w. If equality held for
both first returns, reading r would map D(w) into D(w): the remaining
suffix w is readable from its endpoint. The map is an increasing
injection of a finite set into itself, hence a bijection and the
identity. Thus every d in D(w) has closed paths for both return words.

Give each individual letter edge its inverse edge. Partial injectivity
makes that inverse unambiguous on its image. Concatenating the return
loops and their reverses gives valid closed paths at d. Free cancellation
of adjacent inverse letters erases a genuine backtrack, preserving a
valid closed path. Since the two return words generate the whole free
group, such concatenations reduce to U and to V. Therefore
f_U(d)=d=f_V(d), a contradiction.

This uses valid edges at one state, not a globally defined partial group
action. The inverse-word concatenations need not be forward Sturmian
itineraries; they are used only to certify the common fixed equations.

## Bounded trajectories and an effective recursion

Start with the empty word. At each stage prepend a first return that
strictly lowers |D(w)|. Although written r w, the new word begins
with the old w, so the words are nested prefixes and their phase
cylinders are nested. Their domains consist of the same original
source states, never fresh small sources. In at most |S| rank drops
one obtains a legal empty-domain factor.

Irrational Sturmian words are uniformly recurrent, including both
boundary limits. For a rotation coding, each legal factor has a cylinder
with nonempty interior; irrational rotation covers the circle with
finitely many backward translates of that interior. This gives a
uniform bound on the wait for that factor, also for the limit codings.
Hence every sufficiently long driver factor contains the empty-domain
factor. No infinite trajectory stays in S.

If the two maps have common fixed points, delete those points. A different
state cannot enter a deleted point under either injective map. Applying
the argument to the remaining finite ordered set shows that every
compatible one-sided infinite trajectory is already constant at a common
fixed point. Applying this to every starting time also gives the two-sided
conclusion. In L7959's native G maps, A fixes only zero, so no bounded
positive-integer trajectory survives. This proves the card's stated
bounded conclusion from the published input at author standing.

There is a concrete weak bound. Let rho(n) be a nondecreasing upper
bound for lengths of all first returns to factors of length at most n,
with rho(0)=1. Let R(n) be a nondecreasing integer such that every
factor of length R(n) contains every length-n factor. Both are finite
by uniform recurrence. For a computable irrational rotation they can
be computed from its cylinder partitions. Set

    L_0=0,   L_(i+1)=L_i+rho(L_i).

The construction produces a dead factor of length at most L_(|S|).
No path in S has length at least R(max(1,L_(|S|))). The n=0 case
uses the prescribed one-letter convention; an empty S has no path.
No logarithmic or polynomial bound replaces this recursion.

## Native application and limitations

For the [[theory/models_computation/L7972_native_a_return_maps/_index|native U/V maps]],
write beta=log(9/8)/log(4/3), y=log(t)/log(4/3). The phase is
rotation by -beta modulo1, with V on [0,beta) and U otherwise.
If beta=p/q were rational then 3^(2q+p)=2^(3q+2p), impossible by
unique factorization. Its language is binary Sturmian.

The common fixed core is {-2,-1,0,1,2}. The finite rank argument
excludes bounded infinite paths in z>=3. A bounded relative triple
has outer half-gap at least3 or has half-offsets(1,2); the latter
fails at V, which occurs within three returns. Thus T3(M) is finite
for each M, uniformly over true phases. This uses the full shared-base
mask, not the false pairwise relaxation. For a box 3..M the recursion
above has at most M-2 rank drops.

An unrestricted native path may leave every finite box. For n successful
returns, the subword multipliers lie between3/4 and4/3, and each
additive correction has absolute value at most14/27. Therefore

    3z_0/4 - 56n/81 <= z_n <= 4z_0/3 + 56n/81.

Finiteness in every box does not exclude escape at this speed. A
sublinear confined-lifetime bound would exclude it: choose a horizon
n proportional to a large box height and use the upper envelope to
keep the first n steps inside that box. The displayed recurrence is
not a sublinear bound. Unrestricted qualitative extinction and the
logarithmic RET estimate remain open.

## Why order alone gives no logarithmic rate

On nonnegative integers fix0,1,2 under both maps. Define U_tilde(z)=z-1
for z>=4, leave U_tilde(3) undefined, and let V_tilde(z)=z+1 for z>=3.
Both are increasing partial injections with the same common fixed core.
For the critical driver, with N_V(n) occurrences of V,

    z_n=z_0+2N_V(n)-n=z_0-(1-2beta)n+O(1).

Here 0<beta<1/2, so the lifetime grows linearly with z_0. This
refutes a logarithmic conclusion from order and return-word generation
alone. It does not have the native affine multipliers or residue masks.

The finite checks are described in the
[[research/record_depth_duality/annular_cycles/return_rank|native rank-loss research account]]
and run by the common evidence entry point. All states in a bounded
native integer path form a finite set. Bounded rational or 2-adic
states do not give that premise; the native rational B map also fails
order, sending1/5 to3/5 and2/5 to1/5. These are explicit limits of
the argument, not coefficient-three FAST inputs.
