---
name: theory/g0_cycles/L1072_hankel_literal_half_fold
desc: "A constant-forcing Hankel system constructs literal half words; its determinant is a cycle-polynomial resultant, with an explicit conditional integrality test."
tags: []
sources: []
id: L1072
statement: |
  Let w be a positive exponent word of length 2t, total 2a, and
  D=2^a-3^t>0. Put E_0=0, E_(j+2t)=E_j+2a,
  h_j=E_(j+t)-E_j-a, G_j=2^E_j(1+2^h_j), and H_(k,q)=G_(k+q)
  for 0<=k,q<t. Let 0=V_0<...<V_t=a be integers. Every rational
  solution of H u=(2^V_k)_(k<t) gives weights pi_q=2^E_q u_q,
  pi_(q+t)=2^h_q pi_q and a literal rational cycle of the word
  v_k=V_(k+1)-V_k through
  z_k=sum_(q<2t) pi_q 2^(E_(q+k)-E_q-V_k) x_(q+k), where
  x_j=rho(sigma^j w)/(2^(2a)-3^(2t)). In particular z_0=rho(v)/D.
  For R_w(X)=sum_(j<2t)2^E_j X^(2t-1-j),
  |det H|=2^(-at) |Res(X^t-2^a,R_w)|.
  If the source values are positive integers and the odd parts of the
  weight denominators are coprime to D, the target is a positive odd
  integer cycle. If the source is nontrivial, so is the target; if the
  source presentation is primitive, its odd period strictly decreases.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1072_hankel_literal_half_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1072_hankel_literal_half_fold/_proof|_proof]]: A constant-forcing Hankel system constructs literal half words; its determinant is a cycle-polynomial resultant, with an explicit conditional integrality test. Argument and scope.

[[theory/g0_cycles/L1072_hankel_literal_half_fold/evidence/_index|evidence/]]: Exact evidence for L1072, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1072_hankel_literal_half_fold/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
