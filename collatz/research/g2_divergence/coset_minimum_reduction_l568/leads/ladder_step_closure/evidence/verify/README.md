---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/README
title: Second-cycle independent verification record
desc: |
  Candidate verdicts on two explicitly separated frozen surfaces: the
  all-parts package and its mathematical core.
tags: []
sources: []
created: 2026-07-31T21:06:21Z
updated: 2026-09-05T00:54:50Z
---

# Second-cycle independent verification record

[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/_index|..]]

***

The merged verifier report is adopted at `evidence/verify/report.md`; the
parent grading **CONCURS in full** with both verdicts below. This is a frozen
candidate record at tier 0 and makes no promotion.

## Surface 1: frozen all-parts package

As of 2026-07-31, the candidate verdict is **refuted-as-stated**. The package
counted an external sibling transport theorem as an internal component, stated
a 10-turn/6-straight check whose sole carrier covered only 3+3, and accepted
deletion of every deep PRUNE row with status zero. These are verdicts on the
frozen package, not later repaired bytes.

## Surface 2: mathematical core at the same pin

For the conductor identity, fan closed form, PROJ, C1/C2/C3 statements,
BETA-CL, phase transport, phase/order certificates, and premised stride
collapse, the candidate verdict is **refutation-failed** under the disjoint
primitive-root/BSGS and bulk-SPF second cycle. This subset verdict does not
upgrade the all-parts package and does not attach to later repaired bytes.

The preserved exact legs are `stepcl_cyclic_q.py`,
`stepcl_component_presence.py`, and
`stepcl_prune_mutation.py`. The latter two target a `git archive` of the
frozen pin; the carrier census also compares the lead page and its
`evidence/main.py` byte-for-byte with their bytes as they stood on 2026-07-31.
They are the verifier's legs, filed under names that say what they check.
Representative reruns from the repository root:

```sh
python3 collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/stepcl_cyclic_q.py
python3 collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/stepcl_component_presence.py --artifact-root <the tree as it stood on 2026-07-31>
python3 collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/stepcl_prune_mutation.py --artifact-root <the tree as it stood on 2026-07-31> --scratch-dir <scratch>
```
