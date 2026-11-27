---
name: theory/g1_tower/L3317_growing_gaussian_cancellation/evidence
desc: |
  Exact polynomial products, full prices, dyadic orders, perturbation
  countertests and cyclic controls for growing Gaussian cancellation.
tags: []
sources: []
created: 2026-10-28T02:11:00Z
updated: 2026-10-28T02:22:23Z
---

# theory/g1_tower/L3317_growing_gaussian_cancellation/evidence

[[theory/g1_tower/L3317_growing_gaussian_cancellation/_index|..]]

[[theory/g1_tower/L3317_growing_gaussian_cancellation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`.
It reconstructs every input. No cached result or quick mode is used.
Runtime is a few seconds; integer polynomials use python-flint.

The finite Gaussian checks use j=4,8,16,32,64,96 with
(a,b,g)=(1,6,1), plus (j,a,b,g)=(16,2,0,1), (24,1,6,3),
and (32,3,2,2). They form the complete product B Phi through a
stated finite horizon, verify all canceled coefficients and the
first surviving coefficient, compute the full original graph price,
and check strict paid savings with integers. The infinite tail order
and limiting saving come from the proof, not this finite horizon.

The perturbation countertests use eta_i equal to the parity of the
binary digit sum of i. Direct Gaussian substitution is tested at
j=8,16,32. A separate fraction-free determinant implementation
constructs consecutive-difference approximants and removes their
entire integral polynomial gcd. It checks both exact quadratic and
perturbed support at (j,r)=(8,4),(12,6),(16,8). The larger perturbed
instances have negative paid margins, including their actual evaluated
odd content. These are finite construction failures.

The exact coefficients in `assets/perturbed_row.json` give a different
integral source row at D187,L264, with the same Thue perturbation and
shift-six original prefix. The verifier reconstructs its full formal
contact, bounds its infinite tail term by term, checks both evaluations
positive and checks a raw saving greater than 31 bits. This row was
obtained by reduction of the complete integral source; its witness
verification requires no lattice reduction. It demonstrates that the
negative determinant margin at that cut is a construction-specific
failure, not a loss theorem for the whole source.

The seed-seven rational pair, the minus-cycle and the multiplier-five
cycle retain their exact roots. All acceptance predicates use integer
or rational arithmetic; logarithms only display diagnostic margins.
Passing the program is finite evidence, not independent verification
of L3317 or a cofinal estimate for a perturbed source.
