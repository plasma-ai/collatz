---
name: theory/g0_cycles/unit_support/L7857_signed_ratio_completion
desc: |
  Accepted signed ratio products retain integer unit offset and the source support; weight one retains ordinary periodic-input eligibility.
tags: []
sources: []
id: L7857
statement: |
  For positive integer parameters t_i and integers h_i, suppose R=product ((t_i+1)/t_i)^h_i > 1 and T=1/(R-1) is an integer. Every prime dividing T(T+1) then divides some t_i(t_i+1).
  If t_i=3n_i with all n_i positive odd and prime to 3, sum h_i=1 and E=sum h_i*v_2(t_i+1)>0, then T/3 is positive odd and prime to 3 and 3(T/3)+1=2^E*odd(T+1).
  The positive integral specializations Psi(a,b)=ab/(a+b+1) and Xi(a,b;c)=ab(c+1)/(c(a+b+1)-ab) satisfy this support conclusion.
status: proved
tier: 0
lean: Collatz.L7857.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/unit_support/L7857_signed_ratio_completion

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_proof|_proof]]: Self-contained author proof, with explicit domain and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed. The declaration named in the `lean:` field, `Collatz.L7857.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded.

The operation acts on exact equations from one ordinary source. A rational product is accepted only if its reduced numerator and denominator differ by one. No new prime can then enter either output coordinate.

The path through $143$ supplies a new eligible row $1507\to2261$ through a signed triple, beyond its binary completion set. A seven-row path supplies a further five-factor escape, classified by [[theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_index|the fixed-template theorem]]. These are source-specific witnesses, not a cycle-forced growth law.

## Roadmap

This construction supplies literal rows to [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|the integer count]]. The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|remaining supplier problem]] is to force enough distinct accepted products from actual positive cyclic successor incidence.

The shared [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|integer-count construction]] owns the [exact evidence](../L7856_integer_neighbor_count/evidence/_index.md). Its finite tests do not replace the universal proof or imply cycle-forced growth.
