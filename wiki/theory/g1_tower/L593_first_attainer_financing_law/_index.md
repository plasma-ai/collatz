---
name: theory/g1_tower/L593_first_attainer_financing_law
desc: |
  L593 (the first-attainer financing law): for every anchor the
  clearance is financed by the FIRST pd anchor after it — four faces
  of one object (first-attainer, nearest-neighbor, record ledger,
  terminal spike), the two repairs (reset tie priority; Q > 0
  unclipped) in the statement, the scope correction (a sharpening of
  L578(e)), and the L305 join (a join, not a rename). Composed with
  L577(E), H1 becomes a nearest-neighbor demand on consecutive pd
  anchors, TENDING preserved termwise. Map: T.
tags: []
sources: []
id: L593
statement: |
  THE FIRST-ATTAINER FINANCING LAW. Setting: L577's anchor vocabulary.
  For every anchor i, with M = max_{h>i} B_{ρ_h} (attained — L527's
  kernel-held d3_isGreatest plus L577(A)'s anchor-only record), THE FIRST
  ATTAINER j OF M IS PRECISELY THE FIRST PD ANCHOR AFTER i, and:

      Q_i = max(0, 3d_j − 2(ρ_j − e_i))                    (first-attainer)
      Q_i = max(0, Θ_i),  Θ_i = 2d_i + 3d_j − 2(ρ_j − ρ_i) (nearest-neighbor)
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
  Q_{r′} − 2(d′+g) (r′ = 23 the next anchor) equal Q_r = 1. The exact max
  recursion survives (it is the repaired L577(C) now on the ledger); any
  case-split gives reset tie priority. Repair 2 (Q > 0 on the unclipped
  forms): the terminal-spike identity and the "reset attains iff the next
  anchor is pd" reading both require Q_i > 0 (seed 3, anchor r = 0: next
  anchor pd while Q_r = 0, raw margin −3).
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
depends_on: [L577, L578, L305, L527, L379]
created: 2026-07-30T02:50:00Z
updated: 2026-10-07T20:45:14Z
---

# theory/g1_tower/L593_first_attainer_financing_law

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L593_first_attainer_financing_law/evidence/_index|evidence/]]: Machine evidence for the financing identity and its localization
corollary: the exact cross-check of the three faces (first-attainer
form, record-ledger form, terminal-spike form) on common seeds with
mutation controls, the one-line derivation of the spike
localization from the first-attainer identity, and the entry point
pinning the two exhaustive bounds of record.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the tower
program whose H1 demand this claim makes nearest-neighbor]].

## Significance

The financing identity that turns the clearance demand into a
nearest-neighbor law: composed with
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E), H1 is
equivalent to `2δ_k + 3δ_{k+1} − 2(ρ_{k+1} − ρ_k) → ∞` over CONSECUTIVE pd
anchors — the entry-3 hinge of the
[[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record_financing_map]]
(the map's gap is thereby one induced hop wide, not one future-envelope
wide). The scope correction is part of the statement: the row reads as a
sharpening of [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](e),
not a new object. The transition law consumed as machinery is the
sign-bearing hop congruence `3^d m ≡ 1 − 2^g (mod 2^{g+d'})`, the 2-adic
valuation of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U, the
hop identity `m'·2^{d'+g} = 3^d·m + (2^g − 1)` (machine-checked exact and not
modulo one extra power of two on this claim's evidence);
[[theory/g1_tower/L428_shared_break_ledger/_index|L428]], an open row, states
the same congruence. The spike localization is one algebraic line from the
first-attainer identity
([evidence/localization_note.md](evidence/localization_note.md)).

## How to verify

The identities are elementary from L577(A)/(C)/(E)'s repaired forms,
[[theory/g1_tower/L305_arrival_depth_atlas_ii/_index|L305]](b) (tier 0,
author-recorded; strict-interior convention) for the join, and [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s kernel-held
`d3_isGreatest` for attainment; the two repairs carry their exact
counterexample seeds inside the statement. `evidence/main.py` runs
`probe_cluster.py` at the two exhaustive bounds of record and requires the
recorded totals to reproduce exactly: zero failures over 423,390 anchor
roles, 394,595 consecutive-pd-anchor pairs, 80,820 positive ledger
stretches, and 294,285 terminal resets (seed-max 20000), and the adopting
pass's clean-state re-run — 100,003 seeds, 2,381,300 anchor/hop checks,
4,287,291 L305 pairs, 453,676 ledger stretches, 1,624,692 terminal
localizations (seed-max 100000) — with five independent mutation controls
firing in each run; the first-attainer identification is checked raw on
every role, including the `Q = 0` face the clipped formulas hide.

## Current standing

Proved, tier 0 — author-recorded. Adoption history: the law survived one
independent fresh-context adversarial pass (a full re-derivation in this card's
coordinates) and one detached re-walk that re-ran every check from a clean
destination with byte-identical outputs — both non-author with respect to the
map but SAME-CHAIN. An outside fresh-context adversarial pass, charged to refute
and reading only bytes at the pin of 2026-07-30, re-derived all four faces on a
structurally disjoint route (exhaustive finite depth/gap words plus
whole-anchor-hop advancement) and attacked exactly the repaired faces — zero
clearance, reset/carry ties, non-maximal sub-stretches, the L305 convention —
refuting no identity; its one finding was the evidence's coverage sentence (the
first-attainer cross-check skipped the `Q = 0` face; witness seed 259, anchor
time 0: true first attainer at time 7 with score −5 against the immediate
anchor's −7), and the harness checks the raw first attainer on every role
including that face, with its own firing mutation control. Tier stays 0: the row
consumes L577 at its live tier 1 (the batch dependency-ordered verify pass ran
and booked it; this row's own tier assertion is a separate act). Row citations
read live tiers: L577 tier 1, L578 tier 0 (as of 2026-09-18 it read
tier 1), L305 tier 0 (author-recorded), L379 tier 1 (THEOREM U, for the
hop congruence), L527 open (only its
kernel-held `d3_isGreatest` consumed, for attainment). No report or grade of
these passes is retained under this card, so the tree warrants tier 0 only, and
a tier assertion needs such a retained record first. On 2026-10-07 the
statement's Repair 1 carried term was corrected from `Q_{r+1} −
2(d′+g)` to `Q_{r′} − 2(d′+g)`, r′ = 23 the next anchor at seed 27 (time 19 is
inside the anchor-18 block, not an anchor), as in L577(C)'s recursion and
seed-27 witness.

## Roadmap

- [x] Statement (with the two repairs and the scope correction inside),
  runnable evidence with pinned totals, and the L305 join filed; the
  map's entry 3 points here.
- [x] Outside fresh-context adversarial pass (run at the pin above; the
  four identities, both repairs, and the scope correction survived; the
  evidence's `Q = 0` coverage blind spot repaired with its own firing
  control).
- [ ] Tier assertion: its gate — the batch dependency-ordered verify
  pass over the consumed spine rows (L577) — has cleared (L577 holds
  tier 1, read live); the assertion still needs a retained, graded
  record of an independent fresh-context review under this card.

**Next:**

1. A retained, graded record of an independent fresh-context review of
   this row, for the tier assertion (the batch verify pass over L577 has
   cleared).
2. Consumers: the map's entry-5 forced-payment statement work and entry-7
   upper-law slot read this row's currency.
