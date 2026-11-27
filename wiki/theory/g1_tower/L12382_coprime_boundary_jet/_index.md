---
name: theory/g1_tower/L12382_coprime_boundary_jet
desc: Independent contacts from coprime boundary inversion and a finite jet.
tags: []
sources: []
id: L12382
statement: |
  Let d>=1, t=z^d, A,B,C in Q[z], A(0)!=0 and gcd(A,B)=1.
  Put F=1+At+Bt^2+Ct^3, q=A-Bt, r=A+(A^2-B)t, and assume
  qF-r is nonzero. Set m=ord_z(qF-r)>=3d and v=m-3d. Choose
  S,T in Q[z] with SA+TB=1, I=St+T, Q0=z^v I^2 and
  R0=(rQ0-z^m)/q. Then R0 is polynomial. Subtracting any polynomial
  multiple of (q,r) preserves qR0-rQ0=-z^m. For any N>=0 put
  ell=max(0,N-m), J=(qF-r)/z^m and h=(-J^(-1)-Q0)/q modulo z^ell.
  The pair U=(Q0+qh,R0+rh) has full contact U_Q F-U_R=0 modulo z^N and
  cross qU_R-rU_Q=-z^m. Clearing every rational coefficient denominator
  and dividing the resulting complete coefficient gcd gives a primitive
  integral independent contact at its actual grade max(deg U_Q,deg U_R+1).
  No bound for that grade, clearing denominator, or coefficient norm is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:25:42Z
---

# theory/g1_tower/L12382_coprime_boundary_jet

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12382_coprime_boundary_jet/_proof|_proof]]: Independent contacts from coprime boundary inversion and a finite jet.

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

The exact construction at its actual grade is proved. Useful complete output price and arbitrary-H1 acquisition remain open.
