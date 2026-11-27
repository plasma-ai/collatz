---
name: theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_proof
desc: "Proof of L6003: Every positive start above one descends at its first coefficient dip if that dip occurs by step 5754."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_proof

***

[[theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_index|L6002 proves that any survivor at a first dip through H has m<=M(H)]].
The exact recurrence for beta_a and integer bit lengths gives
M(5754)=841477, attained at a=2966, t=4701. It also gives M(259)=4862,
attained at a=147, t=233. The next dip level after 5754 is 5755,
a=3631, with V_a=1086054.

The evidence checks every integer 2<=m<=2^20. It computes the actual
shortcut states and the powers 3^A and 2^t, stops at the first
coefficient dip, and checks its actual endpoint is below m. All these
first dips are found within the explicit guard. The largest is 183,
first attained at 1027431. The guard reaching its limit is a failure,
not an assertion of finite stopping.

An alleged failure of the theorem has m<=841477 by L6002 and is
therefore one of the checked seeds, a contradiction. A descent cannot
precede chi because the affine carry is nonnegative. This proves the
equality for every m>1 with chi(m)<=5754, including arbitrarily large m.
The start 1 is excluded: its chi is 2 and its tau is infinite.

## Evidence and scope

The evidence defaults to the full finite certificate, with exact Python
integers. It also checks the extremal formula against all first-dip
words through length 20, the 7/59 residue-order example, and the 5x+1
cycle at 13. A `--quick` run still performs the full stated certificate.
The finite reduction is the logical bridge from the checked seed interval
to the universal quantifier on m; a scan alone would not supply it.

The next envelope value exceeding the chosen seed cap is not a
counterexample or a stopping-time threshold. Extending the cap gives
further finite certificates, not a proof of all-horizon agreement or
convergence. In particular, words with infinite coefficient stopping
time are outside the implication. L22 is a related independently
examined finite-horizon result; its tier is not inherited here.
