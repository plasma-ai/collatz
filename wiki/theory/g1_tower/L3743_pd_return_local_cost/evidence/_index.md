---
name: theory/g1_tower/L3743_pd_return_local_cost/evidence
desc: Two exact modular sources, their finite discounted-depth maxima and a rigorous all-future envelope, with the causal energy calculation.
tags: []
sources: []
created: 2026-10-28T08:09:37Z
updated: 2026-10-28T08:09:37Z
---

# theory/g1_tower/L3743_pd_return_local_cost/evidence

[[theory/g1_tower/L3743_pd_return_local_cost/_index|..]]

[[theory/g1_tower/L3743_pd_return_local_cost/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3743_pd_return_local_cost/evidence/main.py`.
Default and `--quick` agree. The standard library and shared `tools`
package suffice; runtime is under a second and memory below 100 MiB.
The checker writes nothing.

The two literal positive sources are reconstructed from their modular
definition. Integer arithmetic checks both depths, the one-step even
gap, all finite discounted-depth maxima and the ternary tail envelope
that proves domination over the entire future. The separately observed
first visits to 1 are also checked. Polynomial arithmetic verifies the
three-row minimizer and its energy; rational inequalities certify the
displayed lower bound. No sampled integral or arbitrary-depth pd claim
is used. The sources are convergent controls, not divergent H1 examples.

The [[theory/g1_tower/L3743_pd_return_local_cost/_proof|proof]] gives the
analytic logarithmic bound and the exact scope of the local obstruction.
