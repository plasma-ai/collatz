---
name: theory/g1_tower/L11747_expensive_contact_escape
desc: A sparse full-contact countermodel has R-1 cheap vectors and balanced minimum grades but every evaluated escape costs order kT.
tags: []
sources: []
id: L11747
statement: |
  Let n>=3, T=2n-1, 1<=e<n-1, h=n+e, and let 0<A<B be coprime
   integers. Put D=BX-A, G=D(1-X^n), U=(1+X^n,D),
   V=(X^(n-1),D X^(n-1)), H=B^n+A^n, J=A^(n-1)B and W=(HV-JU)/D.
   Then W is integral and primitive, det(U,V)=D X^T,
   det(U,W)=H X^T, and U,W form a reduced basis of the full rational
   contact module with grades n,n. The 2e+1 pairs X^i U (0<=i<=e)
   and X^i V (0<=i<e) are independent grade-h integer contacts, each
   of l1 norm at most A+B+2, with common residual gcd D and specialized
   rank one at w=A/B. Every integral grade-h contact pair (Q,R) with
   R(w)!=0 satisfies ||Q||_1>=B^(T-h+1)/(2(A+B)).
   For T=4^k-1, h=(T-1)/2+2k+21 and the prescribed a=3 or a=5
   clocks, these are R_k-1 cheap vectors of log norm O(k), while every
   transverse pair has log norm Omega(kT) and the mean log pair covolume
   is O(T). This source is not a trace-sign source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11747_expensive_contact_escape

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11747_expensive_contact_escape/_proof|_proof]]: A sparse full-contact countermodel has R-1 cheap vectors and balanced minimum grades but every evaluated escape costs order kT.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the stated scope. No independent examination is claimed.

**How to verify.** Read the [proof](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

Any repair of [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|the trace short space]] must use source structure absent from this control. Large scalar relation height alone is not a lower bound for a different reduced output; the universal bound here uses the special sparse source.
