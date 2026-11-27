---
name: theory/models_computation/L9572_native_polynomial_compilers
desc: "Universal integer polynomial compilers into all native seven-step/five-odd words have least positive multiplier 17."
tags: []
sources: []
id: L9572
statement: |
  Let qg_(j+1)=pg_j+106+epsilon_j, with p=243, q=128 and arbitrary
  binary input. Let w_j=sum_i c_i g_(j+i)+d, where finitely many integers
  c_i have indices i>=0 and d is integral. Suppose every finite native
  input cylinder gives a valid seven-step/five-odd shortcut output at
  each complete position and F(p/q)>0, for F(X)=sum_i c_i X^i.
  Then at most two c_i are nonzero and F(p/q)>=17. The complete
  coefficient/constant list is given in the proof. Equality is attained
  by w=17g+12, whose words are 0111110 and 1100111.
  An infinite positive input gives a smaller divergent comparison orbit
  than x=36g+31, in a different grammar; no exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:30:15Z
---

# theory/models_computation/L9572_native_polynomial_compilers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9572_native_polynomial_compilers/_proof|_proof]]: Universal integer polynomial compilers into all native seven-step/five-odd words have least positive multiplier 17.

***

**Standing.** Author-recorded, tier 0; no independent verification or Lean proof.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler sketch]] states the complete consumer and its unpaid inputs. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|executable evidence]] reconstructs the finite certificates; it does not establish an infinite positive integer orbit or exclude one.

## Roadmap

The stated result is closed at author standing. The uniform original-source exclusion and the complete boundedness problem remain open.
