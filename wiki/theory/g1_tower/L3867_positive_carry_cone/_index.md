---
name: theory/g1_tower/L3867_positive_carry_cone
desc: Exact signed carry lifts realize the positive congruence cone, whose gain saturates precisely at nonnegative rational sources.
tags: []
sources: []
id: L3867
statement: |
  For x in Z_2 and V>=1 let H_V(x) be the minimum of max(A,B)
  over positive integers A,B with Ax+B=0 modulo 2^V.
  If x=p/q>=0 is reduced with q>0 odd, then
  H_V(x)/2^V tends to 1/(p+q). For a positive integer u,
  H_V(u)=ceil(2^V/(u+1)) whenever 2^V>u(u+1).
  For every other x in Z_2, H_V(x)/2^V tends to zero.
  Thus unbounded V-log2 H_V on a cofinal subsequence is equivalent
  to x not being a nonnegative rational. For any complete identity
  q^P*u+C=2^K*v with q odd, K>=1, P>=0, u,v positive odd and C odd
  signed, put r=-C*q^(-P) modulo 2^K. Every positive cone pair A,B
  has the exact lift Au+B=lambda*(q^P*u+C)+mu*2^K with
  lambda=A/q^P and mu=(q^P*B-A*C)/(2^K*q^P); its coefficient
  denominators divide powers of q. After full primitive division by
  g=gcd(A,B), its scalar price is V=K-v2(g), M=max(A,B)/g.
  The maximum of V-log2 M over positive cone pairs equals
  K-log2 H_K(r). If Au+B=2^K*m, the complete complementary output
  (Au+B,2^K*v-Au-B,-2^K*v), when all coordinates are nonzero,
  has exactly the primitive coordinates of (m,v-m,-v).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3867_positive_carry_cone

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3867_positive_carry_cone/_proof|_proof]]: Positive lattice minima separate nonnegative rational sources, and exact signed identities retain every scalar and complementary-output price.

***

**Standing.** Author-recorded proof, tier 0. [_proof.md](_proof.md) proves
the cone asymptotic by elementary lattice geometry and gives both exact
signed lifts. No external irrationality result is assumed.

The scalar optimum does not bound the norm of the complementary output:
the full common binary factor disappears from that output. In particular a
fixed positive integer's optimal scalar gain tends to log2(u+1), regardless
of its prefix length. A growing gain on separate finite realizers is not an
infinite integer-orbit exclusion.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence/main.py --section cone`.
The checker reconstructs the complete deep and CRT carries, audits the exact
cone optimizer against all small odd residues, and checks both lifts and
their full scalar and output gcd prices. The asymptotic is proved in prose.

## Roadmap

The stated cone and lift theorem is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/_index|H1 supplier problem]]
still requires word-specific arithmetic to exclude nonnegative rational
realizers, or a favorable full cofactor consumer. Source support and global
ranks do not follow from this scalar lift.
