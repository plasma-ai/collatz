---
name: theory/spine_potential/L8955_half_descent_power_rows
desc: "Actual coasting orbit segments give unbounded incoming row ratios for every smooth power profile."
tags: []
sources: []
id: L8955
statement: |
  For the completed half-descent transfer Q of L8953 and every p>0, h_p(n)=n^(-p) satisfies sup_(y>=1)(Qh_p)(y)/h_p(y)=infinity. For every positive integer J there is an actual positive integer endpoint y with at least J+1 distinct sources n in [2y,4y), each having first half-descent endpoint y and coefficient lambda_sigma(n)(n)>1/4.
status: proved
tier: 0
depends_on: [L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:26:00Z
---

# theory/spine_potential/L8955_half_descent_power_rows

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8955_half_descent_power_rows/_proof|_proof]]: Actual coasting orbit segments give unbounded incoming row ratios for every smooth power profile. Complete argument and scope.

***

The [[theory/spine_potential/L8953_half_descent_green_identity/_index|completed-transfer column contraction]]
does not give an incoming power-profile comparison. A finite native
parity word supplies each witness with all first-descent guards.
This does not refute the weighted norm for the fixed initial v.

## Roadmap

The row obstruction is proved. A source-paid estimate must retain the
sparsity or actual prices of the incoming fibers.

The [complete argument](_proof.md) gives the stated scope.

## Verification

Author-recorded only. The analytic argument carries its universal
quantifiers; the
[[research/spine_potential/late_source_green/half_descent/evidence/_index|exact finite checks]]
reconstruct the specified witnesses and boundaries. They do not establish
any open global Green norm. No independent review or Lean warrant is asserted.
