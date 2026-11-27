---
name: research/g0_cycles/base_six_boundary
desc: "Exact base-six boundaries preserve literal forcing and finite integer support, but the declared single digit and two-column additive laws have no nontrivial boundary observable."
tags: []
sources: []
created: 2026-10-24T20:57:23Z
updated: 2026-10-24T22:09:58Z
---

# research/g0_cycles/base_six_boundary

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/base_six_boundary/digit_table|digit_table]]: Derivation of the signed base-six carry table, its units and leading boundaries, and exact affine cycle controls.

[[research/g0_cycles/base_six_boundary/two_column_laws|two_column_laws]]: The exact adjacent-column law space has zero quotient by constants and horizontal coboundaries; a positive dual also blocks strict unweighted local inequalities.

***

The route asks whether a local space-time conservation law can distinguish the
finite positive integer rows of a hypothetical nontrivial cycle from rational
periodic rows with the same literal forcing. Such a distinction would be a new
input to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's exclusion of
nontrivial positive integer shortcut cycles]].

**Answers for the declared classes.**
[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_index|L1120 classifies
the single digit laws and proves that their boundary sums are identities]].
Allowing arbitrary digit functions, incoming and outgoing row-parity labels,
and any positive geometric column weight does not produce a separator.
[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_index|L1121
classifies the adjacent-column laws with their shared carry retained]]:
every solution is a constant law plus a horizontal coboundary. It also rules
out strict unweighted local inequalities in the same class. These are
author-recorded obstructions to the stated suppliers, not a classification of
every boundary-sensitive digit argument and not a proof of L526.

The single digit test is a 72-equation, 24-unknown linear system, with a direct
elimination valid for every positive real weight. The
[two-column test](two_column_laws.md) has 432 equations and 144 unknowns,
with exact polynomial rank certificates covering every positive weight.
All 72 tiles and all 432 compatible pairs are individually realizable on finite
positive integer rows, so neither result comes from imposing laws on
impossible local states. The exact integer controls and the two rational
controls are replayed in the
[claim's evidence](../../../theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence/_index.md).
The [two-column evidence](../../../theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence/_index.md)
replays them for that larger class. No external automaton theorem is used.

## The argument and the broken supplier

1. **Held:** the [digit table](digit_table.md) follows directly from
   \(2y=x\) and \(2y=3x+1\). A row's parity labels are fixed across its
   columns, its units carry is its actual parity, and a finite positive row
   has zero terminal carry.
2. **Held:** choose arbitrary real \(F_p\) on the six digits and
   \(G_{pq}\) on the branch carry alphabet. Require on every tile
   \(F_q(b)-F_p(a)=G_{pq}(k)-\lambda G_{pq}(l)\), with
   \(\lambda>0\). Multiplication by \(\lambda^j\) telescopes horizontally;
   cyclic row matching telescopes vertically.
3. **False supplier:** a nonconstant boundary observable exists in this
   class. L1120 gives exactly \(F_p=A_p\), \(G_{pq}=B_{pq}\), with
   \(A_q-A_p=(1-\lambda)B_{pq}\). Neither the literal units carry nor the
   terminal carry vector is detected.
4. **Open replacement:** construct a quantity outside this class whose sign or
   equality cases use literal forcing \(+1\) and simultaneous extinction of
   the whole carry vector. Prove that it rules out every primitive positive
   integer temporal cycle except \(1,2\). Such a theorem would imply L526;
   it is not supplied here.

At weight one the solution space consists of a common digit constant and four
constant fluxes, one for each parity pair. At any other positive weight it has
two free row constants and the four fluxes are determined by their differences.
In either case the cycle sum is zero before any digit or boundary value is
examined. Choosing another scalar column weight, including six, cannot repair
this class.

## What finite support contributes

For a positive rational periodic word with actual parity labels
\(p_i=[x_i]_2\), put
\(A_{i,h}=[x_i]_{6^h}\), where its denominator is coprime to six, and
write \(m_i=1+2p_i\). Take \(h\ge1\). The exact carry vector is

\[
k_{i,h}=\frac{m_iA_{i,h}+p_i-2A_{i+1,h}}{6^h}.   \tag{C}
\]

It contains an actual integrality condition: its simultaneous vanishing at a
finite height is equivalent to the whole positive rational cycle being an
integer cycle contained in \([0,6^h)\). For the nontrivial direction, zero
carries make the truncated residues satisfy the same cyclic affine equations
as the rational points. Their differences satisfy
\(2u_{i+1}=m_i u_i\), hence
\((2^N-3^K)u_0=0\), and \(2^N\ne3^K\). Thus all differences vanish.
For a positive cycle with an odd step, no residue can be zero: a zero would
stay zero under the actual shortcut successor and could not return through an
odd row. Conversely finite nonnegative integer expansions give zero carries.

This equivalence uses the one globally matched cycle and the actual units
parities. Independently selected local states do not supply it. Finite support
is therefore a real constraint absent from nonintegral rational cycles, but
L1120's conservation laws cannot observe it. The new notation alone supplies
no extinction obstruction.

The two \(3x+5\) cycles through 187 and 347 yield positive rational
\(3x+1\) cycles through \(187/5\) and \(347/5\). They have the same
literal \(+1\) units rule as the target, while their terminal carry vectors
do not vanish. Every classified boundary law still vanishes on them. No
argument here treats those rational cycles as integer counterexamples.

## Relation to the existing failures

[[research/g0_cycles/phase_sensitive_cycle_counting/failures_and_next_tests|The
phase-sensitive failure map proposes the base-six boundary test]].
Its older obstructions have different scopes:

- [[theory/g0_cycles/L1147_two_adic_tail_identity/_index|L1147 identifies two
  residue tails]], so taking them as independent cannot supply this law.
  L1120 instead solves the displayed local system directly.
- [[research/g0_cycles/phase_sensitive_cycle_counting/forcing_and_carries|The
  arbitrary-forcing controls]] forbid discarding the literal forcing. Here
  that forcing is retained at column zero.
- [[theory/g0_cycles/L1148_compact_return_window/_index|L1148 retains the
  actual integer height restriction]], while
  [[theory/g0_cycles/L1149_bounded_path_collision_bound/_index|L1149 refutes
  the proposed total collision bound]] even on bounded integer paths.
  Neither result classifies the present boundary laws.

These are contextual comparisons, not premises of L1120's proof.

## Post-mortem and the adjacent-column replacement

The proposed supplier fails before any large cycle search: even the division
tiles force the digit density to be constant, and the odd-branch table then
forces every carry flux to be constant. Additional precision in these same
function values or another positive geometric weight cannot change that fact.

The [adjacent-column replacement](two_column_laws.md) allows arbitrary
two-digit densities and whole-tile fluxes while retaining the shared carry.
It falls outside L1120's hypotheses. Its exact classification is nevertheless
also negative: only constants and horizontal coboundaries survive, and their
boundary terms cancel around time. L1121 proves positive-row realizability of
every pair and covers every positive geometric weight, including any
exceptional weight a finite numerical sample could miss.

The immediate inequality repair has also been tested: at weight one, a
strictly positive left annihilator of the local system forces every
nonnegative residual to be zero. That rules out strict unweighted local
inequalities in this ansatz. Weighted or globally conditioned inequalities
remain outside the classification, but no concrete separator or cycle bridge
has been constructed for them.
