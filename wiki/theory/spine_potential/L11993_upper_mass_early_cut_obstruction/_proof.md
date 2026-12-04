---
name: theory/spine_potential/L11993_upper_mass_early_cut_obstruction/_proof
desc: "Complete author argument for L11993 at its stated scope."
tags: []
sources: []
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:01:32Z
---

# theory/spine_potential/L11993_upper_mass_early_cut_obstruction/_proof

***

The comparator denominators are positive because h>=1 and every active
comparator pool is nonempty. All selected and comparator sources use the
guarded sets and half-open intervals of
[[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|the residual transfer]].
Coalesced endpoints share one coordinate, as in
[[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_index|the common-terminal identity]].

For each M separately, set u_z to the rational lower enclosure of g(z)
when z is reached by a selected A_M original, and set it to zero otherwise.
The finite integer trajectories used for these enclosures are continued to
1. The full cycle price g(1)=(1+b)/(1-ab), with a=2^(-1/4), b=(3/2)^(1/4),
pays the entire future; no cycle is killed. Thus each selected u is in B_h.
The evidence also reconstructs the complete Green enclosure of every
comparator terminal, confirming finiteness on Z_h.

Integer fourth-root enclosures and outward rational arithmetic give row
ratio lower bounds. Their sums, rounded down, are respectively
3.27364,3.06894,2.91494,2.77431,2.66671,2.55086,2.44537,2.35244,2.26799
for h=12,...,20. Each exceeds 27/20. The checker constructs the exact
coordinates and ratios from N,h and its fixed precision, not from cached
decimal data. An allowance for a row must exceed that row's supremum;
the witnesses for distinct rows need not be the same vector.

Finally, for any nonnegative coefficients c_z and any upper bound
sum c_z g(z)<=P, every u in B_h satisfies sum c_z u_z<=P. Therefore
every collection of such complete-vector upper bounds still contains B_h.
This includes all true ball, class, band and nested subset-mass upper bounds.
The witnessed failure persists on any such feasible set.

This does not assert that the artificial vectors are common-clock Collatz
tails, refute an estimate for the actual S_m, or rule out later cuts.
Compulsory lower prefixes add information outside these hypotheses.


**Verification record.** This is an author-recorded argument. The
[[research/spine_potential/late_source_green/terminal_prefixes/evidence/_index|exact evidence]]
checks the stated finite inputs; it does not supply independent verification
or prove an open uniform estimate.
