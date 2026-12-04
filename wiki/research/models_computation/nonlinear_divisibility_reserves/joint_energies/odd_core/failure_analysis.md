---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/failure_analysis
title: "Exact failures of two positive odd-core formulas"
desc: "The retained positive local and paired prototypes fail at compressed edges 82 to 62 and 190 to 728; neither failure excludes the signed paired algebra."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Exact failures of two positive odd-core formulas

***

Both formulas below use the normalization S(2^b m)=b+F(m), so their
failures concern creation/switching rather than halving. The exact
positive integer coefficients, scale, fit edges, targeted failures and
creation holdouts are in `evidence/assets/prototypes.json`. Each has
F(1)=0 and, for m>1, a positive integer multiple of H(2m)^2 plus a
positive integer combination of the unnormalized local and mixed
features defined in the [candidate proof](../../../../../theory/models_computation/L9917_paired_odd_core_finite_reserve/_proof.md).
The paired list also uses the unnormalized pair and wedge features.
The evaluator fixes these rules without rerunning optimization.

The 43-term local/current-profile prototype pays its 69 fitted core
constraints and every packet source, but has 39 retained targeted
failures. Its first is U(41)=31, w(41)=2, giving the full compressed
failure 82 to 62. The 88-term paired positive prototype pays its 153
fitted core constraints and the same native test, but also has 39
retained targeted failures. Its first is U(95)=91, w(95)=8, with
k=5,a=3 and compressed edge 190 to 728 of weight 6. Its creation
holdout at k=47,u=19 also fails; only 9 of 14 retained creation
holdouts pass. Every failed inequality is recomputed exactly, including
the original intermediate positive integers and halt conditions.

The missing input for each specified formula is false: it does not pay
every full-unit edge. The failure does not exclude arbitrary paired
readouts, additional Q2 information, different guards or a signed sum
inside a positive part. That repair has the exact finite success of
[[theory/models_computation/L9917_paired_odd_core_finite_reserve/_index|L9917]],
with all-input payment still open.

An unnormalized signed search had a numerical error; a normalized
unguarded restricted search reported infeasibility. Neither supplies
an exact dual. Those searches also imposed positive preactivation on
the finite endpoints, which is stronger than the general clipped
formula requires. Neither numerical outcome is used as a theorem.
