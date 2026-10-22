---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/evidence
desc: |
  Exact primitive-symbol and finite-composition checks, named failures
  of telescoping and pair invariance, and full-future pd certificates
  for the natural controls. No finite diagnostic tests H1.
tags: []
sources: []
created: 2026-10-20T21:06:16Z
updated: 2026-10-20T21:06:16Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/evidence/main.py
```

The default and `--quick` run the same checks, normally in a few seconds.
The dependencies are Python's standard library and the shared `tools`
checker. Inputs resolve from `assets/witnesses.json` beside the driver;
no output files are written. Arithmetic uses exact integers only.

The controls were constructed from the reset congruences on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/_index|owning page]].
The small controls are literal orbit segments; the deep and matched-residue
controls are specified by congruence parameters and independently retained
core values. The checker reconstructs them and follows every branch.
Euclidean Jacobi evaluation is compared with trial factorization on the
small grid and with prime-carrier evaluation on the large controls.

The finite coverage consists of 1524 positive reset identities,
108 negative-companion resets, and 384 successive prefix compositions.
Jacobi evaluation is separately compared with factorization on all
128 numerators from 0 through 127 and 64 odd denominators from 1 through 127.
It includes the nontrivial content at `35 -> 5`, both quadratic phases of the
matched-residue control, and the exact non-telescoping and changing-symbol
controls. These checks support the exposed algebra and examples; the
universal identities have the proofs on the owning page.

Pd certification enumerates only up to a computed integer `H` satisfying
`(x+1)^3*27^H<32^H`. L825's infinite score bound then certifies every
later time, so an arbitrary lookahead is never substituted for pd.
Immediate successors of the deep controls have smaller pd depths;
the marked states are not whole-future minimum records. No claim about
eventual H1, a natural counterexample, or general reciprocity impossibility
is tested. Failure of a checked clause gives a nonzero exit, including
under `python -O`.
