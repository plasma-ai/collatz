---
name: theory/g0_cycles/L1136_unit_offset_pair_supplier
desc: >-
  A positive rational word defeats all signed smooth weighted pairs and both literal-unit affine offsets. Published logarithm bounds are explicit premises; a positive four-sum survives.
tags: []
sources: []
id: L1136
statement: >-
  Every primitive accelerated word e of positive integers, other than (2),
  with D=2^A-3^K>0, A=sum(e), K=len(e), and states
  x_i=(sum_(j<K)3^(K-1-j)2^(e_i+...+e_(i+j-1)))/D, admits a nonzero
  expression of norm H(z)=|z||z|_2|z|_3 strictly below one among
  x_i, x_i+eta, x_i-epsilon*2^a*3^b*x_j, and
  x_i-epsilon*2^a*3^b*x_j+eta, where all phases including repetitions
  are allowed, a,b range over all integers, and epsilon,eta over {-1,1}.
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:09:18Z
---

# theory/g0_cycles/L1136_unit_offset_pair_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_calibration|_calibration]]: Source-qualified one- and two-block coverage of the literal-offset certificate family, with a complete exact finite remainder.

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_refutation|_refutation]]: The normalized bipartite reduction, every infinite weight tail, and the surviving positive four-sum on an exact five-swap word.

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_transport|_transport]]: Exact normalized-anchor forcing and the elementary classification of synchronous homogeneous unit-offset transport.

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/evidence/_index|evidence/]]: Recompute the complete bipartite all-weight counterexample, exact transport, positive four-sum and small-block calibration.

***

**Refuted, tier 0, conditional on published logarithm bounds.** The
five-swap word $Z$ specified in the [refutation](_refutation.md) has
$(K,A,m)=(306,485,110)$. Every nonzero expression in the statement has
norm at least one, for unrestricted integer exponents and both signs.
The argument normalizes all literal anchors and checks every
anchor/original comparison in both orientations. It does not substitute
anchor/anchor pairs or stop at a finite exponent window.

The same word has a positive four-sum certificate at phases
$(151,159,169,170)$ and modulus $41472$. Therefore this result refutes
the pair-or-affine supplier, while the pair-or-affine-or-four-sum
supplier and
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
remain open. The counterword is a positive rational cycle, not a
nontrivial positive integer cycle.

The [small-block argument](_calibration.md) proves this certificate
family covers every nontrivial one- and two-block word, with its
separate L328/Rhin qualification. The
[transport argument](_transport.md) retains the exact literal forcing
and classifies the synchronous homogeneous special case. Neither
supporting result supplies the missing arbitrary-word selection.

**Verification record.** Author-recorded argument and complete executable
remainders. All-weight absence imports the two published estimates
specified in
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation|L1057's source specialization]]:
Bugeaud–Laurent Theorem 3 and Matveev Corollary 2.3. Their proofs are not
reconstructed here. Finite transport identities and the surviving
four-sum use only exact arithmetic. No independent tier is asserted.

## Roadmap

The stated supplier is false. The remaining combined route must force
a positive four-sum under joint pair and unit-offset failure, or give
a different integer-preserving certificate. The retained word $Z$ is
a first test for any such proposal. The exact forcing cannot repair
the refuted conclusion merely by improving its bookkeeping.
