---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence
desc: "Exact replay contract for finite ordinary paths and complete residue interval tests."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:45:35Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence/main.py|main.py]]: ...

***

Run from the repository environment:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence/main.py
```

The default performs every retained check; there is no quick mode. It
uses Python exact integers and fractions and the retained complete-word
constructors under `compensated_words/evidence/util` and
`compensated_words/word_transport/evidence/util`. The original forcing
input is `active_sum_and_difference` in the former owner's
`assets/complete_sources.json`; it is freshly reconstructed by the full
source criterion. All local words, flags and congruence parameters appear
in the checker and in the claim proofs. There is no scratch-path input.

The checks reconstruct the adjacent high paths, the seed family at
parameters0,1,17, the weak-band equality and the complete H8 normal form,
the seven native cycles and local transition. The infinite seed family
uses the affine proof in L2378, not extrapolation from these three tests.

For L2379, complete word increments, ordinary source phases, primitive
periods and maxima are checked afresh. Finite residue support is computed
by two methods. Every prefix and tail pair is regenerated from all positive
words at its exact clocks. The final arithmetic exclusion is checked by
an indexed join and an independent complete endpoint product. Generated
intermediate data are passed directly between the checks, never accepted
from a cached success file.

The run takes a few seconds and uses less than1GiB on an ordinary
workstation. Failed obligations raise even under Python optimization;
the entry point returns the shared Checker's status. All outputs go to
ignored `output/`. These are author checks, not independent review.
The source-conditioned E_min implication remains open.
