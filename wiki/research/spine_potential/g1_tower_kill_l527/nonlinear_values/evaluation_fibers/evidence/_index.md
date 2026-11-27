---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence
title: Exact evidence for image fibers and weighted saturation
desc: |
  Reconstruct full kernels and image lattices, all 156 block operations,
  all 48 shallow fillers, finite Smith jets, triangular auxiliaries and
  signed cyclic controls with exact arithmetic and no search-cache premise.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:03:44Z
---

# Exact evidence for image fibers and weighted saturation

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/main.py
```

The default invocation is the full declared check. The optional --quick
omits the 156-operation walk and 48 shallow-filler endpoints; it does not
verify those tables. The default runtime is several minutes. Dependencies
are Python, the repository Checker, and python-flint, using one thread.
It uses no network, library PDF, local archive or disposable search output.
Every theorem-bearing calculation uses integer or rational arithmetic;
logarithms only display the resulting bounds.

The fixtures retain exact matrices, Smith exponents, image witnesses and
parameters. The checker reconstructs them from the displayed word rules.
It verifies the full integer kernels using unimodular HNF transformations,
checks kernel saturation, compares propagated images with fresh endpoints,
finds global cone minima by exact counting, and retains every odd factor
and dyadic content. It rejects a changed image coefficient. The weighted
checks rebuild the complete congruence modules and finite Smith jets; 72
small rectangular matrices compare the dyadic algorithm with integer Smith
form. The Gaussian checks reconstruct all polynomials and certify omitted
tails before their modular evaluations. The signed cyclic controls retain
one bank at all four tested precisions. Checks also run under Python -O.

The full domains are six exact-window images; three one-equation updates;
two simultaneous block updates; the 156 degree/window operations over
blocks 5 through 7; all 16 and 32 shallow-cell choices at blocks 5 and 6;
three weighted images and five precision-scan cases; three complete
finite-jet certificates and their next levels; fourteen triangular
auxiliaries with p=3,5 and k=1,2,3,4,6,10,20; five signed cyclic banks;
and every residue modulo every integer from 1 through 99 for the cone
algorithm. The integers in the fixtures are mathematical expected objects,
not a cached pass transcript.

Three original-integer prefix images and six retained root-free witnesses
are also checked. The prefix ends at the first visit of 670617279 to 1;
the tail in this finite image control is the shallow-burst word. It is
distinct from the triangular tail used in the value theorem.

The infinite conclusions belong to the proofs of
[[theory/g1_tower/L3483_evaluation_fiber_quotient/_index|L3483's exact fiber and cone identities]],
[[theory/g1_tower/L3484_triangular_tail_value/_index|L3484's triangular-tail exclusion]],
and
[[theory/g1_tower/L3485_weighted_window_saturation/_index|L3485's conditional finite-jet saturation]].
The finite tables imply no asymptotic estimate, positive integer realization
of a formal H1 word, or resolution of L527.
