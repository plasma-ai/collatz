---
name: theory/g1_tower/L3819_two_endpoint_source_integrality/_proof
desc: "Two-endpoint defect elimination retains a rational source lattice whose ordinary-integer sublattice has the residual gcd as its index."
tags: []
sources: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T21:51:00Z
---

# theory/g1_tower/L3819_two_endpoint_source_integrality/_proof

***

## Exact elimination

All notation is as in the statement; Q_i is odd and prime to three, hence
nonzero. Multiplying the defect definition by 2^N_i gives

    2^N_i Delta_i=r_i B_i-M Q_i.

The identity r_j Q_k-3^T r_k Q_j=2^N_j Lambda then gives

    B_j Lambda-Q_j r_k B=Q_k Delta_j-2^L Q_j Delta_k.   (TE)

This binary divisibility is automatic. It does not eliminate the separate
condition that the common source be an ordinary integer.

## Solution lattice and integrality

Since Q_k is odd, gcd(Q_k,2^L Q_j)=g. The primitive homogeneous direction
of the integer solution line of (TE) is
(-2^L Q_j/g,-Q_k/g). Thus every integral pair has the displayed form with
one t in Z. Substitution into the source equations yields

    M'=M+(2^N_k/g)t,
    m'_j=m_j+(3^S_j 2^L/g)t,
    m'_k=m_k+(3^S_k/g)t.                              (1)

As g is odd, M' is integral exactly when g divides t. That condition makes
the banks in (1) integral too. Alternatively, for any endpoint, integral
M' and Delta'_i imply

    r_i(3^S_i M'+B_i)=2^N_i(Delta'_i+b_i M');

the odd r_i can be cancelled for binary divisibility, so the bank is integral.
No positivity assertion is needed for this lattice identity; positivity is
an additional restriction on allowed t for an orbit application.

For several endpoints the rational increment x of the source must satisfy
Q_i x/2^N_i in Z for every i. The intersection of these rational lattices is
(2^N_max/G)Z, where G is the gcd of the odd abs(Q_i). Indeed, after writing
x=2^N_max y, the conditions have odd parts Q_i y integral, whose intersection
is (1/G)Z; the maximal endpoint also enforces the stated binary power.
This is a gcd across endpoints, not a product of discounts. The same binary
identity shows g divides Lambda for each pair.

## Positive rational control

The actual shortcut word 110110 from x_0=507 has normalized banks
(M,m_j,m_k)=(127,143,161), N_j=L=3, S_j=T=2, B_j=B=1.
Take (r_j,b_j)=(1,2), (r_k,b_k)=(1,4). Then

    (Q_j,Q_k,g,Lambda)=(7,175,7,14),
    (Delta_j,Delta_k)=(-111,-347).

At t=6, (1) gives the positive rational banks
(1273/7,1433/7,1613/7) and integral defects (-159,-497). All numerators
and denominators are prime to six. The four signed terms of TE are
14,-7,27825,-27832: they sum to zero and no proper nonempty subsum does.
Thus nondegeneracy and positivity of the reconstructed banks do not restore
ordinary-source integrality. This rational control is not a counterexample
to the positive-integer target.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/endpoint_elimination|fully charged endpoint account]] also gives an actual-word example in which
the whole intervening toll divides the primitive TE gcd. Its expensive
centers preclude a cheapness conclusion. Neither example supplies a
cofinal joint-center construction.

**Verification record.** Author-recorded, tier 0. The finite evidence
replays the original word and checks the exact solution lattice and every
proper subsum of this displayed relation. The general proof is the algebra
above, not the finite enumeration.
