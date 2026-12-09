---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/evidence
desc: |
  Exact stdlib evidence for the carry-shifted coset-minimum descent lead:
  affine carries, parity cylinders, the two-rung decoder, bounded coset
  minima/orders, exact integer lifts, finite principal-coset witnesses,
  plus/twin and corner-sign controls, and planted mutations failing closed;
  plus the normal-form leg (Lemma M odd minima, the Lemma NF equivalence
  against the literal clause, the case-A/case-B census, the K_B refutation
  sweep) aggregated by the main driver.
tags: []
sources: []
created: 2026-08-01T02:16:32Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/evidence/main.py|main.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/evidence/normal_form.py|normal_form.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/evidence/verify/_index|verify/]]: Fresh-parameter refutation leg from the commissioning chain's detached
hostile pass: an independent implementation of the card's displayed
definitions (imports no filed evidence code) attacking the section-10
equivalence both directions, the two-rung decoder at a fresh height,
the normal form, the K_B obstruction at z=3, and the congruence
ghost.  Author-side under the tier law — one grading cycle by the
commissioning reviewer, not an independent verification cycle; the card
stays tier 0.

***

Run:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/evidence/main.py
```

The positional output directory defaults to `output/` beside the driver; pass
another directory to keep a verification run separate.  `--quick` lowers only
the finite caps.  The driver uses Python's standard library and exact integers.

A full run of `main.py` also invokes the second leg `normal_form.py` (the
Lemma M / Lemma NF / case-split / \(K_B\) battery of the parent page's
Sections 11--12, with its own ten planted mutations) and fails unless that
leg exits 0.  The leg also runs standalone with the same output-directory
convention.

The evidence checks finite mechanisms and examples.  It does not prove the
universal condition \(K_{\rm cmd}\), its implication, its converse, or the
Collatz conjecture.  The proof obligations are stated on the parent page.
