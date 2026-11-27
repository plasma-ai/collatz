---
name: theory/g0_cycles/L2999_native_jet_norm_interface
desc: "Actual-label native jets give exact determinant divisibility and nonvanishing at coprime totals, with all degree and clearing costs."
tags: []
sources: []
id: L2999
statement: >-
  Let an odd word have coprime length K and total A, mu an odd prime, nonzero D=2^A-mu^K, and forcing c prime to 2mu. Its closed native-unit rational labels give the explicit beta and alpha quotients in the proof, where beta^K=2 and alpha^A=mu. In either power-basis order, choosing integer representatives below an actual coefficient weight E and leaving its coefficient untouched gives, for an ordinary source, a nonzero integral quotient (Theta-Q)/rho^E with exact native norm valuation E before division. For any nonzero integer power-basis polynomial H, v_p(Norm H)=min_i(n*v_p(h_i)+i). Thus F=c*f-gamma*Q excludes ordinary closure if 0<|Norm F|/(|D|p^E)<1. Full-basis representatives give the same criterion with the exact valuation computed from F and with zero remainders rejected. For unit 3x+1 forcing, the source seam homogenizes the determinant to degree n with coefficient charge p*(Omega+4 max|Q_i|); literal q-clearing costs q^n. No uniform selector, noncoprime-total extension, or fixed-graph minor representation is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:15:31Z
---

# theory/g0_cycles/L2999_native_jet_norm_interface

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2999_native_jet_norm_interface/_proof|_proof]]: Actual-label native jets give exact determinant divisibility and nonvanishing at coprime totals, with all degree and clearing costs.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the exact statement in the frontmatter. The positive unit-cycle target remains open.

## How to verify

Read the proof and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]]. Finite controls test the construction; they do not prove the
uniform source-selection gap.

## Roadmap

The stated interface has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/closing_norms/_index|The whole-cycle sketch separates this interface from its missing uniform supplier]].
