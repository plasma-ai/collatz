---
name: theory/models_computation/L9567_binary_macro_interface
desc: "Exact guarded binary macro cylinders, positive-orbit growth, the source-floor equivalence and periodic-code exclusion."
tags: []
sources: []
id: L9567
statement: |
  Let M0=1101110 and M1=1110110 be shortcut parity words. Their maps
  are (243x+287)/128 on x=91 modulo 128 and (243x+251)/128 on x=39
  modulo 128. A hypothetical infinite positive integer orbit in this grammar
  diverges with rate lim log2(x_n)/n=(5 log2(3)-7)/7 and v2(x_n+1)<=3.
  Let mu_bin(j) be the least positive source of any j-block word. Then mu_bin
  is nondecreasing, and absence of an infinite positive integer orbit in the
  grammar is equivalent to mu_bin(j) tending to infinity.
  For any fixed nonempty macro word U with map (Ax+B)/M, A>M and B>0;
  j legal repetitions from x>0 imply M^j divides (A-M)x+B, so
  x>=(M^j-B)/(A-M). Hence no infinite positive integer macro code is
  eventually periodic. No exclusion of arbitrary nonperiodic codes is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:54:46Z
---

# theory/models_computation/L9567_binary_macro_interface

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9567_binary_macro_interface/_proof|_proof]]: Exact guarded binary macro cylinders, positive-orbit growth, the source-floor equivalence and periodic-code exclusion.

***

**Standing.** Author-recorded theorem, tier 0; no independent review or Lean verification.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/_index|record-clock sketch]] states the complete conditional boundedness argument and its gaps. Its [[research/record_depth_duality/escaping_images/record_clocks/evidence/_index|executable evidence]] reconstructs the finite witnesses; it does not prove a uniform bound.

## Roadmap

The stated result is proved at author standing. The research sketch identifies the uniform hypotheses it does not supply.
