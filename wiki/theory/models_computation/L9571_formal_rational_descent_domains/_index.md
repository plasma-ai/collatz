---
name: theory/models_computation/L9571_formal_rational_descent_domains
desc: "Fixed rational completion descents have nowhere-dense formal domains among predecessorless sources, including the no-triples sublanguage."
tags: []
sources: []
id: L9571
statement: |
  Set p=243, q=128, r=p/q. Let X be the profinite source space whose
  2-adic component admits the guarded recurrence qg'=pg+106+epsilon,
  epsilon in {0,1}, with free odd components, and let sigma be its shift.
  For reduced 0<u/v<1 and delay j with (u/v)r^j<1, let D_(u/v,j)
  consist of sources admitting an infinite profinitely integral output in
  the same grammar with carries e_i=v w_i-u g_(j+i) in
  [(106u-107v)/115,(107u-106v)/115], satisfying
  q e_(i+1)=p e_i+106(v-u)+v eta_i-u epsilon_(j+i).
  Then D_(u/v,j) intersect (X minus sigma X) is closed and nowhere dense
  relative to X minus sigma X. The same holds relative to
  X_Y minus sigma X, where Y forbids 000 and 111 but the output is unrestricted.
  Countable unions are meagre; finite unions have open dense complements.
  No disjointness from the ordinary positive integers is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:30:15Z
---

# theory/models_computation/L9571_formal_rational_descent_domains

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9571_formal_rational_descent_domains/_proof|_proof]]: Fixed rational completion descents have nowhere-dense formal domains among predecessorless sources, including the no-triples sublanguage.

***

**Standing.** Author-recorded, tier 0; no independent verification or Lean proof.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler sketch]] states the complete consumer and its unpaid inputs. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|executable evidence]] reconstructs the finite certificates; it does not establish an infinite positive integer orbit or exclude one.

## Roadmap

The stated result is closed at author standing. The uniform original-source exclusion and the complete boundedness problem remain open.
