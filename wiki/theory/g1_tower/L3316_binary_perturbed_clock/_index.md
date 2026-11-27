---
name: theory/g1_tower/L3316_binary_perturbed_clock
desc: |
  Variable-gap cancellation and a discrete local-minimum selection give
  paid positive forms for every binary perturbation of a critical clock.
tags: []
sources: []
id: L3316
statement: |
  Let eta_j be any sequence in {0,1}, j>=1. Put alpha=log_2(3/2),
  s_j=j+6+eta_j, p_0=0, p_j=sum_(i=1..j)s_i,
  G_j=floor(alpha p_j)-3j, g_j=G_(j+1)-G_j,
  c_j=(2^g_j-1)2^G_j, Phi=sum_j c_j Z^p_j, and f=Z^6 Phi.
  All g_j are positive; this is a literal formal H1 source, of real
  radius 2/3 and convergent there. Put rho_j=2^g_j(2/3)^s_j.
  The set J={j>=24:rho_j<rho_(j-1),rho_(j+1)>=rho_j} is infinite.
  For j in J put P=p_j, s=s_j, t=s_(j-1), u=s_(j+1),
  D=P-s+8, N=P+2s, (a,b,c,d)=(c_(j-2),c_(j-1),c_j,c_(j+1)),
  and q=min(2G_(j-1),G_(j-2)+G_j). Then
  B=2^(-q)(b^2-ac Z^(s-t)-bc Z^s+ad Z^(s+u-t)
  +c^2 Z^(2s)-bd Z^(s+u)), A=[B Phi]_(<=D), is an integral
  pair of degrees at most D with contact at least N and positive
  evaluations A(2/3), B(2/3). Its full coefficient price for the
  original graph (B,Z^6 A) and guaranteed dyadic order satisfy
  V-log_2(C)>alpha j-2-8alpha. Consequently f_2(2/3) is not a
  negative ordinary integer. No arbitrary-H1 supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:34:13Z
updated: 2026-10-28T01:34:13Z
---

# theory/g1_tower/L3316_binary_perturbed_clock

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3316_binary_perturbed_clock/_proof|_proof]]: Six cancellations survive variable gaps, and discrete ratio minima supply cofinal positivity with a complete original-bank price.

[[theory/g1_tower/L3316_binary_perturbed_clock/evidence/_index|evidence/]]: Exact finite variable-gap sources, full prices, tail orders and cyclic-bank controls for the perturbed-clock construction.

***

**Standing.** Author-recorded, tier 0; no independent review or
Lean verification. The [proof](_proof.md) supplies the infinite
selection and uniform estimates for every binary sequence. The
[finite evidence](evidence/_index.md) checks the construction and
exact inequalities, without replacing that argument.

This extends the quadratic support of
[[theory/g1_tower/L3315_six_term_critical_clock/_index|L3315's six-term construction]]
to arbitrarily chosen binary perturbations. The six cancellation
identities use three actual adjacent support gaps. A bounded sequence
of exact ratios with a discrete multiplicative jump size supplies
cofinal local minima; no periodicity, automaticity or equidistribution
of the perturbations is assumed.

The [paid-row sketch](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/row_repairs/_index.md)
retains the remaining arbitrary-H1 gap. The clock relation and slowly
varying support increments here are additional hypotheses. In particular
this is not the unit-even-gap Thue source, and it does not prove L527,
L3002 or L1467, or a strictly weaker keystone for them.

**Controls and integrality.** Every selected form is evaluated at the
same original positive integer Y. The contradiction uses positivity
and ordinary integer divisibility; no finite realizer is substituted
for an infinite integer seed. The minus-sign bank form may retain a
positive root. At multiplier five the crucial upper ratio bound becomes
25/16, so the positive local-minimum argument below does not transport.
The evidence retains the exact seed-seven, minus-cycle and plus-five
cyclic roots. It neither removes their factors nor asserts that they
obey this source's hypotheses.

**How to verify.** Read the cancellation table, the local-minimum
selection, and the six first remaining tail indices in the proof.
From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3316_binary_perturbed_clock/evidence/main.py`.

## Roadmap

The stated perturbed clocks are excluded at author standing. A paid
selection for arbitrary gaps and clocks, including the unit-gap Thue
source, remains open.
