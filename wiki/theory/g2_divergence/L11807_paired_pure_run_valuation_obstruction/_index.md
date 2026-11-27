---
name: theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction
title: Pure-run payment and source valuation
desc: Derived finite bounds decide pure odd-run payment at fixed paired returns; a ternary valuation
  criterion excludes an infinite ordinary family and mixed branches escape the restriction.
tags: []
sources: []
id: L11807
statement: Use the positive shortcut map T and fix a paired prefix u of one through four blocks
  as in L11806, with t=|u|, O=O(u), C=c(u), and h=C/3^O. A whole-cylinder pivot is an inverse
  word w with exactly O odd steps whose value on the binary source cylinder is integral; write
  y=2^g n+delta. For every such pivot, g is a nonnegative integer, delta is a nonnegative integer,
  and delta<2^g h. If j>=1 consecutive odd inverses give a positive integer m<n, then j<=J=floor(log_2
  n), g<=G=max{g in Z:2^(g+J)<3^J}, and m=2^j(y+1)/3^j-1 with 3^j dividing y+1. If v=v3(n) and
  3^v>ceil(2^G h), no such paid pure run exists. In particular every ordinary n=3^(19+32k),
  k>=0, has first prefix 1101110 and has no such paid pure run at that first return, allowing
  all pivots and inverse lengths. The same all-length absence holds at time seven for n in {10459,60507,92583,247131}.
  This concerns the stated pure-run family and fixed source positions, not all mixed inverse
  words or complete source futures.
status: proved
tier: 0
depends_on:
- L11806
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Pure-run payment and source valuation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/_proof|_proof]]: Integrality bounds the run length, then the source valuation obstructs every affordable pivot.

[[theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/evidence/_index|evidence/]]: Derived-bound pure-run banks and exact inputs to the infinite source family.

***

The result supplies a terminating test for a specific inverse subfamily,
using bounds derived from the literal inequality $m<n$. It also prevents
arbitrarily long consecutive odd inverses from being assumed available or
cheap for a ternary-rich source.

**Standing.** Proved, author-recorded (tier 0). The infinite family follows
from the written inequality argument. The four other source tests enumerate
the entire family inside the derived bounds; no adjustable inverse cutoff is
used. No independent review or Lean warrant is claimed.

**Dependency role.** [[theory/g2_divergence/L11806_paired_ternary_zero_boundary/_index|L11806 supplies nonnegative pivot constants and excludes payments whose ternary class contains zero]].
The [[theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/_proof|proof derives the bounds and the infinite family]].
The [[theory/g2_divergence/L11808_source_conditioned_paid_joins/_index|mixed joining classes include smaller ancestors for 10459 and 247131 despite the pure-run absence]].

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes ordinary original payment from local affine discount]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|joining sketch retains acquisition and arbitrary-H2 coverage as separate gaps]].

## Roadmap

The stated obstruction and finite-source tests are closed. Acquisition by
mixed inverse words at varying actual source positions remains open.
