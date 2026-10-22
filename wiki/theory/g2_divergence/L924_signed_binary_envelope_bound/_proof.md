---
name: theory/g2_divergence/L924_signed_binary_envelope_bound/_proof
desc: |
  Exact binary carries and canonical finite endpoints identify the
  positive map; graph potentials telescope to envelope descent, and
  the bit-length component gives a uniform orbit bound.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L924_signed_binary_envelope_bound/_proof

Use the objects and finite conditions on the
[[theory/g2_divergence/L924_signed_binary_envelope_bound/_index|L924 statement card]].
All words in this proof are finite canonical expansions of positive
integers. The state `q` stores the last `K` bits in their reading
order; since the reading is from low to high, it is not generally
the numerical residue of the represented integer. The prescribed
low residue `a` is a separate, actual numerical residue.

## Exact arithmetic and the positive boundary

For an even input `n=2p`, deleting the low zero gives the complete
canonical word of the positive integer `p`. Once the first bit
`b` of `p` has been read, the input and output memory states are
both `b`. Reading a common subsequent bit updates them equally.
Ending in state `q` odd is exactly the condition that the last
read bit is the most significant one. There is no accepted zero
integer or empty word.

For an odd input write `n=2p+1`. Then

\[
 T(n)=3p+2.                                         \tag{1}
\]

If the first `r` bits of `p` have been processed, the output bits
already emitted plus the remaining carry at place `2^r` represent
exactly three times that processed prefix plus two. This invariant
starts with carry two and is preserved by
`3e+k=f+2k'`, with `f in {0,1}`. Therefore (O) emits the low bits
of (1), with carry always in `{0,1,2}`.

A canonical positive input of length at least `S` is its prescribed
low word followed by an arbitrary finite continuation ending in
one. At that last bit, the carry update is
`floor((3+k)/2)`, hence the final carry is one or two. Flushing its
canonical bits gives the whole output with most significant bit
one. Conversely, every accepted continuation gives a finite positive
integer with exactly the prescribed low residue and the depth guard.
Thus all graph paths used in the certificate have their stated
arithmetic meaning, and every permitted long odd input is covered.
Words shorter than `S` are exactly the direct finite exceptions;
those of length `S` may end at the graph's initial state. Infinite
two-adic strings or negative cycles are not accepted finite words.

## The potentials imply the needed inequalities

For an even input and a fixed target component `j`, choose the
source `i` and potential from (E). The initial drop is at least
`phi(b)`. On each subsequent bit, the edge inequality propagates
this lower bound to the new state. The accepting-terminal
inequality then gives

\[
 R_i(n)\ge R_j(T(n)).                               \tag{2}
\]

The same induction with (P) applies to an odd graph. The initial
cost includes every fixed input and output prefix charge. Each
edge adds its exact input-minus-output transition charge. The final
condition includes both terminal charges and all carry-flush costs,
so it proves (2) with no missing boundary term. The direct finite
checks cover the short odd inputs. These arguments use signed
charges legitimately: only the displayed differences and potentials
are compared, and no individual charge is presumed positive.

For each `j` there is some `i` satisfying (2); they need not be the
same component. Taking the maximum gives `R(n)>=R(T(n))` on every
permitted input `n>=2`.

Component zero is exactly the number of bits, so

\[
 \operatorname{bitlength}(n)\le R(n).                \tag{3}
\]

Iterating on a capped actual orbit until one is reached, (2)--(3)
give `bitlength(x_t)<=floor(R(n))`. Thus
`x_t<=2^floor(R(n))-1`. If one is reached, the ordinary continuation
lies in `{1,2}`, proving the stated maximum bound. No termination
or exclusion of bounded nontrivial cycles was used.

Every component at an input with `ell` bits is at most
`U+C(ell-1)+H`, even when some charges are negative. Since
`ell-1<=log_2(n)`,

\[
 R(n)\le U+H+C\log_2 n.                             \tag{4}
\]

Before one, `x_t<2^bitlength(x_t)<=2^R(n)`, which with (4) gives
the polynomial bound. Its constants may depend on the cap and on
the chosen certificate. This is a stronger sufficient construction
than merely excluding divergence.

## The explicit signed calibration

At `B=K=1`, `S=d=2`, take the baseline component and a second
component with

\[
 (c_{1,0,0},c_{1,0,1},c_{1,1,0},c_{1,1,1})=(1,-2,4,1),\quad
 (u_{1,0},u_{1,1})=(2,1),\quad(h_{1,0},h_{1,1})=(0,1).           \tag{5}
\]

In any finite positive word, the count of transitions `01` minus
the count of transitions `10` is `1-b_0`, because the last bit is
one. Substituting (5) gives `R_1(n)=ell-1+2b_0`; the envelope is
therefore `R(n)=ell+b_0`. Neither component alone is weak on every
allowed step: the baseline increases at `5->8`, and component one
increases at `2->1`. Their maximum is weak at depth one.

The retained asset specifies every source choice and potential for
this model. The exact checker reconstructs the entire six-state
odd graph, both even graphs and all their boundary inequalities,
then replays them using rational arithmetic. It rejects changed
potentials, a missing state and deletion of the baseline. This
verifies (E)--(P), hence proves this instance for all positive input
lengths. It supplies no coefficients for depth two.
