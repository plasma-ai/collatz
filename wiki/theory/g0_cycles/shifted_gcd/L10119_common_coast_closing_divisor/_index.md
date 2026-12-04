---
name: theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor
title: "L10119: Cyclic divisor for the common-coast return family"
desc: "Cyclic divisor for the common-coast return family."
tags: []
sources: []
id: "L10119"
statement: "Let N=11839660693375499763094865902530833059878748532867040171455559530, h=N/3^82, k=50005/2^17, and R_t(u)=3^(107+t)*(u+h)/2^(263+t)+k for every integer t>=0. Put K=50005*3^82+2^17*N. A positive ordinary integer cycle of m such returns, with total coast T, has P=3^(107m+T)<Q=2^(263m+T). At every cyclic rotation its exact closing equation implies (Q-P) divides K*S/Q_first, where S=Q*(1+A_last+A_last*A_previous+...+A_last*...*A_1), A_i=3^(107+t_i)/2^(263+t_i), and Q_first=2^(263+t_0). In a suitable rotation S<=mQ, hence (1-P/Q)*2^263<=K*m. No positive ordinary cycle of this family has m<=1000; in particular the one- and two-return exclusions cover all nonnegative coast choices. No exclusion at unbounded m or outside this family is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# L10119: Cyclic divisor for the common-coast return family

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/_proof|_proof]]: Exact cyclic divisibility and full-coast finite-block exclusions.

[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/evidence/_index|evidence/]]: Exact contracting thresholds and cyclic-divisor tests.

***

The [proof](_proof.md) retains the complete cyclic sum and uses
ordinary integrality only at the closing equation. The one- and two-return
exclusions are elementary size comparisons; the bound through 1000
returns has an exact worst-total-coast check.

**Dependency roles.** The proof is self-contained for the explicitly
defined affine maps. The counterexample to
[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|the universal boundary rank inequality]]
realizes these maps on ordinary physical paths; that construction is
context, not a premise of this abstract affine-cycle statement.

**Standing.** Author-recorded, tier 0. The exact finite check is not an
independent review. The size relaxation becomes vacuous for sufficiently
large m. The unbounded cyclic divisor remains open.

**How to verify.** Follow the full command and declared coverage in the
[local evidence instructions](evidence/_index.md).

## Roadmap

The exact divisor and exclusions through 1000 returns are complete.
Nondivisibility at arbitrary length remains the open obligation. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|boundary-return sketch]]
records the surviving implications and precise remaining gap.
