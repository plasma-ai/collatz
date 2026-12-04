---
name: research/g2_original_source_carry/forced_outputs/evidence
title: "Exact evidence for original forced outputs"
desc: "Seven deterministic replay groups with retained ordinary witnesses, complete guards, prices, gains, depths and controls."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for original forced outputs

[[research/g2_original_source_carry/forced_outputs/_index|..]]

[[research/g2_original_source_carry/forced_outputs/evidence/main.py|main.py]]: ...

***

The assets contain accepted exact ordinary integers, finite schedules,
affine states and conclusions. They are mathematical inputs; no cached success
is consumed. The main program freshly reconstructs the seven groups, propagates
every explicit failure under optimization, and compares the retained objects.
It writes only disposable products to ignored output. All arithmetic used in
checks is integer or Fraction arithmetic. Runtime is below one minute in one
sequential process; memory is below4 GiB. Required dependencies are the local
tools package and the Python standard library. The finite checks do not supply
an infinite ordinary realizer, complete minimality or arbitrary-H2 acquisition.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The complete proofs of L11557-L11561 identify each finite-to-infinite bridge.
The full-D cutoff is justified by243<256. Native signed cycles starting1,5,17
and quinary cycles starting1,13,17 close exactly and remain admitted.

`assets/README.md` and `util/README.md` describe the files in those
folders.
