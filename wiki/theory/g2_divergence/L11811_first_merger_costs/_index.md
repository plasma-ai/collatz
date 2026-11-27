---
name: theory/g2_divergence/L11811_first_merger_costs
title: "Complete minimum costs at two actual first mergers"
desc: "All inverse lengths at the first paid endpoints of 247131 and 263259, including exact odd and post-pivot run costs."
tags: []
sources: []
id: "L11811"
statement: "For the positive shortcut map, the complete union of forward orbits of all integers 0<m<247131 first meets the orbit of n=247131 at time 4, r=417035. Exactly three smaller originals reach r: 160347,180391,240521, with unique meeting words of respective (length,odd count,odd runs) (43,28,11),(40,26,10),(42,27,11). The input has O_4=3. All three inverse paths first consume these three odd divisions at inverse clock 5 and pivot 2n+1; their remaining prefix costs (odd count,odd runs) are (25,10),(23,9),(24,10). For n=263259 the complete smaller union first meets at time 8, r=749675, O_8=6. Exactly eight smaller originals reach r: 109567,146089,164351,194785,219134,219135,246527,259713. The minimum output odd count is 13 (seven extra), while the minimum total odd-run count is 3; the two Pareto costs (odd count,odd runs) are (13,4) and (15,3). Seven of these paths have canonical pivot 16n+17 and the path from 219135 has pivot 32n+35. Both endpoints have depth v2(r+1)=2 and complete envelope sup_{s>=0}(3v2(T^s(r)+1)-2s)=6. The first forward descents below the originals occur at times 10 and 26 respectively. All smaller originals and both sources converge to 1,2. The classification has no inverse-length cutoff and does not refute a divergent-minimum conditional supplier."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T10:20:45Z"
updated: 2026-10-29T10:31:57Z
---

# Complete minimum costs at two actual first mergers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11811_first_merger_costs/_proof|_proof]]: Finite future closure, shortest-path lower bounds and independent endpoint enumeration certify every inverse length.

[[theory/g2_divergence/L11811_first_merger_costs/evidence/_index|evidence/]]: Exact finite checks supporting the stated author-recorded claim, with retained inputs and an explicit scope.

***

The [[theory/g2_divergence/L11811_first_merger_costs/_proof|finite graph proof]] exhausts the full future of every
smaller original. A minimum-cost pass and a separate reverse enumeration
agree on each complete endpoint bank. A larger inverse search ceiling is
not used to infer absence.

**Standing.** Proved, author-recorded (tier 0), by complete finite arithmetic.
No independent review or Lean warrant is claimed. The local classes can
be reused with these qualifications. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/_index|mixed-selector analysis distinguishes these exact costs from arbitrary-H2 acquisition]].

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L11811_first_merger_costs/evidence/main.py`.
The retained exact inputs are the two relevant rows of
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/evidence/assets/first_mergers.json`;
the entry point checks all nine rows and constructs their complete graphs.

## Roadmap

The two complete banks and their costs are closed. No bound on the cost of
an acquired join, or existence of one, is supplied for a divergent minimum.
