---
name: theory/models_computation/L9570_negative_cycle_z_transfer
desc: "Negative shortcut cycles give exact native encodings of two-digit stopped ceiling maps; boundedness implies no Z-number at bases 9/8 and 2187/2048."
tags: []
sources: []
id: L9570
statement: |
  Extend shortcut Collatz to all integers. Let a parity word w0 of length b
  with a odd inputs fix -c<0 and end in 0. Let i be its last 1 position,
  counted from zero, H=2^i, p=3^a, q=2^b, and let w1 replace the last
  10 by 01. Then p>q and x=Hg-c conjugates infinite native paths in
  {w0,w1} to integer recurrences q g_next=p g+epsilon, epsilon in {0,1}.
  An infinite positive native path exists if and only if the stopped map
  U(g)=ceil(pg/q), allowed only for g modulo q in {0,-p^(-1)}, has an
  infinite positive integer path. If also p<2q, any real lambda>0 with
  {lambda(p/q)^n}<1/q for all n>=0 supplies such a path after a finite shift.
  In particular boundedness of all positive shortcut Collatz orbits implies
  nonexistence of Z_(9/8)-numbers and of Z_(2187/2048)-numbers, using
  (-c,w0,w1,H)=(-5,110,101,2) and
  (-17,11110111000,11110110100,128), respectively.
  At either base, Z-number existence is equivalent to existence of one
  positive integer recurrence above whose every weighted future digit tail
  sum_j epsilon_(n+j)(q/p)^j is strictly below p/q.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:44:44Z
---

# theory/models_computation/L9570_negative_cycle_z_transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9570_negative_cycle_z_transfer/_proof|_proof]]: Moving the last odd input of a negative cycle pays an integral affine change of variables and retains every native parity guard.

***

**Standing.** Author-recorded conditional reduction, tier 0, with a
[self-contained proof](_proof.md). No independent review, priority claim or
unconditional stopping result is asserted.

The [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|published generalized Z-number problem]]
supplies the recognized problem and its definitions; the digit argument is
proved here. The implication is from
[[theory/spine_potential/L529_no_divergent_orbit/_index|positive shortcut boundedness]]
to the two stated nonexistence assertions. No converse to boundedness,
implication to the original $3/2$ instance, or strict-weakness claim is made.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|weighted native subproblem]]
explains the remaining arithmetic gap and the failure of a long-zero-run
repair. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/evidence/_index|executable evidence]]
checks both dictionaries, the original guards and finite native witnesses.

## Roadmap

The reduction is closed at author standing. The two stopping and Z-number
nonexistence assertions remain open here; neither is a supplied premise.
