---
name: theory/g0_cycles/L2578_constant_odd_mass_fold
desc: "Constant odd mass makes a proportional multi-phase fold literal and transfers conductor under an exact coprimality condition."
tags: []
sources: []
id: L2578
statement: |
  Let b be a positive odd integer and let x_i be one positive rational cycle
  satisfying 2^e_i x_(i+1)=3x_i+b for a cyclic positive exponent word of
  counts K=nt,A=na, n>1. Extend the prefix sum S by S(i+K)=S(i)+A. Put
  h_(i,j)=S(i+jt)-S(i)-ja, q_i=sum_(0<=j<n)2^h_(i,j), and
  z_i=sum_j 2^h_(i,j)x_(i+jt)/q_i. Write q_i=Q_i 2^r_i with Q_i positive
  odd and r_i an integer.
  These prescribed z_i form a literal t-step positive exponent return if
  and only if Q_i is constant in i. In that case its exponents are
  v_i=e_i+r_(i+1)-r_i>=1, their sum is a, and its reduced conductor divides
  gcd(abs(2^a-3^t), Q Q_source). If gcd(Q,2^a-3^t)=1, an ordinary source
  gives an ordinary target. For a nontrivial positive ordinary unit source
  with primitive odd period K, this target is nontrivial and has smaller
  original primitive odd period. No source-coverage assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# theory/g0_cycles/L2578_constant_odd_mass_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2578_constant_odd_mass_fold/_proof|_proof]]: Weighted source rows, common odd mass, literal closure and all-prime conductor transfer.

***

**Standing.** Author-recorded, tier 0. The result is a conditional
literal construction; there is no independent verification or ordinary-source
existence conclusion.

The [proof](_proof.md) derives every row and the seam from one actual source.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/proportional_folds|examples and failed normalizer repair]]
include a three-strand fold with changing height shape. The two-strand
constant-magnitude construction L1071 is context, not an additional premise.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/_index|whole-target sketch]] explains the unresolved selection step.

**Verification.** From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/evidence/_index|evidence index]] gives the finite domains and
dependencies. Finite checks supplement the proof and do not raise its tier.

## Roadmap

The stated conditional theorem has no open clause. It remains unknown whether
a least hypothetical ordinary unit source supplies the required normalization,
or an alternative signed construction with admissible denominator.
