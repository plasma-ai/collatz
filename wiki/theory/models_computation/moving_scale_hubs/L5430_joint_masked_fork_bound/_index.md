---
name: theory/models_computation/moving_scale_hubs/L5430_joint_masked_fork_bound
title: "The joint complete-mask finite-arm fork bound"
desc: "An open deterministic upper estimate for actual short incoming forks weighted by their exact future exit."
id: "L5430"
statement: "For W(A) defined in L5429, there exist finite C>0 and A0 such that W(A)<=C A^(163/128) for every dyadic A>=A0."
status: "open"
depends_on: ["L5429"]
created: "2026-10-26T23:10:49Z"
updated: 2026-10-27T01:22:07Z
---

# The joint complete-mask finite-arm fork bound

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

The [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|finite-arm consumer]]
proves that this upper estimate would imply boundedness. The
[[theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_index|single-height consumer]]
gives the conditional record bound \(M(m)=O(m^{296/5})\) from this same
upper premise. Neither consumer supplies an upper estimate itself.

Equivalently, the missing input is

\[
\sum_{\substack{v<2A\\v\text{ odd}}}
2^{-\lfloor\log_2v\rfloor}f_{2A}(v)B_{32\log_2A+7}(v)
\le C A^{163/128},
\]

where \(B_K\) counts two actual first-hit prefixes entering through different
children, and \(f_{2A}\) is their common root's complete exit indicator.
The finite arm length is proved sufficient for the lower consumer. The
remaining dependence on the full future is not truncated.

Exact graphs at \(A=2^6,\ldots,2^{17}\) satisfy this estimate with
\(C=1\). They also agree with independent direct pair enumeration. These
finite statements give no eventual threshold. The unmasked statement is
refuted by the known basin of 1. A proposed cellwise negative-covariance
shortcut is refuted in
[[theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance/_index|L5431]].

A concrete remaining attempt is to bound, together, the within-cell product
term and the positive covariance remainder over dyadic shell and residue
cells. Their exact decomposition is stated in the
[[research/models_computation/moving_scale_hubs/branching_repair|branching repair account]].
Neither term has an asymptotic bound here. A separate
[[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|first-moment reduction]]
controls the high-path part and isolates a complete-return estimate, which
also remains open. Its stated power supplier gives \(W=O(A^{41/32})\),
sufficient for boundedness through the stronger lower consumer, but it does
not imply this card's smaller exponent \(163/128\). The
[[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|original all-arm estimate]]
and the separate all-arm branching estimate remain open as well.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

## Roadmap

Prove the stated joint estimate with the complete future mask retained. The finite-arm reduction removes an incoming-depth obligation; it does not supply this estimate. No converse or strictly weaker classification is proved.
