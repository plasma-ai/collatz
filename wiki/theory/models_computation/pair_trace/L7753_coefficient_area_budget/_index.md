---
name: theory/models_computation/pair_trace/L7753_coefficient_area_budget
desc: "Open source-dependent area bound for the live coefficient logarithms of an ordinary positive Collatz orbit."
tags: []
sources: []
id: L7753
statement: |
  For every positive integer m under the shortcut map, let o_u(m)
  count odd inputs before time u and let sigma(m) be the first u>=1
  for which 3^o_u(m)<2^u, or infinity. For every integer H with
  1<=H<=sigma(m), the proposed bound is
  3^(sum_{u=0}^{H-1} o_u(m)) <= 2^(H*(H-1)/2)*(m+1)^H.
status: open
depends_on: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T11:35:28Z
---

# theory/models_computation/pair_trace/L7753_coefficient_area_budget

[[theory/models_computation/pair_trace/_index|..]]

***

Equivalently, the average of the live coefficient logarithms before $H$ is
at most $\log(m+1)$. The constant may grow with the original source.
The proposed inequality imposes an explicit quantitative source envelope;
no converse from qualitative coefficient extinction is claimed.

[[theory/models_computation/pair_trace/L7754_coefficient_area_through_64/_index|L7754 verifies the restricted range $H\le64$ for every positive integer]].
The [[research/spine_potential/fixed_source_phase_discrepancy/abel_area|conditional Abel argument]]
shows how the unrestricted statement would exclude divergence using the
qualified coefficient-stopping bridge. The unrestricted bound remains open.

## Verification

No proof or independent verification of the unrestricted claim is recorded.
The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
also checks every prefix through the coefficient dip for the listed fixed
starts, and records finite failures of the corresponding statements for
$3x-1$ and $5x+1$. Neither control is a counterexample to this $3x+1$ claim.

## Roadmap

- [ ] Prove or refute the bound for arbitrary $H$ using the ordered carry
  recurrence of the same positive integer.
- [ ] If its coefficient-one budget fails, test the weaker source-dependent
  Abel bound stated in the research argument. The
  [[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|factorial relaxation]]
  is another open sufficient estimate.
