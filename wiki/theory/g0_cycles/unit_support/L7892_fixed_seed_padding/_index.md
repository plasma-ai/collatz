---
name: theory/g0_cycles/unit_support/L7892_fixed_seed_padding
desc: |
  Distributed fixed-row insertion gives strict rational descent and exact defect, one-cut and sparse-budget integrality conditions.
tags: []
sources: []
id: L7892
statement: |
  Let n_i>1 be an ordinary positive odd unit-3 cycle with k states, exponents
  a_i, A=sum a_i and maximum N. Insert b_i>=0 copies of exponent 2 after
  row i, B=sum b_i>0. The padded word has conductor
  D_B=2^(A+2B)-3^(k+B)>0. Its positive rational normalization has maximum
  strictly below N. At original phases its differences delta_i=n_i-x_i
  are positive and satisfy
  2^(a_i+2b_i)delta_(i+1)-3^(b_i+1)delta_i
  =2^a_i(4^b_i-3^b_i)(n_(i+1)-1).
  It is integral exactly when D_B divides its word numerator C_b, equivalently
  when all these uniquely determined defects are even integers. Such an
  integral output is nontrivial and necessarily 13B<k.
  With one inserted 2 after the full period based at n, put
  D=2^A-3^k and D_1=4*2^A-3^(k+1); the initial state is
  1+3D(n-1)/D_1 and is integral exactly when D_1 divides n-1.
  More generally, if n-1<2^A, no cyclic word containing both the full-period
  block at n and the fixed-row block, in any positive multiplicities and
  order, has an integral normalization. No integral padding pattern is
  asserted to exist.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7892_fixed_seed_padding

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7892_fixed_seed_padding/_proof|_proof]]: Distributed fixed-row insertion gives strict rational descent and exact defect, one-cut and sparse-budget integrality conditions.

[[theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/_index|evidence/]]: Exact padding defects, ordinary controls, first-descent and word-count checks, coupled residues and scaled-offset witnesses.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.



**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The proposition is complete at author standing. Its scope and the remaining source-conditioned integrality problem are developed in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the fixed-seed analysis]].
