---
name: theory/g2_divergence/L960_joint_profile_run_rank_obstruction/_proof
desc: |
  A finite quotient gives signed unit-boundary flows modulo a complete
  carry circuit. Run-setting walks and bounded circuit decorations
  realize them with fixed run maxima before the joint-data pump.
tags: []
sources: []
created: 2026-10-21T13:25:22Z
updated: 2026-10-21T13:25:22Z
---

# theory/g2_divergence/L960_joint_profile_run_rank_obstruction/_proof

Fix `K,s` as on the [statement card](_index.md), put `M=2^K`, and
choose `S>=max(K+7,s+3)`. All words below are read low bit first.
The shortcut map has the actual positive segments

\[
 n=2^S A-5\quad\longmapsto\quad
 y=T^3(n)=9\,2^{S-3}A-5,\qquad A\ge1.              \tag{1}
\]

Their parities are `110`, their odd depths are two and one, and
both endpoints are `-5 modulo 2^s`. Every input in a segment is
greater than one. After reading the fixed low words `2^S-5` and
`2^(S-3)-5`, the two `K`-bit memories are all ones and the
multiplication-by-nine carry is eight. A continuation bit `e` emits
`f=(9e+k) mod 2` and changes the carry to `floor((9e+k)/2)`.
The full final carry, not a truncated suffix, is appended to the output.

Use the carry graph `H_(9,M)` and the binary-window graph of
[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|L957]].
The carry root is `rho=9M-1`. Its vertex `v` corresponds to
`(rev_K(floor(v/9)),rev_K(v mod M),floor(v/M))`, where reversal
uses exactly `K` bits. Its edge with input `e` leads to
`floor((v+9Me)/2)`. The graph has `9M` vertices and `18M` edges.
Let `U` be its all-one edge circulation. Both its window projections
are the vector `p` with every transition coordinate equal to nine.
Thus `ell(p)=18M`. Initial-bit and terminal-state coordinates are
unchanged when a circulation is inserted.

## Signed profile matching modulo a complete circuit

An accepting carry vertex has final input bit one. Its carry is
`4,...,8`; after flushing it, the length gain in (1) is
`g=bitlength(k)-3`, either zero or one. Make the finite graph with
vertices the possible terminal input memory states, and one edge for
each accepting carry vertex, pointing to the final output memory
after its flush and bearing weight `g`.

This boundary graph has a positive-weight cycle. Iterate real
multiplication by `9/8` on an irrational positive mantissa, recording
the leading `K` bits and binary-exponent changes. No iterate is a
rational partition boundary. Every resulting transition is realized
by arbitrarily large integers in the residue class (1): the additive
constant tends to zero after normalization, so the leading bits and
length change agree. The exponent changes have unbounded sum.
If every finite boundary cycle had weight zero, deleting cycles
would bound that sum by the number of vertices. Fix a boundary cycle
whose total weight is positive, and fix a root-to-endpoint path for
each of its phases.

Let `C` be the integral circulation lattice of the window graph and
write `P=C/Z p`. This finitely generated abelian group need not be
torsion free. The equal-length lattice

\[
 D=\{(u,v)\in C^2:\ell(u)=\ell(v)\}                \tag{2}
\]

projects to a finite-index subgroup of `P x P`. Indeed the only
obstruction to adjusting representatives by multiples of `p` to
equal lengths is their length difference modulo `18M`. By L957 the
joint image of integral carry circulations has finite index in `D`.
Its image `J` in `P x P` therefore has finite index, and its first
projection is all of `P`. Choose a positive integer `d` annihilating
the finite group `(P x P)/J`; then

\[
 dP\times dP\subseteq J.                            \tag{3}
\]

At each boundary phase, signed transition profiles with its fixed
first bit and final state form an affine copy of `C`. Reduce them
modulo `Z p` and then `dP`. There are finitely many resulting
classes, even if `P` has torsion. A fixed root-to-endpoint path
and arbitrary signed carry circulations give the possible pairs
of profiles at consecutive phases. Every input class has an output
class because the first projection of `J` is onto.

The finite graph of phase/class pairs has an outgoing edge at every
vertex, hence a directed cycle. Its length is a positive multiple
of the chosen boundary cycle. Pick one representative in `P` for
each visited vertex. These choices can be used simultaneously on
all edges: changes from a witnessing representative are in `dP`,
and (3) permits either change independently. Lift the resulting
differences to signed integral carry circulations and add the fixed
paths. We obtain signed integral flows `f_i`, each with one unit
of root-to-accepting-endpoint balance, such that their completed
profiles satisfy

\[
 P_K(y_i)=P_K(n_{i+1})+b_i p,
 \qquad b_i\in\mathbb Z.                            \tag{4}
\]

At this stage the notation denotes signed profiles, not positive
words. Summing their transition counts already gives

\[
 18M\sum_i b_i=\sum_i g_i>0.                        \tag{5}
\]

The next step realizes these precise flows while controlling the
order-sensitive statistics; signed lattice freedom alone does not.

## Realization with fixed longest runs

Choose one Euler circuit `E` of `U`, based at `rho`. Its length is
`18M`, it visits every vertex, and both of its projected words
contain both bits. A simple directed cycle has length at most `9M`.
Inserting one such cycle at a visit to its base vertex in `E`
therefore gives a root-based closed walk of length at most `27M`.
Both projections still contain both bits. Call this a decorated
circuit; an undecorated `E` is allowed too.

Choose

\[
 r=S+K+64M+16.                                      \tag{6}
\]

There is a closed root-based walk `W_r` whose input and output both
attain zero and one runs of length exactly `r`, with no longer run.
Here is the precise construction from the four blocks in
[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_proof|L959's
run-setting argument]]. Begin with `010`, emitting `010` and moving
from carry eight to carry three. Append its four blocks
`I_Z,I_O,O_Z,O_O`, with their parameter equal to `r`. Each starts
and ends at carry three with input and output ending in an isolated
zero. Their combined length is `4r+24`; they set all four maxima
to `r` and no run exceeds `r`. Append `1^(K+3)`: the first three
ones emit `010` and reach carry eight, and the next `K` emit ones.
Both memories are then all ones, so this is a closed walk at `rho`.
Its trailing one runs have lengths `K+3` and `K`; its first bit
is zero. These boundaries prevent a run of length `r` from merging
with an uncontrolled neighboring run.

For each signed flow `f_i`, choose a simple path `g_i` from `rho`
to its accepting endpoint, of length at most `9M-1`. Subtract the
edge-count vectors of `W_r` and `g_i` from `f_i`. The result `h_i`
is an integral circulation. Choose `c_i>=0` so that
`h_i+c_i U` is nonnegative. Every nonnegative integral circulation
is a sum of simple directed cycles, counting their multiplicities:
follow positive edges until a vertex repeats, subtract the resulting
simple cycle, and repeat. Let `m_i` be the total number of cycles.

Choose one integer `N>max_i(c_i+m_i)`. Realize `f_i+NU` in this
order:

1. the run-setting walk `W_r`;
2. `m_i` decorated copies of `E`, one for each simple cycle of
   `h_i+c_iU`;
3. `N-c_i-m_i` ordinary copies of `E`;
4. the terminal path `g_i`.

Each decoration is inserted at a vertex that `E` visits, so this
is one connected path with the required boundary. Its edge count is
exactly

\[
 W_r+(N-c_i)U+(h_i+c_iU)+g_i=f_i+NU.                \tag{7}
\]

There are no unsupported Euler-connectivity or denominator-clearing
steps. In particular `N` may be arbitrarily large without making
any decorated circuit longer than `27M`.

Prepend the fixed low input and output words of (1), and append
the full final carry only on the output. The low words have length
at most `S` and meet the initial zero of `W_r`. Runs inside `W_r`
are bounded by `r`. Between decorated circuits, a run can meet at
most two circuits, because each contains both bits in each projection;
its length is at most `54M`. At the first circuit the preceding
tail contributes at most `K+3`. At the last circuit the terminal
path and flush contribute at most `9M-1+4`. These bounds are all
strictly below (6). Thus the two longest runs on both completed
words are exactly `r`. Their last input and output bits are one,
so the words are canonical positive integers, not padded words.

Adding the same `NU` to every flow shifts both its profiles by
the same `Np`, preserving (4). All low residues and the actual
three-step guards follow from (1).

## The complete-circuit pump and contradiction

Insert `t>=0` further copies of `E` immediately after `W_r` in
each path. They add `tU` to its carry counts and `tp` to both
profiles. The run bounds just proved are unchanged, including the
two junctions. Let the resulting positive integers be `n_i(t)`
and `y_i(t)=T^3(n_i(t))`. Their bit lengths grow by `18Mt`,
all four run maxima are `r`, and their low residues remain `-5`.
Equation (4) becomes equality of the complete joint data when
the next parameter is `t+b_i`.

Choose an initial parameter large enough that all partial sums of
the finitely many offsets remain nonnegative around one circuit.
By (5), the total increment `D=sum b_i` is positive, so this is
also true on every repetition. A weakly decreasing rank based on
the stated joint data would then be nonincreasing on
`n_0(t+jD)`, even though these integers tend to infinity. This
contradicts coercivity. A strict rank into a well-founded order
would instead give an infinite descending chain.

Only the rank identifies equal profiles and run statistics. No
equality between successive integers has been asserted, so no
infinite positive Collatz orbit has been constructed. Every actual
segment used has depth at most two; it is also allowed under every
larger cap. This proves precisely the statement's obstruction.
