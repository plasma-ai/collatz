---
name: g1_tower/L593_first_attainer_financing_law
desc: |
  L593 (the first-attainer financing law): for every anchor the
  clearance is financed exactly by the FIRST pd anchor after it —
  four faces of one object (first-attainer, nearest-neighbour, record
  ledger, terminal spike), with the two repairs (reset tie priority;
  Q > 0 on the unclipped forms) part of the statement, the scope
  correction reading the row as a sharpening of L578(e), and the L305
  join (a join, not a rename). Composed with L577(E), H1 becomes a
  nearest-neighbour demand on consecutive pd anchors, TENDING
  preserved termwise. Map: T.
tags: []
sources: []
id: L593
statement: |
  THE FIRST-ATTAINER FINANCING LAW. Setting: L577's anchor vocabulary.
  For every anchor i, with M = max_{h>i} B_{ρ_h} (attained — L527's
  kernel-held d3_isGreatest plus L577(A)'s anchor-only record), THE FIRST
  ATTAINER j OF M IS PRECISELY THE FIRST PD ANCHOR AFTER i, and:

      Q_i = max(0, 3d_j − 2(ρ_j − e_i))                    (first-attainer)
      Q_i = max(0, Θ_i),  Θ_i = 2d_i + 3d_j − 2(ρ_j − ρ_i) (nearest-neighbour)
      Σ_{h<s} Q_{i_h} = 5Σ_{h≤s} d_{i_h} − 3d_{i_0} − 2d_{i_s} − 2(ρ_{i_s} − ρ_{i_0})
                                                            (record ledger)
      3d_j − 2g_h = Q_i + 2(e_h − e_i)   (Q_i > 0)          (terminal spike)

  with the record-ledger identity holding on every positive sub-stretch
  (the "maximal stretch" phrasing is bookkeeping, not a hypothesis).
  Composed with L577(E): Q_i → ∞ ⟺ Θ_i → ∞ along consecutive pd anchors,
  termwise — the TENDING form is preserved with no infinitely-often
  weakening.
  THE TWO REPAIRS ARE PART OF THE STATEMENT. Repair 1 (tie priority):
  L577(C)'s carry/reset alternatives are NOT exclusive — at seed 27,
  anchor r = 18, both the reset term 3d′ − 2g and the carried term
  Q_{r+1} − 2(d′+g) equal Q_r = 1. The exact max recursion survives (it is
  the repaired L577(C) now on the ledger); any case-split gives reset tie
  priority. Repair 2 (Q > 0 on the unclipped forms): the terminal-spike
  identity and the "reset attains iff the next anchor is pd" reading both
  require Q_i > 0 (seed 3, anchor r = 0: next anchor pd while Q_r = 0, raw
  margin −3).
  SCOPE CORRECTION (novelty honesty). The record-ledger face is
  algebraically identical to L578(e)'s telescope
  Σ(5δ_n − Q_n) = S_a − S_b, and L578(e) already carries the
  canonical-next-pd-anchor witness clause. The marginal content over the
  standing row: the unconditional all-anchor form with the max-clip, the
  both-directions identification "first attainer = first pd anchor after
  i", and the two repairs. THE ROW READS AS A SHARPENING OF L578(e), NOT A
  NEW OBJECT.
  THE L305 JOIN (a join, not a rename). On the positive-clearance tail the
  last pd time before ρ_j is ℓ_i = e_i − p_i with p_i = ⌈Q_i/5⌉ (L577(E)),
  and L305(b) at (ℓ_i, ρ_j) — strict-interior convention, part of L305's
  claim — reduces exactly to 3d_j = 2(ρ_j − e_i) + Q_i; the compression is
  reversible there. At Q_i = 0 clipping destroys the negative raw margin
  and L305 does not recover it without the source exit; consecutive pd
  times inside a cluster degenerate L305(b) to the definition of pd. L305
  carries NO second bound; the join smuggles none. [map: T]
status: proved
tier: 0
depends_on: [L577, L578, L305, L527, L428]
created: 2026-07-30T02:50:00Z
updated: 2026-07-30T02:50:00Z
---

# g1_tower/L593_first_attainer_financing_law

[[g1_tower/_index|..]]

[[g1_tower/L593_first_attainer_financing_law/evidence/_index|evidence/]]: Machine evidence for the financing identity and its localization
corollary: the exact cross-check of the three faces (first-attainer
form, record-ledger form, terminal-spike form) on common seeds with
mutation controls, the one-line derivation of the spike localization
from the first-attainer identity, and the entry point pinning the two
exhaustive bounds of record.

***

**Area frame.** [[g1_tower/_index|The g1_tower chapter frames the tower
program whose H1 demand this claim makes nearest-neighbour]].

## Significance

The financing identity that turns the clearance demand into a
nearest-neighbour law: composed with
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]](E), H1 is
equivalent to `2δ_k + 3δ_{k+1} − 2(ρ_{k+1} − ρ_k) → ∞` over CONSECUTIVE pd
anchors — the entry-3 hinge of the
[[spine_potential/L527_g1_tower_kill/routes/record_financing_map/_index|record_financing_map]]
(the map's gap is thereby one induced hop wide, not one future-envelope
wide). The scope correction is part of the statement: the row reads as a
sharpening of [[g1_tower/L578_clearance_financing_cap/_index|L578]](e),
not a new object. The transition law consumed as machinery is
[[g1_tower/L428_shared_break_ledger/_index|L428]]'s own sign-bearing hop
congruence `3^d m ≡ 1 − 2^g (mod 2^{g+d'})` (open-row citation, machinery
only; machine-checked exact and not modulo one extra power of two on this
claim's evidence). The spike localization is one algebraic line from the
first-attainer identity
([evidence/localization_note.md](evidence/localization_note.md)).

## How to verify

The identities are elementary from L577(A)/(C)/(E)'s repaired forms,
[[g1_tower/L305_arrival_depth_atlas_ii/_index|L305]](b) (tier 1,
strict-interior convention) for the join, and L527's kernel-held
`d3_isGreatest` for attainment; the two repairs carry their exact
counterexample seeds inside the statement. `evidence/main.py` runs
`probe_cluster.py` at the two exhaustive bounds of record and requires the
recorded totals to reproduce exactly: zero failures over 423,390 anchor
roles, 394,595 consecutive-pd-anchor pairs, 80,820 positive ledger
stretches, and 294,285 terminal resets (seed-max 20000), and the adopting
pass's clean-state re-run — 100,003 seeds, 2,381,300 anchor/hop checks,
4,287,291 L305 pairs, 453,676 ledger stretches, 1,624,692 terminal
localizations (seed-max 100000) — with four independent mutation controls
firing in each run.

## Current standing

Proved, tier 0 — author-recorded. Adoption history: the law survived one
independent fresh-context adversarial pass (a full re-derivation in this
front's coordinates) and one detached re-walk that re-ran every check from
a clean destination with byte-identical outputs — both non-author with
respect to the map but SAME-CHAIN (this front), so the tier stays 0;
steward A's outside pass is the commissioned next audit. Custody: this
front (transferred at adoption). Row citations read live tiers: L577 and
L578 tier 0, L305 tier 1, L428 open (machinery citation).

## Roadmap

- [x] Statement (with the two repairs and the scope correction inside),
  runnable evidence with pinned totals, and the L305 join filed; the
  map's entry 3 points here.
- [ ] Steward A's outside verification pass (commissioned).

**Next:**

1. Steward A's outside pass.
2. Consumers: the map's entry-5 forced-payment statement work and entry-7
   upper-law slot read this row's currency.
