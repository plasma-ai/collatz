---
name: theory/g0_cycles/L12544_binary_normalized_carry_reconstruction
desc: "An actual ordinary binary source gives normalized block identities and a strict literal target conditional on one periodic integer carry."
tags: []
sources: []
id: L12544
statement: |
  Let e be the primitive binary exponent word of an actual positive
  ordinary 3x+1 cycle wholly above one, with length K and total A.
  Cut at each exponent-one row; let x_j be its state and t_j the
  number of following twos. The quantities
  u_j=((x_j-1)/2)/3^t_(j-1) are positive odd integers prime to three,
  and 2^(2t_j+1)u_(j+1)=3^(t_(j-1)+1)u_j+1. Their block counts
  total K,A. They can be partitioned into consecutive groups with
  counts (R_j,A_j), A_j>=R_j, and identities
  2^A_j u_(j+1)=3^R_j u_j+chi_j, where the u now denote group
  endpoints and chi_j is a positive odd integer. In each group
  choose any positive exponent word v_j of these counts with at
  most one exponent above one. The concatenated v has K,A and
  fewer high letters than e. Full ordinary admission
  (2^A-3^K)|rho(v) is equivalent to a periodic integer solution of
  2^A_j eta_(j+1)-3^R_j eta_j=rho(v_j)-chi_j.
  If such a solution exists, v is a positive ordinary literal cycle
  wholly above one and has smaller primitive lexicographic rank
  (A-K, number of high letters) than e. No assertion that any such
  choice is admitted, or that a nonbinary source is covered, is made.
status: proved
tier: 0
depends_on: [L10824]
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:20:02Z
---

# theory/g0_cycles/L12544_binary_normalized_carry_reconstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12544_binary_normalized_carry_reconstruction/_proof|_proof]]: Complete source-paid block normalization, finite coalescing and ordinary literal-carry reconstruction.

***

**Standing.** Author-recorded conditional construction, tier 0. No
independent review or strictly weaker keystone classification is asserted.

The [_proof.md](_proof.md) gives the complete proof through the retained
source-block argument. **Dependency role.**
[[theory/g0_cycles/L10824_joint_integer_near_return_window/_index|L10824]]
supplies the exact-prefix divisibility argument used to recover every
literal row from integral block endpoints.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries|binary carry argument]]
retains the complete first tests and the ordinary admission gap. Native
forcing alone cannot supply it: all high-letter positions fail on the
specified c=14303 grouped source.

**How to verify.** Read the proof and run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py
```

## Roadmap

The coordinate and conditional reconstruction theorem is complete at
author standing. Selecting high-letter positions with an integral
periodic carry remains open. This does not cover nonbinary sources.
