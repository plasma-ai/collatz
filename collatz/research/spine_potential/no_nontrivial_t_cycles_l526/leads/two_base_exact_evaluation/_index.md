---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation
desc: |
  Open lead: a q-Lucas-style exact-evaluation program for the
  (2,3)-deformed binomial structure of the closure sum, consuming only
  the cell relation. The channelized congruence law survived exact
  probing; the scalar and visible-affine instantiations are falsified
  (47/100 block tests, both exact controls passing). The named
  obstruction every re-entry must control: the 3^l suffix-count
  channel.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/_index|evidence/]]: The exact evaluation-law probe: channelized q-Lucas congruence law
survives; scalar and visible-affine instantiations fail 47/100
block tests with both exact controls passing — the 3^l suffix-count
channel is load-bearing. Exit 0 = green.

***

**Status: open.** Tier-0 throughout. The idea: the closure carry sum's
(2,3)-deformed binomial structure may admit a q-Lucas-style EXACT
evaluation law — a phase ledger evaluated at the point (arg f, never a
magnitude), consuming only the cell relation, with the twin fibers as
built-in positive controls.

## What survived and what died (evidence/, re-run from this location)

The exact probe (`evidence/probe.py`, `evidence/assets/two_base_evaluation.json`, formulation
in `evidence/formulation.md`, verdict in `evidence/verdict.md`)
separates the idea's layers:

- **Survived:** the CHANNELIZED congruence law — the deformed-binomial
  evaluation decomposed by an explicit suffix-count channel indexed by
  powers 3^l — passed every exact test run against it.
- **Falsified:** the scalar instantiation and the visible-affine
  instantiation (evaluation laws that erase the channel) failed 47 of
  100 block tests, while both exact positive controls passed — the
  failure is the instantiations', not the harness's.

## The named obstruction

The 3^l suffix-count channel is load-bearing: any evaluation law that
projects it away is measurably false at toy scale. A re-entry into this
lead must CONTROL the channel — carry it as explicit state in the
evaluation law — never erase it. The channelized law's survival is what
keeps the lead open; its exact general statement (and what it buys at
the corner cell against the closure demand) is the open question that
would upgrade this lead.

## Lens, twin, fences

The phase ledger IS the object: evaluation at the literal point, never
a magnitude summary, per the relative_phase_wall's surviving demand
(the corner_window door's sixth amendment). Twin fibers are the built-in
positive controls, and the probe's controls passed. No divisor named,
no expected count consumed, no real relaxation (L5/L118/L167 respected,
tier 0 read live from `collatz/lemmas.md`).
