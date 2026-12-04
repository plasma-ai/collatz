---
name: theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs
desc: "Independent row-gcd images and entries in {1,2,4} do not control endpoint-lift cost: a summation cascade has exact minimum norm 2*3^d."
tags: []
sources: []
id: L11011
statement: |
  For integers d>=1 and n>=d+2, write S=sum_{j=0}^{n-1}x_j.
  Let the d+1 window rows be 2S and
  2S+2 sum_{j=0}^{i}x_j-x_{i+1} for 0<=i<d, and let the endpoint
  row be 2S+2x_0. All matrix entries lie in {1,2,4}. The joint
  integer image is the product of its row-gcd lattices. Nevertheless
  the least l1 norm of an integer vector cancelling the window and
  having endpoint two is exactly 2*3^d; this is also the least norm
  when the endpoint is required only to be a 3-adic unit. No such
  vector has all coefficients in {-1,0,1}. This matrix is not asserted
  to be a twisted phase matrix.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_proof|_proof]]: Proof retaining the exact word, hypotheses and remaining consumers.

***

For integers d>=1 and n>=d+2, write S=sum_{j=0}^{n-1}x_j.
Let the d+1 window rows be 2S and
2S+2 sum_{j=0}^{i}x_j-x_{i+1} for 0<=i<d, and let the endpoint
row be 2S+2x_0. All matrix entries lie in {1,2,4}. The joint
integer image is the product of its row-gcd lattices. Nevertheless
the least l1 norm of an integer vector cancelling the window and
having endpoint two is exactly 2*3^d; this is also the least norm
when the endpoint is required only to be a 3-adic unit. No such
vector has all coefficients in {-1,0,1}. This matrix is not asserted
to be a twisted phase matrix.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel proof is claimed. Any analytic source qualification in the proof
remains part of this warrant.

**Significance:** Independent row-gcd images and entries in {1,2,4} do not control endpoint-lift cost: a summation cascade has exact minimum norm 2*3^d.

The argument is elementary and self-contained. It tests an insufficient
replacement for the cost step after
[[theory/models_computation/ordered_phase_cover/L11010_exact_window_images/_index|the exact band image theorem]],
not that theorem's correlated phase matrices.

The [proof](_proof.md) gives the complete argument and its limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact evidence]] reconstructs the
complete words, native controls and retained filters. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains uniform
coefficient cost, smaller periods, arbitrary heights, noncoprime inputs
and an ordinary unit-cycle descent as open obligations.
