---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer
desc: |
  Exact binary carries compare positive integer steps directly.
  Signed envelopes calibrate at depth one, but arbitrary finite-window
  profile readouts fail at every larger cap. Ordered products retain
  the unresolved depth-two and all-depth construction.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|target]]
is the exclusion of every bounded-depth divergent positive orbit,
at every finite cap. A bound on all its values suffices; termination
and cycle exclusion are stronger than needed. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds|typed word-bound route]]
requires weak decrease on every auxiliary mixed-base rewrite. This
alternative removes that requirement and compares only canonical
representations of actual shortcut successors.

## Exact arithmetic instead of auxiliary inequalities

Read binary words from the least significant bit, ending at the
actual most significant one. An even input loses its initial zero.
For an odd input `n=2p+1`, use the exact identity

\[
 T(n)=3p+2.                                         \tag{1}
\]

Multiplication consumes a bit `e` with carry `k`, outputs
`f=(3e+k) modulo 2`, and updates `k=floor((3e+k)/2)`.
The initial carry is two, and all subsequent carries lie in
`{0,1,2}`. At a canonical endpoint the carry is one or two;
its remaining bits must be appended to the output. Omitting this
flush would change the integer being compared.

Fix a low prefix length `S>=B+1` to decide the depth guard. The
input residue is its actual numerical residue modulo `2^S`.
After that prefix, arbitrary finite continuations ending in one
are precisely the positive inputs with that low prefix. Memory
states used to price the bits record their *reading order* and
are distinct from the numerical residue. The
[[theory/g2_divergence/L924_signed_binary_envelope_bound/_proof|exact simulation proof]]
covers all such finite words and the remaining short inputs. No
arbitrary infinite parity stream or negative cycle supplies an
integer realizer. The positive `3x-1` cycle still uses `v_2(x-1)`
under negation, not the depth convention of this positive `+1` map.

## Why one additive canonical cost is insufficient

One might price each binary transition from its incoming prefix
residue and add a terminal charge, allowing all charges to be
signed. This tests actual numerical steps alone; the auxiliary
inequalities responsible for the earlier affine-prefix obstruction
are absent.

[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_index|L923]]
still rejects this class when its memory has at most four bits.
Its exact positive-step identities force the all-zero self-loop
charge to be nonpositive. The rank is then bounded above along
the powers of two and cannot bound integer size. At memory three
the witness uses only nine starts, all at most 73; at memory four
it uses 25 starts, all at most 397. It does not depend on a
coefficient box, individual nonnegativity or an unsatisfiability
verdict. The rank's reading convention there is from high to low;
the exact statement and its boundary charges are not silently
identified with another window convention.

**Post-mortem.** Removing auxiliary comparisons alone does not
rescue these additive canonical ranks. Allowing signed charges
also does not rescue the proved class. The failure concerns
coercivity on all positive integers, not a proved restriction to
divergent survivors. Maxima, noncommutative coupling and longer
windows lie outside L923. The stronger L958 obstruction below rules
out finite-window profile readouts at every memory; ordered coupling
remains outside its scope.

## A globally positive signed envelope

[[theory/g2_divergence/L924_signed_binary_envelope_bound/_index|L924]]
uses a maximum of finitely many signed word costs. Its first
component is exactly binary length; the others may have arbitrary
rational charges. Thus global positivity and coercivity are
immediate, without assigning a nonnegative charge to every digit.

For each output component, each allowed low prefix and each parity
case, choose an input component that bounds it. A potential on the
finite exact carry graph certifies the comparison for every
accepted continuation by its initial, edge and terminal
inequalities. The source choice may differ between output
components. The maximum then weakly decreases on every actual
guarded step. The bit-length baseline bounds the whole capped
orbit, with the ordinary `{1,2}` continuation included if one is
reached. This covers both zero and positive lower growth rates.

All finite conditions, including short words and the positive end
guard, are stated on L924's card. They are a sufficient criterion,
not a theorem that the required coefficients exist. A successful
envelope at each cap would even give a polynomial excursion bound
for that cap; this is stronger than mere nondivergence.

The exact `B=K=1`, `S=d=2` calibration has one negative digit
charge. Its two components are binary length and binary length
minus one plus twice the input parity. Each component alone fails
on an actual allowed step; their maximum is binary length plus
parity and works. The retained certificate checks every graph
inequality and every boundary. This shows the signed maximum is
operative, rather than another name for a single additive rank.

## The whole-word repair and its exact failure

The coefficient domain for the canonical probes is the rationals,
with no coefficient cutoff. An initial class required every digit
charge to be positive and permitted source switching by odd depth,
then by the full low residue. These depth-two tests supplied no
certificate. The signed-envelope replacement fixes only the
bit-length baseline and allows every other charge to have either
sign. For `B=2`, `K=S=3`, and three components, the fixed-source
policy constraints returned infeasible without a retained
unsatisfiability certificate. At `K=S=4` with three components,
the search supplied no verdict. These are discovery outcomes, not
proved obstructions to those parameter choices or to the route.
A relaxation allowing uniform averages of subsets of the three
source components also supplied no verdict. An average is bounded
by their maximum, but no successful depth-two averaged certificate
is supplied.

The missing whole-word choice was tested directly through connected
integer Euler flows. This removes the fixed-policy requirement and
preserves actual finite positive integers. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/profile_pumping|resulting
profile-pumping argument]] proves a stronger failure:
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958]]
excludes every coercive function of any finite binary-window profile,
even with an arbitrary fixed low residue. In particular, no number
of signed additive components at any finite memory gives the required
weak bound at `B>=2`. Its proof uses L957's uniform circulation-lattice
result and exact positive `110` segments. It is not a finite-search
infeasibility claim.

**Post-mortem.** The successful depth-one maximum establishes that
global positivity need not come from positive local charges. At
depth two, however, retaining transition totals loses information
that exact integrality and the positive boundary do not recover.
Whole-word selection among costs that still depend only on those
totals does not restore the lost order. This closes the envelope
repair, including the fixed-policy and unrestricted-source variants.
The conditional implication in L924 remains valid; its higher-cap
coefficient premise cannot hold. No actual divergent orbit is
constructed by the profile matches.

The replacement uses
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
max-plus word products]], whose internal path can change state while
reading the word. Its exact carry simulation has a depth-one
calibration and no depth-two certificate. Constructing those ordered
maps, and then a family for every finite cap, remains open. A
whole-future language restriction would also need an actual-orbit
proof before it could evade the obstruction. No case of bounded-depth
divergence at `B>=2` is excluded. The global CARRY argument retains
composition with DEEP and CT.
