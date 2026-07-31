---
name: g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/verify/README
title: Second-cycle independent verification record
desc: |
  Candidate verdicts on two explicitly separated frozen surfaces: the
  all-parts package and its mathematical core.
tags: []
sources: []
created: 2026-07-31T21:06:21Z
updated: 2026-07-31T21:14:18Z
---

# Second-cycle independent verification record

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/verify/_index|..]]

The merged verifier report is
`.fractal/main.collatz.research.verify_cycle2/memory/report.md`; the parent
grading **CONCURS in full** with both verdicts below. This is a frozen candidate
record at tier 0 and makes no promotion.

## Surface 1: frozen all-parts package

At frozen commit `481aa091a36a0ab7c77f9bca3de595b024b3ff88`, the candidate
verdict is **refuted-as-stated**. The package counted an external sibling
transport theorem as an internal component, stated a 10-turn/6-straight check
whose sole carrier covered only 3+3, and accepted deletion of every deep PRUNE
row with status zero. These are verdicts on the frozen package, not later
repaired bytes.

## Surface 2: mathematical core at the same pin

For the conductor identity, fan closed form, PROJ, C1/C2/C3 statements,
BETA-CL, phase transport, phase/order certificates, and premised stride
collapse, the candidate verdict is **refutation-failed** under the disjoint
primitive-root/BSGS and bulk-SPF second cycle. This subset verdict does not
upgrade the all-parts package and does not attach to later repaired bytes.

The preserved exact legs are `cycle2_lot_b_cyclic_q.py`,
`cycle2_lot_b_docket_presence.py`, and
`cycle2_lot_b_prune_mutation.py`. The latter two target a `git archive` of the
frozen pin. They are byte-identical adoptions of the child-memory originals at
`.fractal/main.collatz.research.verify_cycle2/memory/harness/lot_b_cyclic_q`,
`.fractal/main.collatz.research.verify_cycle2/memory/harness/lot_b_docket_presence`,
and `.fractal/main.collatz.research.verify_cycle2/memory/harness/lot_b_prune_mutation`.
Representative reruns from the repository root:

```sh
python3 math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/verify/cycle2_lot_b_cyclic_q.py
python3 math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/verify/cycle2_lot_b_docket_presence.py --artifact-root <extracted-481aa091>
python3 math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/verify/cycle2_lot_b_prune_mutation.py --artifact-root <extracted-481aa091> --scratch-dir <scratch>
```
