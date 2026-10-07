---
name: theory/spine_potential/L694_bare_spine_composition
desc: |
  L694: the conditional bare-spine composition. On the explicit lossy
  spine L(6) — proved cofinal, admissible, (LC), no tight rung — the
  Collatz conjecture is equivalent to three bare-spine iff-components
  G0 and G1 and G2P, quantified over valid readings and every
  enumerated fiber member, with no lift index; per-shell L526/L527/
  L528/L529 iffs componentwise. Conditional, in-statement, on exactly
  the tier-0 rows: L601 and L684-L689 statement fidelity plus L690.
tags: []
sources: []
id: L694
statement: |
  Fiber machinery and vocabulary as in L693; parity words via the
  classical parity-vector bijection (L601's seed map).  CONDITIONALITY,
  part of the statement: assume the author-recorded statement fidelity
  of L601 and L684-L689 (all `proved | 0`, read live from the ledger)
  and L690's Lemma 1/Theorem 2.  Let `L` be a cofinal admissible (LC)
  spine with `Q_j >= 6` at every rung whose first-rung caps bound the
  fiber sizes (first rung `(5,3)`, or any `Q_1 = 6` rung); the explicit
  spine `L(6)` — 6-banded rungs `Q_i = 6` thinned to `A`-gaps `>= 3`,
  first rungs `(41,26), (125,79), (190,120), ...` — is PROVED cofinal,
  admissible, (LC) and spread at every pair, with no tight rung
  anywhere, so on `L(6)` every spine hypothesis is discharged rather
  than assumed.  For `z in Z_2` write
  `Per(z)`/`D(z)`/`H(z)` for periodicity/DIV*/H1 of its parity word and
  `Pos(z)` for `z in Z_{>=1}`; by L693(iii) the fiber-constant predicate
  `Inf_L(rho)` (infinitely many nonzero binary digits of one,
  equivalently every, member of `F_L(rho)`) is well defined.  The four
  bare-spine iff-components, with no lift index and no tight rung:
  `G0_L  <=> forall valid rho, forall z in F_L(rho): Per(z) and Pos(z)
  => z in {1, 2}`; `DIV_L <=> ... : D(z) => Inf_L(rho)`; `G1_L <=> ... :
  H(z) => Inf_L(rho)`; `G2P_L <=> ... : D(z) and not Inf_L(rho) =>
  H(z)`.  THEOREM (at the stated tier-0 foundations): `L526 <=> G0_L`,
  `L529 <=> DIV_L`, `L527 <=> G1_L`, `L528 <=> G2P_L`,
  `DIV_L <=> G1_L and G2P_L`, and `CollatzConjectureC <=> G0_L and
  DIV_L <=> G0_L and G1_L and G2P_L` — each a literal change of index
  through the total fiber partition of Z_2 (quantifying over valid
  readings and enumerated fiber members) and L684-L689's kernel-pinned
  bridges, not an implication.  The member quantifier is load-bearing:
  the `-6/-5` H1 split witness shows a representative-only rendering is
  false.  NOT claimed: no factor is proved or promoted — the reindexing
  inherits no tier from L315; whether the pinned Stern-Brocot transport
  spine satisfies all-scale (LC) stays open (`L(6)` sidesteps it by
  design and carries no transport-minimum content); the finite-stopping
  boundary (the source lead's Theorem 6/R1) is not part of this row.
  [map: C/T; keyhole coordinate; conditional on named tier-0 rows]
status: proved
tier: 0
depends_on: [L526, L527, L528, L529, L601, L684, L685, L686, L687, L688, L689, L690, L693]
created: 2026-08-01T06:15:00Z
updated: 2026-10-07T20:44:09Z
---

# theory/spine_potential/L694_bare_spine_composition

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L694_bare_spine_composition/evidence/_index|evidence/]]: Dispatcher into the bare-spine lead's composition certificates: the
L(6) spine-existence battery and the bare-spine certificate with the
composed-predicate legs, run in place with real exit codes.

***

**Dependency roles.** The conditionality is exactly the named tier-0
rows: assume the author-recorded statement fidelity of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] and the collective L684-L689 class
(all `proved | 0`, read live from the ledger), and
[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]]'s Lemma 1/Theorem 2.
The L684-L689 class comprises
[[theory/spine_potential/L684_tape_form_cycle_shell/_index|L684]],
[[theory/spine_potential/L685_tape_form_divergence_shell/_index|L685]],
[[theory/spine_potential/L686_tape_form_g2p_horn/_index|L686]],
[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]],
[[theory/spine_potential/L688_tape_form_horn_partition/_index|L688]], and
[[theory/spine_potential/L689_tape_form_conjecture/_index|L689]].
Its kernel-pinned iff declarations are consumed collectively by literal
substitution through the parity-vector bijection.
[[theory/spine_potential/L693_bare_spine_fiber_enumeration/_index|L693]]
supplies the support-constancy license for `Inf_L`. Under this same
conditionality,
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
are the open statement targets of the `G0_L`, `DIV_L`, `G1_L`, and
`G2P_L` equivalences, respectively; no factor is proved or promoted.

## Significance

The keyhole program's Phase-2 shape at full width: the conjecture itself,
and each of L315's four shells, rendered as reading-quantified
iff-components on an explicit spine whose hypotheses are all discharged.
The conditionality is exactly the named tier-0 rows — when the
L601/L684-L689 fidelity class and L690's core audit land, this row's
condition empties without any edit here.

## Proof

Theorem 5 and the L(6) theorem + corollary of
[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/_index|bare_spine_composition]]
(L693's shared derivation package), proved there in full: the total-fiber re-quantification
identity, L693's support-constancy license for `Inf_L`, and literal
substitution through the parity-vector bijection into L684-L689's
kernel-pinned iff declarations; the L(6) construction discharges
cofinality, admissibility, (LC), spread and the first-rung caps by band
selection and Dirichlet-class arguments only (CV1-clean; no effective
input).  The content survived the compositions package's
independent hostile cycle (C3 refutation-failed on the mathematics); the
reviewer's C3 (e) dependency check fails at the live tier-0 standing of
L601, L684-L689 and L690, and the grading record beside the report on the
shared derivation package's verify surface classifies that failure as
dependency-tier — the in-statement conditionality is exactly right as
filed, not the definitional-material exception.

## Scope and sign-site

The sign rides the imported bridges: L684-L689 spend the `+1` at their
kernel forms, and the parity-vector bijection carries it into the fiber
quantifiers; this row adds coordinate bookkeeping only.  Twin transport:
the components are plus-lane by construction (the bridges are); nothing
here transports to `3n-1`.

## How to verify

```sh
python3 evidence/main.py
```

The dispatcher runs L693's shared derivation `spine_existence.py` (the L(6)
battery: two independent regenerations of the spine, per-pair (LC) and
spread, Q-spectrum witnesses) and `main.py` (the bare-spine certificate
with the composed-predicate legs) in place, bare python3.

## Current standing

Proved (conditional as stated), tier 0 — author-recorded.  Clause content
survived one independent hostile verification cycle on the mathematics,
with its dependency check failing at the tier-0 rows the condition names
(C4's overreach in the shared derivation was repaired by the author and is
excluded from this row's statement); this card/statement pairing has not
itself been audited.  On 2026-10-07 the statement's spine hypothesis was
corrected from a cofinal admissible (LC) spine whose first-rung caps
bound the fiber sizes to one with `Q_j >= 6` at every rung as well, as
the shared derivation's "The bare-spine composition" and "The exact
fibers and the H1 split witness" sections state it (the exact fiber
`{-6,...,-1}` carrying the `-6/-5` witness needs `6 D_j < M_j` at every
rung); this narrows the general-spine claim and leaves its `L(6)`
content, where every `Q_i = 6`, unchanged.

## Roadmap

- [x] Exact conditional statement; L(6) realizability; independent cycle over
  the source clauses; (e)-dependency grading.
- [ ] Fresh-context adversarial audit of this card's statement pairing.
- [ ] Discharge the condition: L601's whole-statement fidelity obligation
  and the dependent L684-L689 fidelity audits remain unresolved.
- [ ] All-scale (LC) on the pinned transport spine (open; Baker routes are
  CV1-fenced) — would restore transport-minimum content that `L(6)`
  deliberately forgoes.

**Next:**

1. An independent reviewer adversarially audits the card-to-derivation
   correspondence (naturally beside the shared package's repaired Theorem 6
   sentence and L693's pairing).
2. Kernel target for the re-quantification identity after that audit.
