---
name: theory/models_computation/L5206_full_copy_height_obstruction/_proof
desc: "Strict descent would make every full block increase its entry value, which is impossible around a closed concatenation."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# theory/models_computation/L5206_full_copy_height_obstruction/_proof

For [[theory/models_computation/L5206_full_copy_height_obstruction/_index|the source cycle]],
write its affine map as (Az+B)/Q with B>0. Positivity of its fixed
point gives D=Q-A>0, so lambda=A/Q lies strictly between 0 and 1.
The complete rotation starting at phase j has map

    F_j(z)=lambda z+(1-lambda)n_j.

The concatenation has slope lambda raised to its number of blocks,
so it has a unique positive fixed candidate. Let y_j denote its
entry at a particular block whose source rotation starts at n_j.
That block contains a source phase attaining M. At the corresponding
new phase the value is M+alpha(y_j-n_j), where alpha>0 is the
slope of the intervening prefix (possibly the empty prefix).

If the complete new maximum were below M, this would force y_j<n_j
for every block. Each block would then satisfy

    F_j(y_j)-y_j=(1-lambda)(n_j-y_j)>0.

Every successive block entry would strictly increase. This contradicts
closure after the last block. Hence the maximum is at least M.
