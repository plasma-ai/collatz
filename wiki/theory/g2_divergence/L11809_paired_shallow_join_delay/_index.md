---
name: theory/g2_divergence/L11809_paired_shallow_join_delay
title: Complete paid-join delay at paired shallow returns
desc: Complete finite smaller-original orbit unions certify shallow paired returns with no paid
  ancestor of any inverse length and identify their first later joins.
tags: []
sources: []
id: L11809
statement: 'Use the positive shortcut map T and D(x)=sup_{s>=0}(3v2(T^s(x)+1)-2s). For n=60507,
  the union of complete forward orbits of all positive m<n has 96014 vertices, omits T^7(n)=114871,
  and first meets the input at time12: T^12(n)=96923=T^4(57435). The time7 depth is 3 and D(T^7(n))=9,
  while first forward descent below n is at time31. For n=92583, the corresponding union has
  147122 vertices, omits T^7(n)=175765, and first meets the input at time10: T^10(n)=65912=T(43941);
  the time7 depth is 1 and its D value is 3, and first forward descent is also time10. Their
  first words are respectively 1101110 and 1110110. For n=247131, the complete smaller union
  has 392941 vertices and first meets the input at time4: T^4(n)=417035=T^43(160347); time7
  has depth 1 and D value 3, and first forward descent is time10. All three sources and all
  enumerated smaller sources converge to the 1,2 cycle. Nonmembership of the stated time7 points
  is equivalent to absence of a smaller positive ancestor at every inverse length. These convergent
  sources do not refute a divergent-minimum conditional supplier.'
status: proved
tier: 0
depends_on: []
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Complete paid-join delay at paired shallow returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11809_paired_shallow_join_delay/_proof|_proof]]: Every smaller source is followed to a certified cycle component; exact membership and finite cycle tails decide the join and pd questions.

[[theory/g2_divergence/L11809_paired_shallow_join_delay/evidence/_index|evidence/]]: Complete smaller-original orbit unions, first joins and full cycle-tail depth envelopes.

***

An actual bounded-depth pd point, even with the first paired source relation,
need not have an originally smaller ancestor at that point. The first example
requires a changed actual source position and then pays before ordinary
forward descent.

**Standing.** Proved, author-recorded (tier 0), by complete finite orbit unions
and explicit cycle tails. The [[theory/g2_divergence/L11809_paired_shallow_join_delay/_proof|proof explains why the finite unions decide every inverse length]].
No independent review or Lean warrant is claimed.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter separates local shallow returns from the whole divergent-minimum premise]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|joining sketch uses these fixtures to distinguish deeper inversion from changing the source position]].

## Roadmap

The finite-source classifications are closed. They do not decide eventual
payment for a divergent H2 source.
