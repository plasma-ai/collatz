---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/digit_potentials
title: "Exact failures of finite digit potentials"
desc: "Retained rational countercertificates defeat specified carry and additive binary statistics; a fitted two-plane function also has a literal exact-power failure."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# Exact failures of finite digit potentials

***

These counterexamples decide the displayed potential ansatzes, not every
finite-state or nonlinear construction. Every late witness retains a fixed
ordinary root R and an accepted prefix of time at least bit_length(R).

## Carry state

The proposed V(z)=c*log_2 z+h(3^O*R modulo 2^j), c>=0, j<=6,
cannot satisfy V(z)-V(f_d(z))>=d+1 on every such late edge. Take

```text
R=906522348200680, prefix 3333333332233, T=50, O=37,
z=362547701837884220, f_2(z)=407866164567619748.
```

Both endpoints are in D. Since v_2(R)=3, the carries before and after
the depth-two edge agree modulo 64 and every smaller power of two,
whereas the logarithm increases. For the simpler state z modulo q,
the family z=64qN-4, f_2(z)=72qN-4 gives accepted equal-state loops;
that family alone does not impose the late-source premise.

## Additive whole-word statistics

Pad the binary expansion by j-1 zeros at each end and let c_p(z) count
overlapping width-j patterns. For

```text
V(z)=c*log_2 z+sum_p w_p*c_p(z), c>=0,
```

signed w fail at widths 1 through 6 on single accepted edges. The retained
certificates have positive rational weights alpha_i and
sum_i alpha_i*(c(z_i)-c(y_i))=0 with positive total time. Equal-count
examples include 220 to 248 at width one and 34600 to 58388 at width five.
Because y_i>z_i, the additional logarithmic term cannot repair the summed
inequality.

The same conclusion holds using only late edges: individual equal-count
examples suffice at widths 1,2,3, and exact positive dependences cover
widths 4,5,6. Two accepted blocks also have a width-six positive dependence
for arbitrary signed w. For four accepted blocks the retained certificate
has a componentwise nonpositive sum, which rules out nonnegative w;
it does not rule out arbitrary signed w at that horizon. The latter need
an additional lower-bound argument if used as a terminating potential.

The assets digit_edges.json, late_digit_edges.json and
amortized_digit_edges.json contain the rational supports, source prefixes
and ordinary endpoints. The checker reconstructs 165 witness rows, 127
with late prefixes, independently counts their binary windows by integer
shifts, and verifies each zero or nonpositive vector and positive charge.
No linear-programming solver is required to check these obstructions.

## A nonlinear repair and its exact failure

Consider the maximum of two nonnegative width-six linear functions of the
same count vector. The retained two_planes.json gives the exact rational
coefficients, with maximum 28828792404/89283083<323. It satisfies all
180 retained feature constraints in fit_constraints.json. This is a finite
coefficient fit, not a universal theorem. Of the 23 additional power-feature
constraints, eight have negative margin; the checker independently
reconstructs the first failure as an ordinary integer:

```text
a=18716, Z=7*(3^(3a+2)-1)/22, accepted future 2222,
V(Z)-12-V(f_2^4(Z))<0.
```

The full past is 3^a2, of time 74867; its fixed original root is
(28*16^a-8)/11, of bit length 74866. Thus the failure satisfies the
late-source premise and retains the exact original power. The remaining
stored feature constraints are checked as rational coefficient inequalities;
they are not used as an independent reconstruction of every large input.
The whole class of pairs of width-six planes remains open. An inconclusive
feasibility search cannot turn failure of these coefficients into a class
obstruction.

For the signed cycle z=4 the four-block fitted margin is -12. All three
four-block subsegments of the literal quinary prefix fail the fitted drift,
and their starting times 0,4,8 are smaller than the root's bit length 24.
The two fixed nonpowers have no four-block window after their original
input lengths are exhausted. These controls therefore do not certify the
late-source hypothesis or any claimed infinite-orbit exclusion.
