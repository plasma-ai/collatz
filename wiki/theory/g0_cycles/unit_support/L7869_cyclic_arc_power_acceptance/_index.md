---
name: theory/g0_cycles/unit_support/L7869_cyclic_arc_power_acceptance
desc: |
  A Bezout combination of a whole period and a coprime-length arc reduces ordinary acceptance to an exact endpoint power equation.
tags: []
sources: []
id: L7869
statement: |
  Let m>=3 be odd, c in {-1,1}, and let positive odd integers n_i
  form a unit cycle m*n_i+c=2^a_i*n_(i+1) of length k>=2 and exponent
  total A. Choose an arc from i to j of length ell, 1<=ell<k,
  gcd(ell,k)=1, and exponent sum B. Choose integers b,d with
  b*k+d*ell=1. Set h=b+d on the arc and h=b elsewhere, and
  E=b*A+d*B>0. Put g=gcd(n_i,n_j), p=abs(d), and
  (U,V)=(n_i/g,n_j/g) if d>0, with U,V exchanged if d<0.
  The reduced signed product of rho_t=(m*n_t+c)/(m*n_t) is an
  ordinary positive unit row exactly when 2^E*V^p-m*U^p=c;
  then the row is m*U^p+c=2^E*V^p. For even p, acceptance forces
  E=2 for (m,c)=(3,1), forces E=1 for (3,-1), and is impossible
  for (5,1).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:45:39Z
---

# theory/g0_cycles/unit_support/L7869_cyclic_arc_power_acceptance

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7869_cyclic_arc_power_acceptance/_proof|_proof]]: Author proof with exact hypotheses, controls and limits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed. This intermediate proposition does
not establish the cycle-specific supplier needed for cycle exclusion.



**How to verify.** Read the proof and run the shared
[exact evidence](../L7867_accepted_loop_descent/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py

The computation checks explicit witnesses and declared finite domains.
Universal assertions rest on the written argument.

## Roadmap

The stated proposition is proved at author standing. Its role, the
controls and the remaining forcing gap are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget|the signature-budget and accepted-loop analysis]].
