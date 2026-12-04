---
name: theory/models_computation/unit_return_trace/L8139_green_first_hit_bound/_proof
title: "An exponential Green bound controls first-hit times \u2014 proof"
desc: "Argument, exact scope, and limitations for the stated claim."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# An exponential Green bound controls first-hit times — proof

***

Let s=log_2(3), c=R/beta>1. Before a first hit, the k positive odd
values v_i are distinct: a repeated earlier value would trap the deterministic
orbit in a cycle before it could first reach y. Ordering distinct odd integers
gives

    product_(i<k)(1+1/(3v_i))
       <= product_(i<k)(1+1/(3(2i+1))) <= C*(k+1)^(1/6),

using log(1+t)<=t and the odd harmonic sum. The exact affine product yields

    beta^(-k)w_k(n)
      =c^k*(y/n)^s*product_(i<k)(1+1/(3v_i))^(-s) <= G_beta(y).

Taking logarithms gives k log c <= s log n+(s/6)log(k+1)+O_(y,beta)(1).
First absorb the logarithm of k into a small linear term to obtain
k=O_(y,beta)(log n), then substitute that estimate back to obtain the stated
coefficient and O(log log(n+3)) remainder. A liminf bound on a subsequence of
coefficients does not provide the uniform single-word bound used here. This
last observation is not a proof of logical independence from all stopping-time
bounds. Holomorphy of sum h_k t^k on a disk extending past 1/rho would imply
G_rho<infinity and therefore the corresponding coefficient 1/log u.
