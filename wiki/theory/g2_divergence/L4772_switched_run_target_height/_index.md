---
name: theory/g2_divergence/L4772_switched_run_target_height
title: "Exact target height at switched run centres"
desc: "At either run-centre switch, the moving target loses exactly a factor nine and retains the full accumulated ternary height."
tags: []
sources: []
id: L4772
statement: |
  Let w be a nonempty word over {2,3}, T=sum(d+1), O=sum d, and
  E(empty)=0, E(vd)=3^d E(v)+2^(T(v)+d). Choose d in {2,3} different
  from the last symbol of w. Put (q,e)=(1,4) if d=2 and (11,8) if d=3,
  B_w=-7*3^O+22E, and Y=q B_w+22e*2^T. Then Y is positive,
  v_2(Y)=0, v_3(Y)=2, and q*3^O<=kappa(Y)=Y/9<=9q*3^O,
  where kappa(h)=abs(h)/(2^v_2(h)*3^v_3(h)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:06:33Z
---

# Exact target height at switched run centres

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4772_switched_run_target_height/_proof|_proof]]: The last block gives exactly two factors of three; an invariant real centre interval gives the full height bounds.

***

**Standing.** Elementary author proof, tier 0. No independent examination is claimed.

The [proof](_proof.md) is uniform in the whole word. At an actual cut of
Z_N=7(3^N-1)/22, it describes the target in
[[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|the paid periodic comparison]],
when the centre is that of the next constant-depth run. It is a statement
about these two centres, not an obstruction to every choice of centre.

## Roadmap and verification

The stated identity and bounds are proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/zero_lifts|continuation]] explains why this coprime reduction alone
does not pay the accumulated target height. Global target comparisons,
uniform run cost and unrestricted H2 coverage remain open.
Run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/evidence/_index|finite word and original-source checks]];
their role is to test the formulas and controls, not establish an asymptotic bound.
