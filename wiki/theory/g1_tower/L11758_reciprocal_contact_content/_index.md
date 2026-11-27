---
name: theory/g1_tower/L11758_reciprocal_contact_content
desc: "Conjugated reversal preserves the full integral pencil; exact content formulas identify every primitive output class."
tags: []
sources: []
id: L11758
statement: |
  Assume the complete pencil (PC) of L11757. Let tau reverse both coefficient lists of length b and then apply an integer lift C of H S H^(-1) modulo d, where S(x,y)=(y,x). Then tau maps L_b into L_b and is an involution modulo d. Centre its coordinates modulo d and reconstruct W=(z_1U_1+z_2U_2)/(delta/2). This is a full integer contact, with ||W||<=sigma sqrt(2b)/2, where sigma^2=max_|x|=1 tr([U_1,U_2]^*[U_1,U_2])<=(c+2)(||U_1||^2+||U_2||^2). Every unreduced reconstruction in this same coordinate class has norm at least2||z||/sigma. The latter assertion does not concern outputs after new content division.
  For any nonzero z in L_b, put r=gcd(z), z_0=z/r, and apply H^(-1) coefficientwise to z_0, obtaining lists(a_i,e_i). Let kappa=(e_0,a_(b-1),e_i-a_(i-1):1<=i<b), and e=d/gcd(d,kappa). Then the full coefficient content of U(z) is exactly r/e.
  For a seed v with gcd(d,v)=1, all primitive outputs from representatives of tau(v) modulo d followed by complete content reduction are exactly the primitive contacts with coordinate u=s tau(v) modulo d for a unit s. Their ambient lattice is Pi_v=dZ^(2b)+Z tau(v), of determinant d^(2b-1), with the unit condition still required. In general, putting eta=gcd(d,v), the exact description is the union over a|eta of primitive u in L_b with u=s tau(v)/a modulo d/a and gcd(s,d/a)=1. These structural assertions do not bound the selected primitive outputs or guarantee evaluation independence.
status: proved
tier: 0
depends_on: [L11755, L11757]
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:37:15Z
---

# theory/g1_tower/L11758_reciprocal_contact_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11758_reciprocal_contact_content/_proof|_proof]]: Conjugated reversal preserves the full integral pencil; exact content formulas identify every primitive output class.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) covers the stated scope. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|L11755]] supplies the full coefficient metric; [[theory/g1_tower/L11757_complete_pencil_dual/_index|L11757]] supplies the complete integral pencil and its unit resultant.

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|shared argument places this result in the calibrated separation sketch]] and keeps all unproved implications explicit.

## Roadmap

Select a cheap seed and a cheap eligible primitive output, paying the actual output after complete content. A fixed-class lower bound does not constrain all projective or nonprimitive strata.

**How to verify.** Read the complete argument and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|exact evidence coverage and limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py`. Finite checks do not certify a cofinal bound.
