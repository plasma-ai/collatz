---
name: theory/models_computation/unit_return_trace/L8138_integer_light_subsequence
title: "Light density subsequences at positive integers"
desc: "Let h_k be the plus-three arithmetic density, s=log_2(3), R=6/3^s, u=3076/3075 and rho=R*u^(-s). For every positive odd integer y>=1025 with 3 not dividing y, liminf as k tends to infinity of h_k(y)/rho^k is zero."
id: "L8138"
statement: "Let h_k be the plus-three arithmetic density, s=log_2(3), R=6/3^s, u=3076/3075 and rho=R*u^(-s). For every positive odd integer y>=1025 with 3 not dividing y, liminf as k tends to infinity of h_k(y)/rho^k is zero."
status: "open"
depends_on: ["L8129"]
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Light density subsequences at positive integers

[[theory/models_computation/unit_return_trace/_index|..]]

***

Let h_k be the plus-three arithmetic density, s=log_2(3), R=6/3^s, u=3076/3075 and rho=R*u^(-s). For every positive odd integer y>=1025 with 3 not dividing y, liminf as k tends to infinity of h_k(y)/rho^k is zero.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129 defines h_k independently of cycle exclusion]].

A cycle all of whose phases v are at least 1025 has
2^A=3^r product_v(1+1/(3v))<=3^r u^r, hence W=6^r/3^A>=rho^r.
For k=jr+i, following i inverse cycle edges and j full laps contributes
d_i W^j, with d_i>0. Therefore h_k(y)>=kappa_y*rho^k for every k,
where kappa_y=min_{0<=i<r}d_i/rho^i>0. This contradicts the stated liminf.
[[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_index|L8130 retains the finite exception certificate below 1025]]. Thus this assertion implies L526. The converse is not established; it is not a strictly weaker keystone.

[[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The stronger Green moment implies this assertion]], since 21/20<rho and convergence makes each discounted coefficient tend to zero. [[theory/models_computation/unit_return_trace/L8144_ladder_source_decay/_index|A prescribed finite-source decay would prove it on one explicit subsequence]].

## Evidence and standing

Open; no tier is asserted.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated assertion remains open. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
