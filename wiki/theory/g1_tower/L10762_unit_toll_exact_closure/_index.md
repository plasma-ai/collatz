---
name: theory/g1_tower/L10762_unit_toll_exact_closure
desc: |
  Exact integer closure, rotation, and composition for positive-exponent unit-toll words.
tags: []
sources: []
id: L10762
statement: |
  For an odd integer Q>=3, a toll sigma in {-1,1}, and a nonempty word K_0,...,K_(t-1) of t positive integers, define a_i=sum_{j<i}K_j for 0<=i<t, N=sum_{i<t}K_i, S=sum_{i<t}Q^(t-1-i)2^a_i and Delta=2^N-Q^t. There is a positive integer cycle with this word, 2^K_i m_(i+1)=Q m_i+sigma for 0<=i<t with m_t=m_0, if and only if sigma*Delta>0 and |Delta| divides S. Its banks are uniquely determined, all coprime to 2Q, and every displayed K_i is the exact 2-adic valuation. All rotations have the same gcd(S,Delta). For concatenated blocks A,B, with S_W and Delta_W the values of S and Delta for a word W, len(W) its number of letters and sum(W) the sum of its letters, S_AB=Q^len(B) S_A+2^sum(A) S_B and Delta_AB=2^sum(A) Delta_B+Q^len(B) Delta_A.
status: proved
tier: 0
lean: Collatz.L10762.claim
depends_on: []
created: 2026-10-28T21:43:06Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L10762_unit_toll_exact_closure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10762_unit_toll_exact_closure/_proof|_proof]]: Author proof of L10762, with integrality and control scope explicit.

***

## Statement

For an odd integer Q>=3, a toll sigma in {-1,1}, and a nonempty word K_0,...,K_(t-1) of t positive integers, define a_i=sum_{j<i}K_j for 0<=i<t, N=sum_{i<t}K_i, S=sum_{i<t}Q^(t-1-i)2^a_i and Delta=2^N-Q^t. There is a positive integer cycle with this word, 2^K_i m_(i+1)=Q m_i+sigma for 0<=i<t with m_t=m_0, if and only if sigma*Delta>0 and |Delta| divides S. Its banks are uniquely determined, all coprime to 2Q, and every displayed K_i is the exact 2-adic valuation. All rotations have the same gcd(S,Delta). For concatenated blocks A,B, with S_W and Delta_W the values of S and Delta for a word W, len(W) its number of letters and sum(W) the sum of its letters, S_AB=Q^len(B) S_A+2^sum(A) S_B and Delta_AB=2^sum(A) Delta_B+Q^len(B) Delta_A.

This is the closure interface for the periodic constructions. It keeps integer divisibility, positivity, and exact valuations in the same statement.

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. The declaration named in the `lean:` field, `Collatz.L10762.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
