---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/prefix
title: Prefix lifts and complete integral image evidence
desc: Exact replay retains unchanged finite sources, full normal forms, complete affine anchor indices and selected positive evaluation images.
created: 2026-10-29T05:03:34Z
updated: 2026-10-29T05:03:42Z
---

# Prefix lifts and complete integral image evidence

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/prefix/main.py|main.py]]: ...

***

This is finite author evidence for the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/prefix_preserving_lifts|prescribed-prefix construction]]
and the signed-image repair in
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_selection_limits|normal-order selection limits]].
It gives no cofinal price, minimum norm or infinite ordinary-integer
realizer. The general anchor-cost obstruction and its cubic repair have
explicit algebraic proofs on the construction page.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/prefix/main.py
```

The default replays the full domain, with no quick mode. Dependencies
are the repository Python environment and `python-flint`. Integer and
`Fraction` arithmetic carry every obligation; failed predicates give
a nonzero exit under optimization. A unimodular Hermite transformation
reconstructs each complete integral kernel and its image gcd. No LLL
search or floating optimization is needed. Expected runtime is under a
minute on one core, within a 4 GiB ceiling. Disposable summaries go to
the parent evidence folder's ignored `output/prefix.json`.

The exact input [assets/witnesses.json](assets/witnesses.json) contains
fourteen affine records, six complete-image records, and two finite
literal sources. The candidate vectors were obtained by integral lattice
reduction and exact norm descent; replay verifies them directly without
requiring the discovery basis. Saved prices or success messages are not
accepted in place of the vectors.

- The unit source realizes twenty blocks $(1,4+i+t_i)$, $1\leq i\leq20$,
  with $t_i$ the parity of the binary digit sum. The primitive source
  realizes twenty blocks $(2\cdot3^{\lfloor\log_3(i+1)\rfloor},(i+5)^2)$,
  $0\leq i<20$. The retained initial exits are positive even integers
  with companion divisible by $3^4$ and $3^{16}$, respectively.
  Every parity, maximal odd-run exit and original-source identity is
  reconstructed at every time. All records of a given family use that
  same source.
- Linear and cubic anchors are checked at $(n,T)=(32,12)$ for both
  literal sources and the three controls, and at $(48,19)$ for the
  unit source. Linear cutoff repairs for the primitive source use
  $(32,11)$ and $(48,19)$. The complete anchor index, prescribed low
  prefix, all normal contact equations, source evaluation, relative
  correction and unweighted norm are checked. The primitive linear
  $(32,12)$ box has index zero, certifying rational infeasibility.
- The full degree-four source-image gcd is reconstructed at order
  $32$ for all five families and at order $48$ for the unit family.
  Four retained forms have nonnegative alternating evaluated
  coefficients, with nonzero normalized character modulo three.
  Their norms are $23,261$ for the unit orders, $1$ for the primitive
  order and $898$ for the positive nonliteral control. The native and
  negative rational controls have zero complete source image.
- The positive nonliteral control starts with dyadic value $-3$ and
  recursively chooses digit $1$ or $2$ to keep its next remainder
  integral. The rational controls are $F=1/(1-2z),C=3$ and
  $F=1/(1-2z^2),C=-9$. Each control's full retained dyadic prefix is
  checked, and its displayed affine lifts remain captured.

Indices are never replaced by rational saturation. The anchor index
and the source-evaluation image gcd are computed separately. The
finite forms do not assert the joint cofinal bound needed by the
construction; small leading exponents at a finite order do not remove
the unchanged source constant.
