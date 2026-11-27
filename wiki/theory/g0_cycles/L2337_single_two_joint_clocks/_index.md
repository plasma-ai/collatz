---
name: theory/g0_cycles/L2337_single_two_joint_clocks
desc: "Exact head and terminal clocks for single-two excursions, with uniform small-gap strips and an obstruction to high-return induction."
tags: []
sources: []
id: L2337
statement: |
  For the signed map z -> (3z-(2^H-1))/2^alpha, an exact high crossing
  word 1^(J-1),2,1^k,ell, with J>=1, k>=0, ell>H, and odd seed
  0<3v<2^H-1, is equivalently parametrized by L=H-J>0 and odd b
  satisfying 0<3b<=2^L-1. Put v=2^J*b-1, a=2^L-b,
  Q=a*3^J+2^H-1, eta=v2(Q), X=Q/2^eta, and
  V=3^(eta-1)*X-(2^H-1). Require eta>=2, V>0, and theta=v2(V)>=H.
  Then k=eta-2, ell=theta+1, and the output magnitude is s=V/2^theta.
  Every such event with L<=3 has s<=v. For fixed (L,b), a high event
  with J>=3, H>=6, eta>=4 has both neighboring head clocks at J-2
  and J+2 equal to 3; both neighboring terminal clocks are below their
  respective heights, as given by the exact formulas in the proof.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:03:59Z
---

# theory/g0_cycles/L2337_single_two_joint_clocks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2337_single_two_joint_clocks/_proof|_proof]]: A forced ones tail yields two exact valuations; neighboring head renewals lose the high-terminal hypothesis.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the endpoint and parity conditions. This is not an eligible-output bound
for arbitrary words. The two neighboring events have different heights;
they are not successive phases of one ordinary source.

The failure of high-to-high induction is useful to
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/cone|the single-two cone argument]],
which retains the exact ternary interval and the scalar-clock counterexamples.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence/main.py`.
It replays the exact witness, small-gap bases, and finite algebra checks.
The universal conclusions rely on the written proof, not the test range.

## Roadmap

The clock identities and stated strips are proved. Excluding isolated high
outputs uniformly for unbounded $L$ remains part of
[[theory/g0_cycles/L2332_seed_return_comparison/_index|the open seed-return comparison]].
