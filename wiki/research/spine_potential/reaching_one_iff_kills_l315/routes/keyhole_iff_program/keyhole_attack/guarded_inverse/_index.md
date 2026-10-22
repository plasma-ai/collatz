---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse
desc: |
  Guarded multiblock inverses at 4n+1 give actual smaller mergers,
  but least-child choice, a forward-height cap and finite-profile
  depth budgets fail. Recycling forward pd prefixes has exact guards
  and successful controls; whole-H1 availability remains unproved.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence/_index|evidence/]]: Complete smaller-seed absence tests for the original controls,
exact prefix-recycling windows on full terminating futures,
and an actual pd-record recycling success.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/pd_profiles|pd_profiles]]: Initial pd profiles coexist with arbitrarily deep ternary inverse
obstructions or with an explicit successful multiblock merger.
Finite profile information alone cannot fund inverse odd depth.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/policy_failures|policy_failures]]: Exact failures of irreversible least-branch choice and a forward-height
cap, plus complete absence certificates for the three initial controls.
The failures are local policy failures, not counterexamples to H1.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/prefix_recycling|prefix_recycling]]: Replaying an actual forward prefix as an inverse word turns
availability into an exact moving-modulus congruence with a height
window. It gives real smaller mergers, but pd supplies no proved hit.

***

The target is the smaller-merger link in step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
Let \(n\) be a hypothetical least positive natural seed satisfying H1.
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|minimum-seed and merger argument]]
gives an odd \(n\not\equiv2\pmod3\), a ternary unit \(E=4n+1\),
and the actual join \(T^3(E)=T(n)\).
A positive integer \(m<n\) with \(T^h(m)=E\) would share the entire
eventual H1 tail and contradict minimality.

The inverse arithmetic and several local policy failures are held at
author-recorded standing. The construction's availability from the whole
H1 tail is unproved. In particular, a predecessor below \(E\) need
not be below \(n\).

## Exact inverse state

For a positive odd ternary unit \(y\), use
\[
B_k(y)=\frac{2^k y-1}{3},\qquad k\ge1.
\]
An edge is retained when its output is a positive odd integer prime to
three. Its actual forward word is \(1\,0^{k-1}\). The admissible
exponents form two residue classes modulo six:

| \(y\bmod9\) | Least representatives |
| --- | --- |
| 1 | 2, 4 |
| 2 | 1, 3 |
| 4 | 2, 6 |
| 5 | 3, 5 |
| 7 | 4, 6 |
| 8 | 1, 5 |

Indeed the numerator must be \(3\) or \(6\pmod9\).
Every retained edge has positive odd output; \(3B_k(y)+1=2^k y\)
checks both the first odd branch and the exact number of following
even branches.

After \(a\) backward choices, keep the whole state
\[
y_a=\frac{2^{H_a}E-C_a}{3^a},\quad
H_0=C_0=0,\quad
H_{a+1}=H_a+k,\quad C_{a+1}=2^k C_a+3^a.
\]
The forward blocks occur in reverse order of the backward choices.
Contraction for the consumer is exactly
\[
0<2^{H_a}E-C_a<3^a n.
\]
The positive carry is retained, including its order. No slope-only
comparison replaces this test.

## Editable argument and open coupling

The intended argument chooses branches and lookahead from actual forward
pd records of \(E\), while checking inverse residues and heights.
For \(d(x)=v_2(x+1)\), time \(p\) is pd when
\[
3d(T^{p+j}E)\le3d(T^pE)+2j\qquad(j\ge0).
\]
H1 means that for every \(V\), all sufficiently late pd times have depth
greater than \(V\). It is not a condition on every run.

The held and open links are:

1. The minimum-seed restrictions, actual join and whole-tail invariance
   above are the inherited tier-0 merger argument.
2. [[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825 supplies exact finite score maxima on natural orbits]].
   Repeated selection gives pd times tending to infinity; under H1
   their depths tend to infinity. The selected return need not be the
   next pd time.
3. The inverse formulas above provide actual positive integral words
   whenever their guards pass. The
   [[theory/g1_tower/L831_greedy_inverse_trap/_index|multiblock control in L831]]
   and the
   [[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/prefix_recycling|forward-prefix recycling operation]]
   both give real smaller predecessors on specified natural inputs.
4. Availability on every hypothetical least natural H1 seed is open.
   The required arithmetic barrier would show that perpetual failure
   forces one finite \(V\) such that every forward tail contains a
   pd time of depth at most \(V\). No retained argument proves it.
5. If step 4 supplied a successful inverse, its actual endpoint and
   strict inequality \(m<n\) would compose with step 1 to contradict
   minimality. This is a conditional composition, not a G1 exclusion.

Inverse odd depth may exceed \(v_3(n)\), as required by
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827's positive-anchor obstruction]].
The construction permits interleaved odd blocks, outside
[[theory/g1_tower/L828_single_run_companion_cover_bound/_index|L828's single-block family]].
Keeping only the two least exponent representatives is a policy
restriction. No result here permits discarding the higher representatives.

## What the policy tests decide

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/policy_failures|exact policy comparison]]
rejects irreversible least-child selection and a cap at the endpoint's
whole forward maximum. At \(n=5871\), greedy choice is trapped above
\(n\), although \(m=5791\) reaches \(E\). Every successful inverse
has a peak at least \(125252\), while the entire forward future of
\(E\) has maximum \(75248\). Alternatives and excursions outside
that envelope can be essential.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/pd_profiles|profile comparison]]
uses
[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|L830's residue-preserving pd completion]]
to reject an inverse-depth budget determined solely by a fixed finite
initial pd profile. The same profile can accompany arbitrarily deep
positive-anchor obstructions or an explicit successful inverse phase.
This advances a necessary information requirement, not the availability
theorem.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/prefix_recycling|prefix-recycling replacement]]
uses the complete ordered word and full arithmetic of the actual
endpoint. It replaces tree enumeration by a concrete congruence modulo
\(3^a\) and an exact height window. It has a successful pd-record
control, but other controls fail even when all forward prefixes and all
padding exponents are allowed. Its proposed H1 hitting law is unproved
and is not presented as a reduction in difficulty.

Each comparison retains its first-principles post-mortem. The resulting
choice is to reject the stated local certificates and retain the
unrestricted arithmetic coupling as an open requirement. No positive
H1 availability link moved. The tests do not rule out every adaptive
policy, and no finite inverse-search miss is used as an absence proof.

## Remaining mathematical requirement

A further construction must explain how the full ordered natural H1
tail forces an actually integral inverse whose complete carry makes
its value less than \(n\). It must supply a new law connecting the
ternary phase to that strict height inequality. Profile-only budgeting,
local height dominance, and a forward-envelope bound cannot supply it.
Allowing an unbounded search does not itself supply it either.

The known controls terminate, and L830 fixes initial pd decisions
without asserting convergence or eventual H1. None is a natural H1
counterexample. The full keyhole conventions remain those of the
consumer: both signs of \(\Delta\), the permanent \(\{0,1\}\)
fiber, NatKR/EZ rather than L568's Read, and the distinct
consolidation (S) and per-rung (T) directions. L315 is an assembly
result; L714 and the G1 kill remain open.

All arguments here are author-recorded by Plasma AI. No independent
verification, source theorem about availability, or G1 exclusion is
asserted.
