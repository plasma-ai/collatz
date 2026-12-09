---
name: theory/g1_tower/L11049_degree_one_head_faces
desc: "Removing the paired Gaussian factor gives a degree-one complete-head determinant with a negative real root at every order and exact binary and ternary faces."
tags: []
sources: []
id: L11049
statement: |
  Use L11045 and H_k(X)=27X+35+c sum_(j<2k)f_j. For every integer N>=1,
  a>=1, D_(N,a)(X)=det(H_(a+i+j)(X))=A X+B has degree exactly one
  and a strictly negative real root. Put nu(k)=11+20k^2+67k+epsilon_k,
  b(k)=16k^2+37k, t=(N-1)nu(a+N-2), interpreted as zero at N=1,
  and s=sum_(i=0..N-1)b(a+2i). Then v2(A)=v2(B)=t,
  v2(D_(N,a)(xi))=N nu(a+N-1), v3(B)=-s,
  and v3(A)=3-s+b(a). The integers (Ahat,Bhat)=3^s(A,B)/2^t
  have gcd C coprime to6. The signed primitive quotient J has positive
  coefficients, v2(J(xi))=N nu(a+N-1)-(N-1)nu(a+N-2),
  v3(J(0))=0, and v3(leading coefficient J)=b(a)+3.
status: proved
tier: 0
depends_on: ["L11045"]
created: 2026-10-28T23:02:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11049_degree_one_head_faces

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11049_degree_one_head_faces/_proof|_proof]]: Complete author proof at the exact stated scope.

***

**Standing.** Author-recorded, tier 0. The complete
[[theory/g1_tower/L11049_degree_one_head_faces/_proof|proof]] has no independent whole-statement review or formal warrant.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|complete-source construction sketch]]
uses only the stated scope. The cofinal gain and arbitrary-H1 acquisition
problems remain open; no weaker-keystone classification is asserted.

**Integrality and controls.** The eventual integer consumer requires one
positive ordinary source, a nonzero value, the actual degree, full content
and full coefficient norm. A two-adic word or changing finite realizers do
not supply that source. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite tests and controls]]
retain the source-seven zero and signed/quinary cycle checks at their scopes.

**How to verify.** Read the written proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|portable evidence scope]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/main.py
```

Finite replay does not prove an all-order statement. The proposition above
is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|source-value,
content and original-height requirements]] remain open.

## Roadmap

The stated degree-one complete-head root and binary/ternary face identities are closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-value, content, and original-height obligations in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|the specialization-gap note]] remains open.
