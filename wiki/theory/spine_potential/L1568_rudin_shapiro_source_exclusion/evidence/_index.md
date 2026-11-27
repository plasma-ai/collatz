---
name: theory/spine_potential/L1568_rudin_shapiro_source_exclusion/evidence
desc: Exact polynomial, finite-source, native-guard and degeneracy checks for the coupled determinant and its priced prefix repair.
tags: []
sources: []
created: 2026-10-29T08:40:46Z
updated: 2026-10-29T08:40:46Z
---

# theory/spine_potential/L1568_rudin_shapiro_source_exclusion/evidence

[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_index|..]]

[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/evidence/main.py|main.py]]: ...

***

The driver rebuilds the order-twelve polynomial basis and compares its
normalized rows with the matrix displayed in the proof. It checks the
polynomial determinant, contact orders, every denominator clearing and
binary divisibility in its finite source panel, both sign codings, all
first-scale chart cosets, and all native intermediate parity guards.
Its constant-word control checks the zero determinant that prevents a
false general automatic-word conclusion.

The source panel uses powers of two through 32, at the ratios \(3/2\),
\(9/8\), \(243/128\), and \(2187/2048\). Small integer coefficient
rows test the nonvanishing calculation separately. The source-selected
refinement adds96 integer source/sign/scale instances and16 full chains
at the first two scales satisfying its cutoff for each ratio, through
$t=256$. Its cofactor polynomials, complete integer divisibility and
cheaper denominator are checked exactly. Another16 positive-prefix chains
check the selected-minor repair with dense defects, including the last
position; the full-prefix bill still loses. The prefix repair
checks single and dense finite defects; its dimension ceiling concerns
only the specified uncredited all-row degree accounting.

Run the command on the claim card from the repository root.
The deterministic full run takes a few seconds, uses the repository's
shared checker and Python exact arithmetic, and has no external inputs.
It also runs under optimized Python. No finite panel stands in for the
written all-scale proof, and no independent review is claimed.
