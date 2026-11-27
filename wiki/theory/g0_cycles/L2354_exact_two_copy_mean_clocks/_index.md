---
name: theory/g0_cycles/L2354_exact_two_copy_mean_clocks
desc: "Exact actual denominators, ternary valuations and the signed half-return root of two ordinary repeated rows."
tags: []
sources: []
id: L2354
statement: |
  In the two-copy source setting of L2350, also allowing positive odd
  forcing f with all ordinary inverse phases retained, put C=f(2^H-1)
  and d=den(W/C)>3. At a differing-column group cut j define
  U_j=(W_j^(0)-W_j^(1))/2^(A_j+1), V_j=(W_j^(0)+W_j^(1))/2.
  Then den(U_j/C)=den(V_j/C)=d; every common interior mean has the
  same denominator. With g=C/d, u_j=U_j/g and v_j=V_j/g,
  v3(u_j)=0 and v3(v_j)=N_(j-1). For the actual signed half-return
  root r_j=(W_j^(1)/g)/(W_j^(0)/g) modulo d,
  r_j=epsilon_j*3^n*2^(-b), r_j^2=-1 and
  u_j=-r_j*2^(-A_j)*v_j modulo d. Common columns preserve r_j and
  differing columns negate it. If X=2^b, Y=3^n and the half maps
  are (p_i*Y*W+C*R_i)/X with p_0*p_1=-1, then
  (X^2+Y^2)*(W_0^2+W_n^2)=C^2*(R_0^2+R_1^2).
  The signed skip-two recurrence and coordinate formulas are given in
  the proof. These identities assert no uniform exclusion of sources.
status: proved
tier: 0
depends_on: ["L2350"]
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2354_exact_two_copy_mean_clocks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2354_exact_two_copy_mean_clocks/_proof|_proof]]: Exact actual denominators, ternary valuations and the signed half-return root of two ordinary repeated rows. Exact argument and scope.

***

**Significance.** The normal mean event has the source's actual denominator,
not just a divisor of it. Its incoming ternary spacing is exact and its
root of minus one is supplied by the same half word.

**Dependency role.** [[theory/g0_cycles/L2350_two_copy_mean_exchange/_index|L2350 supplies the two physical rows, differing groups and exact binary spacing]].
The proof derives the denominator, ternary and root identities from those
relations, with forcing explicit.

## Roadmap

The identities are established at author standing. They constrain the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/_index|closed-source cancellation problem]], but do not close it.
[[theory/g0_cycles/L2358_three_group_ordinary_lift/_index|Three adjacent groups can satisfy these local data conditionally on a high seed event]].


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py`. [[ research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/_index|The evidence contract]] separates written infinite arguments from finite checks.
