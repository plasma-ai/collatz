---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation
desc: |
  Open lead: a q-Lucas-style exact-evaluation program for the
  (2,3)-deformed binomial structure of the closure sum, consuming only
  the cell relation. The channelized law (the defining concatenation
  identity) holds exactly; the scalar instantiation fails 47/100 block
  tests with both exact controls passing, and the visible-affine one
  finds no nonidentity stabilizer. The named obstruction every
  re-entry must control: the 3^l suffix-count channel.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/_index|evidence/]]: The exact evaluation-law probe: channelized q-Lucas congruence law
survives; the scalar instantiation fails 47/100 block tests with
both exact controls passing — the 3^l suffix-count channel is
load-bearing — and the visible-affine instantiation dies on finding
no nonidentity affine stabilizer. Exit 0 = green.

***

**Status: open.** Tier-0 throughout. The idea: the closure carry sum's
(2,3)-deformed binomial structure may admit a q-Lucas-style EXACT
evaluation law — a phase ledger evaluated at the point (arg f, never a
magnitude), consuming only the cell relation, with the twin fibers as
built-in positive controls. Corrected 2026-10-07: the 47/100 count is
the scalar law's alone, the visible-affine instantiation died by
finding no stabilizer, and the channelized law's survival is that of an
identity, as `evidence/verdict.md` records.

## What survived and what died (evidence/, re-run from this location)

The exact probe (`evidence/probe.py`, `evidence/assets/two_base_evaluation.json`, formulation
in `evidence/formulation.md`, verdict in `evidence/verdict.md`)
separates the idea's layers:

- **Survived:** the CHANNELIZED congruence law — the deformed-binomial
  evaluation decomposed by an explicit suffix-count channel indexed by
  powers 3^l — had zero failures in the 100 block tests, as it must:
  it is the defining concatenation identity of the carry fibers, so
  its survival checks the harness and is no evidence for a reduction.
- **Falsified:** the two visible instantiations that erase the channel.
  The scalar one-period block law failed 47 of 100 block tests (11, 12,
  12, 12 at moduli 13, 139, 101, 431), while both exact controls (the
  no-3 q-Lucas law and the channelized law) passed — the failure is
  the instantiation's, not the harness's; and the visible-affine
  phase-ledger symmetry found no nonidentity affine stabilizer at the
  toy cells (5,8), (7,11), (3,7), (4,9), the (7,11) twin keeping its 11
  zero-fiber words.

## The named obstruction

The 3^l suffix-count channel is load-bearing: the scalar law that
projects it away is measurably false at toy scale, first at a = 1,
k = 2 at every modulus. A re-entry into this
lead must CONTROL the channel — carry it as explicit state in the
evaluation law — never erase it. What keeps the lead open is that the
kill reaches only the stated visible instantiations: a proved mechanism
that eliminates or controls the channel dependence (l mod ord_m(3)),
and what it buys at the corner cell against the closure demand, is the
open question that would upgrade this lead.

## Lens, twin, fences

The phase ledger IS the object: evaluation at the literal point, never
a magnitude summary, per the relative_phase_wall's surviving demand
(the corner_window door's sixth amendment). Twin fibers are the built-in
positive controls, and the probe's controls passed. No divisor named,
no expected count consumed, no real relaxation (L5/L118/L167 respected,
tier 0 read live from `wiki/lemmas.md`).
