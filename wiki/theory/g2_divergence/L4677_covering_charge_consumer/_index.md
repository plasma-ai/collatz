---
name: theory/g2_divergence/L4677_covering_charge_consumer
title: A cumulative charge implies cofinal bounded full depth
desc: A conditional covering argument converts a sufficiently strong run charge into cofinal bounds for the whole future depth envelope.
tags: []
sources: []
id: L4677
statement: |
  Let y_t be one positive shortcut orbit, D(y_t)=sup_(s>=0)
  (3*v2(y_(t+s)+1)-2s), and z_t a positive sequence bounded below.
  Fix g,c>=0, gamma>3g/2, and l0>0 with l0>=c/(g+gamma).
  Suppose every sufficiently late integer interval [s,s') satisfies
  log(z_(s')/z_s)<=g*Nout-gamma*Nin+c*(1+k), where Nin is the
  sum of the lengths of all whole maximal odd runs of y of length
  at least l0 contained in [s,s'), k is their number, and
  Nout=s'-s-Nin. Then D(y_t)<=C cofinally for every
  C>=max(3*l0,6*c/(gamma-3*g/2)+1).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:26:31Z
---

# A cumulative charge implies cofinal bounded full depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4677_covering_charge_consumer/_proof|_proof]]: Exact odd-run covering intervals force a uniformly negative logarithmic increment under the stated charge inequality.

***

The interval inequality is a hypothesis for the whole future. It is not
inferred from a finite trace, a shadow cycle mean, or H2 of another orbit.
The [covering proof](_proof.md) is author-recorded, tier 0.

**Area frame.**
[[theory/g2_divergence/_index|The divergence chapter uses full depth envelopes to express H2]].

## How to verify

Read the proof; it is an argument about integer endpoints and needs no
finite computation to replace its quantified hypothesis.

## Roadmap

The conditional implication is complete at author standing.
[[research/g2_original_source_carry/center_accounting|Charging actual transients and changing rational centers remains an unsupplied premise in its application to an original source bank]].
