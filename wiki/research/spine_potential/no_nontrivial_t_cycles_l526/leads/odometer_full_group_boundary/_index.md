---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary
desc: |-
  Open literature lead: Juschenko-Monod (Theorem A) makes
  topological full groups of minimal Cantor systems amenable. The
  +1 map on Z_2 x Z_3 is a minimal odometer, and every multiplier-1
  rcwa bijection with {2,3}-smooth moduli acts as piecewise powers
  of it (the lead's own embedding argument, its upgrade check), so
  the piecewise-translation stratum of the class-transposition world
  is amenable -- far above the affine shadow. Paradox enters
  CT_{2,3}(Z) only with nontrivial multipliers: sign-seeing
  instruments must consume expansion data.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:37:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: open.**

The sibling
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|ambient
class-transposition sandwich]] draws the amenable pole at the
metabelian affine shadow -- Z[1/6] semidirect Z^2, metabelian,
solvable, amenable -- and the paradoxical pole at the ambient
CT_{2,3}(Z), with parity pieces as the separating structure. A
theorem of record moves the certified amenable boundary strictly
upward, off the affine shadow and into the piecewise world:
K. Juschenko and N. Monod, "Cantor systems, piecewise translations
and simple amenable groups", Ann. of Math. (2) 178 (2013), no. 2,
775-787 (arXiv:1204.2132), Theorem A, prove that the topological
full group of every minimal Cantor system is amenable. Tier-0
literature context throughout: cited, not verified here, and
carded, statement checked, proof unverified
([[../library/juschenko_monod_2013_cantor_systems_amenable/theorem_a|Theorem A]]
on the card; the minimality and embedding arguments below are this
lead's own, not checked there).

**Where the boundary lands.** The +1 map on Z_2 x Z_3 -- the
closure of Z under the {2,3}-smooth moduli that define the
class-transposition world -- is a minimal Cantor odometer: Z is
dense, so the translation is minimal, and the residue classes mod
2^i 3^j are exactly the clopen pieces the rcwa world cuts. A
multiplier-1 rcwa bijection translates each residue class by an
integer, so on the corresponding clopen piece it acts as a fixed
power of the odometer, and the whole map is piecewise powers of the
+1 shift with clopen pieces and a locally constant exponent -- an
element of the odometer's topological full group. By Theorem A that
full group is amenable; it is nonabelian (equal-moduli class
transpositions at different levels already fail to commute) and far
beyond the affine shadow, whose own multiplier-1 part is only the
abelian translations. In particular Kohl's generator
a = tau_{0(2),1(2)} -- recorded with the generators on the sibling
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/_index|signed_schreier_geometry
lead]] -- is an equal-moduli class transposition, hence
multiplier-1, hence in the full group, as is every equal-moduli
class transposition.

**What this sharpens in the design law.** The sandwich's design law
prices every cycle-front instrument by the pole it factors through.
This boundary names the ingredient that buys the paradox: not piece
structure (the full group carries arbitrarily fine clopen pieces),
not the +1 shift (the odometer lies in its own full group), not
nonabelianness -- only nontrivial multipliers, the x2/x3 expansion
carried by unequal-moduli transpositions like b and c. The paradox
that destroys exactly the cone/positivity data where the sign lives
enters CT_{2,3}(Z) with expansion and only with expansion. So a
sign-seeing paradox-side instrument must consume multiplier data,
and any translation-only reading stays on the mean-blind amenable
side -- extending
[[research/models_computation/b_blindness_theorem_l48/leads/mean_blindness_brick/_index|Level
1 of L48's mean_blindness_brick, means see no integers, from the
affine shadow to the whole piecewise-translation closure]] -- an
author-recorded lead, cited for navigation, not standing.

**Scope against the Tarski-side sibling.** The sibling
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|gt_tarski_side
lead]] cites the same paper as candidate machinery for the open
question of where G_T = <a, b, c> itself sits, and records why it
is not a citation there: b and c scale, so the G_T action is
piecewise affine, not piecewise translation. This entry is the
complementary certified half: the multiplier-1 stratum of the
ambient group -- the part that IS piecewise translation -- is
amenable as a direct citation, no extension of the technology
needed. What remains open in that sibling's cell is exactly what
expansion adds, which is this boundary read from the other side.

**Consistency check against unrefereed 2026 manuscripts (2026-10-06).**
Two release preprints touch this boundary and leave it where it is; both
are carded with claims checked and no proof verified.
[[../library/openai_2026_thompsons_group_f_nonamenable/theorem_1_1|Theorem 1.1 of the Thompson manuscript]]
claims that F is not amenable. F sits in V = CT_2(Z): F ≤ T ≤ V is
standard and uncarded (Cannon–Floyd–Parry 1996), V = CT_2(Z) is
[[../library/kohl_2017_collatz_groups/remark_1_4|Kohl's Remark 1.4]], and
Remark 3.4, recorded on the same card page, is the dictionary, matching
the generators κ, λ, μ, ν of CT_2(Z) to Cannon–Floyd–Parry's A, B, C, π_0
and drawing them on the binary tree of residue classes, whose node at
depth a is a residue class mod 2^a and, in Cannon–Floyd–Parry's tree, a
dyadic interval of length 2^(-a). Under that dictionary an affine piece of
slope 2^(a-b) from one such interval onto one of length 2^(-b) is the map
r_1 + 2^a k ↦ r_2 + 2^b k between residue classes, a translation only when
a = b; a nontrivial element of F fixes 0 and has a linear piece of slope
2^k with k ≠ 0, so it carries a nontrivial multiplier and is not a
piecewise translation. F meets the translation-only stratum certified
amenable here only in the identity, and the claimed paradox sits on the
expansion side of this boundary, where the design law above says it must.
Reading the tree's nodes as dyadic intervals and F's elements through the
dictionary is this lead's own, not the manuscript's, which says nothing
about V or about class transpositions, and not Kohl's, whose remark draws
the tree of residue classes alone.
[[../library/openai_2026_infinite_finitely_presented_simple_amenable_group/_index|The simple amenable group manuscript]]
argues amenability, by correlated random polygonal partitions, for a group
of piecewise translations of a two-dimensional polygon Stone space, the
translations drawn from a group Γ ≅ Z² acting freely on that space; Theorem
A, stated for one minimal homeomorphism, does not apply to such an action,
and amenability does not follow from the rank of the acting group, since
Elek–Monod exhibit a free minimal Cantor Z²-action whose full group contains
a nonabelian free group, as that manuscript recalls. The +1 odometer on
Z_2 x Z_3 is a Z-action, so Theorem A remains the citation of record here
and the new method is context only. No verdict, upgrade condition or kill
test changes.

**Not a reformulation.** A boundary-placement note on the sandwich:
it locates the certified amenable/paradoxical boundary inside the
ambient group; no implication toward the conjecture or toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is
asserted, so no bridge obligation arises.

**Upgrade condition.** The half-page check that multiplier-1 rcwa
bijections with {2,3}-smooth moduli embed in the topological full
group of the (2,3)-adic odometer -- the exponent function is
locally constant with clopen level sets, and the continuous
extension of the bijection from dense Z is a homeomorphism -- then
file the refined boundary as a clause on the sandwich card,
cross-linked to L48's brick. Kill test: a paradoxical decomposition
of the class-transposition world using translation-only pieces
would contradict Theorem A, so exhibiting one refutes this entry as
stated.
