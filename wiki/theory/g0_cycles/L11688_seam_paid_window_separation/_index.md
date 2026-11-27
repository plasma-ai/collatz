---
name: theory/g0_cycles/L11688_seam_paid_window_separation
desc: "Equal two-sided windows force integer spacing; cyclic factor bounds pay the endpoint seam."
tags: []
sources: []
id: L11688
statement: |
  Let a primitive length-K cycle of odd integers satisfy 2^a_i x_(i+1)=m x_i+c with m>=3 odd, c odd
  and positive clocks. Set A=sum_i a_i and P_i=sum_(j<i) a_j. Distinct phases with q matching future
  clocks of total f and p matching past clocks satisfy 2^(f+1)m^p dividing their nonzero difference.
  For a positive ordinary 3x+1 cycle put theta=log2(3), Lambda=A log 2-K log 3, Delta=range_(0<=i<K)(i
  theta-P_i), Omega=Delta+Lambda/log 2, and L=ceil((log2(K/(3 Lambda))+2 Omega-1)/theta). Its maximum
  is strictly below 2^Omega K/(3 Lambda), every cyclic factor of length at most K has height range including both endpoints at most Omega, and if 1<=L<=K its K length-L factors are distinct.
status: proved
tier: 0
depends_on: ["L11687"]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T10:51:18Z
---

# theory/g0_cycles/L11688_seam_paid_window_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11688_seam_paid_window_separation/_proof|_proof]]: Equal two-sided windows force integer spacing; cyclic factor bounds pay the endpoint seam.

***

**Statement.** Let a primitive length-K cycle of odd integers satisfy 2^a_i x_(i+1)=m x_i+c with m>=3 odd, c odd and positive clocks. Set A=sum_i a_i and P_i=sum_(j<i) a_j. Distinct phases with q matching future clocks of total f and p matching past clocks satisfy 2^(f+1)m^p dividing their nonzero difference. For a positive ordinary 3x+1 cycle put theta=log2(3), Lambda=A log 2-K log 3, Delta=range_(0<=i<K)(i theta-P_i), Omega=Delta+Lambda/log 2, and L=ceil((log2(K/(3 Lambda))+2 Omega-1)/theta). Its maximum is strictly below 2^Omega K/(3 Lambda), every cyclic factor of length at most K has height range including both endpoints at most Omega, and if 1<=L<=K its K length-L factors are distinct.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) states the full argument and its scope.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|evidence account]] specifies the finite domains, exact arithmetic, dependencies and runtime. Computation does not establish the open ordinary-source supplier.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/g0_cycles/nonaffine_words/source_selection/_index|whole-source sketch]] retains the strict ordinary-source selection and literal-descent gaps.

**Dependency roles.** [[theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_index|L11687 supplies the positive cycle height estimate]], whose cyclic seam is paid explicitly here.
