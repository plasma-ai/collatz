---
name: research/g2_divergence/c1/anchored_ray_family_l56/doors/sharp_per_depth_asymptotics
desc: |
  Dormant door: sharpen the deliberately crude per-depth word bound
  (base floor((d + log_2 x)/2) + 4, exponent d) to true per-depth
  asymptotics for #(A_d cap [1, x]). The machinery is the word
  encoding of clause (d); no consumer needs sharpness, and no claim
  asserts the crude base is best.
tags: []
sources: []
status: dormant
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T20:46:11Z
---

# research/g2_divergence/c1/anchored_ray_family_l56/doors/sharp_per_depth_asymptotics

[[research/g2_divergence/c1/anchored_ray_family_l56/doors/_index|..]]

***

**Status: dormant** (a refinement program, not a gap; nothing on the
claim page depends on opening it).

**The approach.** Clause (d)(ii) supplies the weakest per-depth bound the
forcing (e) needs: every depth-d member is encoded by a word of d
coordinates, each with at most floor((d + log_2 x)/2) + 4 values, and
the bound is the crude product. The encoding is exact -- the word
(trunk index, exponent sequence) determines the member -- so the slack
is entirely in the per-coordinate count: most words decode to values
far above x (the climb bound w_i <= 2^{d-i} x is tight only for chains
that double at every step), and admissible exponent sequences are
constrained by the running values, not independent. Sharp per-depth
asymptotics for #(A_d intersect [1, x]) -- or even the right base of
the polynomial -- would come from counting admissible words weighted by
the value they decode to.

**What opening it would take.** A consumer: a composition that needs more than
"polylog per fixed depth" -- for instance, a depth-window density computation in
the
[[research/g2_divergence/c1/anchored_ray_family_l56/doors/depth_uniform_anchor_control/_index|depth_uniform_anchor_control]]
program whose constants matter. Until one exists, the crude bound is preferred
exactly because its d-dependence is explicit and its proof is a five-line
encoding argument -- sharpness would only improve the constant c in (e), and
nothing downstream depends on c.
