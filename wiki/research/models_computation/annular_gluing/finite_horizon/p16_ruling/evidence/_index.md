---
name: research/models_computation/annular_gluing/finite_horizon/p16_ruling/evidence
title: "Subjects and exact controls for the P16 ruling"
desc: "Preserved corpus subjects, precise reading depth, and an independent full-horizon integer checker for the focused implication review."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:41:09Z
---

# Subjects and exact controls for the P16 ruling

[[research/models_computation/annular_gluing/finite_horizon/p16_ruling/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/p16_ruling/evidence/main.py|main.py]]: ...

***

The [focused review](../_index.md) examined the following mathematical
subjects on 2026-10-26. The snapshots preserve the complete corpus pages
except for the explicitly identified frontier excerpt. Their `.txt`
suffix keeps the preserved metadata and links outside generated wiki
views. These are the examined texts, irrespective of subsequent changes
to their canonical pages. No snapshot has been substantively edited.

The following source paths share the prefix
`wiki/theory/models_computation/annular_gluing/`:

| Source below that prefix | Preserved subject | Reading depth |
| --- | --- | --- |
| `L5007_finite_horizon_defect/_index.md` | [statement](assets/l5007_statement.md.txt) | Definitions and statement checked. |
| `L5007_finite_horizon_defect/_proof.md` | [argument](assets/l5007_argument.md.txt) | Shift identity, drift, defect bound, and convergence equivalence checked. |
| `L5008_shifted_window_descent/_index.md` | [coefficient-eight statement](assets/l5008_statement.md.txt) | General supplier form and short-horizon control inspected. |
| `L5008_shifted_window_descent/conditional_bound.md` | [conditional consumer](assets/rank_jump_consumer.md.txt) | Entire implication, finite address count, and quantitative bounds checked. |
| `L5011_shifted_window_descent_sixteen/_index.md` | [coefficient-sixteen statement](assets/l5011_statement.md.txt) | Exact universal statement and claimed consequences inspected; no universal proof exists in the subject. |

The following source paths share the prefix
`wiki/research/models_computation/annular_gluing/finite_horizon/`:

| Source below that prefix | Preserved subject | Reading depth |
| --- | --- | --- |
| `unit_carry/_index.md` | [whole sketch](assets/unit_carry_sketch.md.txt) | Entire sketch read; accounting and rank consumer checked. The independent content of L5012, L5013, and L5014 is outside this ruling. |
| `rational_controls.md` | [earlier controls](assets/earlier_controls.md.txt) | Scope and parameter conventions inspected; the integer 9 example recomputed. Its retuned control ranks are not reused. |

The section "Fixed original annuli and full-unit corrections" of
`wiki/research/frontiers.md` was read last as failure context; its
[preserved excerpt](assets/frontier_context.md.txt) supplies no proof
premise. No external paper or unverified literature result is consumed.
The review is separate from authorship and uses the supplied sketch as
context. It is a focused strength classification, with no blind
whole-claim or tier assertion.

## Independent computation

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/p16_ruling/evidence/main.py
```

The driver recomputes every local horizon directly from its own source
integer. It imports no annular implementation. It uses integer powers,
bit lengths, and exact comparisons; all required finite inputs are
explicit in the code. It reports a nonzero exit on any failed check,
including under `python -O`. Runtime is a few seconds and memory is
well below 2 GiB. `--quick` runs the same finite scope.

Coverage is four complete control cycles with literal additive term
of absolute value 1, coefficient 16 and slope 19/10; the short-horizon
counterexample at 9; nine complete original-integer windows and their
termination; the start-dependent saturation horizon on those nine
examples; and the two exact constants used in the drift and horizon
proofs. The universal implication and the quantifier distinction rest
on the written arguments, not this finite computation. No census or
test here establishes the universal supplier or its converse.
