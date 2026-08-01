---
name: spine_potential/L315_reaching_one_iff_kills/leads/coset_minimum_descent_sufficiency/evidence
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
updated: 2026-08-01T02:16:32Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/coset_minimum_descent_sufficiency/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/coset_minimum_descent_sufficiency/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/coset_minimum_descent_sufficiency/evidence/main.py|main.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/coset_minimum_descent_sufficiency/evidence/normal_form.py|normal_form.py]]: ...

***

Run:

```sh
python3 main.py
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
