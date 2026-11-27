---
name: theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction
desc: >-
  L1132: the complete three-block parity family at (N,K)=(16,10)
  simultaneously defeats the Fourier magnitude and centered collision
  sufficient criteria for excluding integral cycles.
tags: []
sources: []
id: L1132
statement: >-
  Let F be the set of primitive binary words of length N=16 with K=10
  ones and exactly three cyclic transitions from 1 to 0. Put D=2^16-3^10=6487.
  For a word with one positions d_0<...<d_9, put
  rho(w)=sum_{j=0}^9 3^(9-j)2^(d_j), and let h(r) count the words in F
  with rho(w)=r modulo D. Define M=|F|, E2=sum_r h(r)^2,
  E4=sum_s (sum_r h(r)h(s-r))^2, and
  U=D^(-1)sum_{t=0}^{D-1}|sum_r h(r)exp(2*pi*i*t*r/D)|.
  Then M=1920, E2=2496, E4=2109190712, U>16, and
  E2-M=576>16*15. Thus neither U<N nor E2-M<N(N-1) holds for this
  rotation-invariant family.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T14:25:16Z
updated: 2026-10-24T14:33:27Z
---

# theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_proof|_proof]]: Rotation gives two sufficient exclusion criteria. Exact second and fourth Fourier moments certify their simultaneous failure on all three-block words with sixteen positions and ten ones.

[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence/_index|evidence/]]: Complete integer enumeration of the three-block counterexample, four complementary test families, literal affine cycle controls, and rational parity controls for the rotation-counting argument.

***

**Significance.** For a rotation-invariant family of primitive words of
length $N$, an integral cycle contributes at least $N$ words to the zero
residue. Both inequalities in the statement are sufficient to exclude
such a cycle. This exact family defeats both at once, even after partitioning
words by their number of odd/even blocks. Therefore their union over complete
families of a fixed block count does not supply a uniform proof of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

**Proof and evidence.** The [proof](_proof.md) derives the sufficient
criteria and an integer-moment lower bound for $U$. The
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence/_index|complete exact enumeration]]
reconstructs the specified finite family and certifies the strict comparison
without floating-point Fourier evaluations. There are no external theorem
premises or saved discovery files.

**Standing.** Author-recorded finite proof, tier 0. No independent
examination or formal proof is claimed. The computation proves the stated
finite counterexample; it does not establish an infinite exclusion theorem.

**Scope.** The result refutes this particular union of two sufficient
criteria. It does not refute L526, the known small-block exclusions, their
union restricted to two blocks, a finer partition, or a different estimate
using Fourier phases. The
[[research/g0_cycles/rotation_fourier_counting/_index|rotation-counting argument]]
retains the successful calibration cases, complementary two-block tests,
the single-necklace equivalence to integer closure, and the exact remaining
uniformity gap.

## Roadmap

The finite claim is complete at author standing. A further cycle argument
would need a specified partition or estimate whose strict bound is proved
without presupposing that each necklace is nonintegral. No such construction
is supplied here.
