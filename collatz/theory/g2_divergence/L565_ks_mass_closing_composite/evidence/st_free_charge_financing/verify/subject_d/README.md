---
name: theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_d/README
title: Subject (d) verifier harness
desc: |
  The reviewer's subject-(d) harness note, adopted: the static/data attack
  that refutes the two extended-level instruments' claimed structural
  independence (shared forward core, 5/5) and the exact halving
  sentence, and the disjoint reverse sample at j = 16, 18, 20 that
  reproduces the window counts, minima and both proxy aggregates.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject (d) verifier harness

***

`independence_attack.py` attacks the claimed independence itself: both
purported instruments enumerate every odd exit forward with the same Syracuse
primitive, valuation extraction, gap predicate, and chain predicate. Agreement
therefore does not protect against a shared forward-core bug. Its data check
uses exact integers and `Fraction`s and rejects exact-halving as a concrete
failing input. It prints
`STRUCTURAL_INDEPENDENCE_CLAIM=REFUTED shared_forward_core=5/5`, the frozen
data core's pass line, a `HALVING_SENTENCE_REFUTED` row at each of
`24→26`, `26→28` and `28→30`, and the normalized-shape trend line.

Subject (d)'s structurally disjoint reproduction requirement is met by
`independent_reverse_sample.py` at `j=16,18,20`. It builds a reverse Syracuse
adjacency graph and traverses returns backward to exits, reproducing window
counts (4,478 / 17,718 / 70,710), minima (703 / 1,819 / 4,255), and both
proxy aggregates. It shares neither enumeration direction nor
orbit-generation primitive with the two forward instruments. A `j=20`
window-count-plus-one mutation is rejected; the terminal line is
`INDEPENDENT REVERSE SAMPLE PASS`.

## Rerun

From the repository root:

```sh
python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_d/independent_reverse_sample.py
```

`independence_attack.py` reads pinned bytes, so it takes a frozen extraction
root. Rebuild one from the pin and run against it:

```sh
mkdir -p <scratch>/frozen
git archive --format=tar a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc \
  math/g2_divergence/L565_ks_mass_closing_composite \
  | tar -x -C <scratch>/frozen
python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_d/independence_attack.py \
  <scratch>/frozen
```

`<scratch>` is any directory outside the corpus.

## Adoption

`independent_reverse_sample.py` is adopted byte-identical to the reviewer's
filing. `independence_attack.py` carries one declared repair, paths only, and
under convention 9 the harness vocabulary of its docstring was edited: the
frozen extraction root it reached through the reviewer's runtime storage is now a
required argument, as in the sibling `mutation_gate.py` at L583's home. No
assertion, datum, or verdict path changed.

The reviewer's other two subject-(d) commands are **not** adopted. `rerun_both.py`
copies and re-runs the two pinned author instruments under a 2100-second
budget and compares their output to the filed JSON; `verbatim_rerun.sh` runs
the evidence page's own `rs_class_aggregates.py` recipe from a clean copy and
passes only when that recipe fails on its missing `census/` output directory.
Both are author reruns bound to the reviewer's scratch extraction, both drive
committed corpus evidence that re-runs from its own home, and both findings
are recorded in the adopted report — the recipe defect is already repaired on
the extended-levels evidence page. The verdict this harness serves is on
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/README|the batch record]];
neither the harness nor its adoption asserts a tier.
