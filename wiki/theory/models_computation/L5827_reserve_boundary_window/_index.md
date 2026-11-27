---
name: theory/models_computation/L5827_reserve_boundary_window
desc: "A computable window retains every competitive reserve-crossing inverse branch while compressing an arbitrarily long initial cycle."
tags: []
sources: []
id: L5827
statement: |
  Let F_L(Y) be the minimum endpoint of all literal S-inverse words from
  Y>=0 with at most L U,V letters and unrestricted P depth. Suppose e>=1,
  K>=e+3 and 3^K divides Y+3. Put epsilon=K mod2,
  s_e=max{s>=0: 2^s<(64/49)(9/8)^(e+epsilon)}, and let S_e be the largest
  integer <=e+s_e congruent to epsilon mod2. For guarded integer-shadow
  words from -3 remove all initial UV pairs. Among these reduced words
  with charge 2b-3a<=S_e and a=epsilon mod2, let H_e be the maximum a.
  This maximum is finite and computable without assuming native negative
  convergence. When K>H_e, put j=(K-H_e)/2 and Z=(UV)^j(Y). Then
  F_(K+e)(Y)=F_(H_e+e)(Z). When K<=H_e no compression is required.
  For S_e>=1 one has H_e<=24S_e+2; for S_e=0, H_e=0.
status: proved
tier: 0
depends_on: [L5824, L5822]
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5827_reserve_boundary_window

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5827_reserve_boundary_window/_proof|_proof]]: A final-charge bound forces a shared cycle prefix, and finite endpoint enumeration computes every surviving boundary head.

[[theory/models_computation/L5827_reserve_boundary_window/evidence/_index|evidence/]]: Complete finite negative-head enumeration and independent full-versus-compressed inverse minimum comparisons.

***

The [[theory/models_computation/L5824_negative_reserve_minima/_index|negative potential and exact reserve minima]]
bound every competitive shadow head at the reserve cut. The
[[theory/models_computation/L5822_ranked_inverse_budget/_index|complete literal inverse query]]
then handles the retained frontier and all actual unit digits beyond it.

This preserves the minimum for every threshold, not merely the existence
of one displayed certificate. The
[[theory/models_computation/L5828_reserve_crossing_packets/_index|rare packet witnesses]]
show why the off-cycle window cannot be replaced by full saturation.
The resulting rank terminates one inverse comparison; it does not rank
the sequence of forward meetings.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5827_reserve_boundary_window/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
