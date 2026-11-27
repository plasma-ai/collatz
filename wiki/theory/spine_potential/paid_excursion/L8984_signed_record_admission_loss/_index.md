---
name: theory/spine_potential/paid_excursion/L8984_signed_record_admission_loss
desc: "Dropping entry drawdowns in the signed odd-run record recurrence has exponentially amplified error."
tags: []
sources: []
id: L8984
statement: |
  In a positive shortcut orbit, let rho_i be starts of odd runs which set a
  new coefficient record at tau_i=rho_i+b_i, with a_i=v2(x_rho_i+1),
  b_i<=a_i (only the last run may be truncated), c_i=(x_rho_i+1)/2^a_i,
  p_i=log(lambda_tau_i), p_0=0, d_i=p_(i-1)-log(lambda_rho_i)>=0,
  Gamma_u=(x_u+1)/lambda_u, eta=log_2(3), kappa=eta-1. Then
  p_i=eta*(p_(i-1)-d_i)+kappa*log(Gamma_rho_i/c_i)
      -(a_i-b_i)*log(3/2).
  If B_0=0 and B_i is obtained by dropping d_i and replacing p_(i-1)
  by B_(i-1), its error e_i=B_i-p_i satisfies e_i=eta*e_(i-1)+eta*d_i.
  For m=2^(3r)-5, r>=1, the first 3r letters are (110)^r and all their
  coefficients are live. The r successive peaks have
  p_r=log(9/4)+(r-1)log(9/8) and
  e_r=log(3)*(eta^(r-1)-1)/(eta-1).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8984_signed_record_admission_loss

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8984_signed_record_admission_loss/_proof|_proof]]: Proof of L8984.

***

This locates a specific loss in an overlapping-record upper estimate. The
signed core term is retained; clipping it would be a further loss. Restoring
all entry drawdowns gives an identity, not an upper estimate. The explicit
price in [[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|L8988 is false]];
[[research/spine_potential/paid_excursion/source_budget|the calibrated suppliers]] remain open.


## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
