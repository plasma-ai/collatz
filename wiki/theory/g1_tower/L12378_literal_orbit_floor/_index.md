---
name: theory/g1_tower/L12378_literal_orbit_floor
desc: Integral orbit floors and diagonal zero-row bounds for literal contacts.
tags: []
sources: []
id: L12378
statement: |
  Let x0 be a positive integer and let x'_k,E'_k be its shortcut state
  and accumulated even count just after k odd steps, before the next
  complete even block of length r_k. Set u_k=2^E'_k(x'_k+1),
  c_k=2^E'_k(2^r_k-1), F=sum c_k z^k, C=x0+1, w=2/3.
  For integers 0<=n<=N and integral Q=sum_(i=0..n)q_i z^i,
  R=[QF]_<n, put psi_m=sum_i q_i u_(m-i) for m>=n.
  Then 3^n(CQ(w)+R(w))=2^n psi_n, and contact QF-R=0 modulo z^N
  is equivalent to 2psi_(m+1)=3psi_m for n<=m<N. If psi_n is nonzero,
  v2(psi_n)>=N-n+E'_(N-n) and sum_i |q_i|u_(n-i)>=|psi_n|>=2^v2(psi_n).
  If the positive odd states of the relevant prefix are distinct and
  c_a through c_(a+ell-1) are zero, then with theta=log2(3/2)
  and c0=log2(8x0/3), ell<=theta*a-E'_a+c0+log2(a+1)/6.
  For n>=1 an identically zero contact row with n<=m<=2n-1 therefore
  requires (1-theta)n<=c0-1-theta+log2(n)/6. For fixed x0, no such
  row occurs at sufficiently large n on distinct-state prefixes.
status: proved
tier: 0
depends_on: [L12372]
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:25:42Z
---

# theory/g1_tower/L12378_literal_orbit_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12378_literal_orbit_floor/_proof|_proof]]: Integral orbit floors and diagonal zero-row bounds for literal contacts.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
and the declared finite evidence support only the stated scope. No
independent review, cofinal acquisition, or whole-L527 result is claimed.

**How to verify.** Read the proof and
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the exact evidence coverage]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py` from the repository root.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries|The complete-boundary analysis]]
explains its use and limits in the selected correction problem.

## Roadmap

The orbit identities and diagonal zero-row bound are proved. Pricing selected primitive images on cofinal H1 cuts remains open.
