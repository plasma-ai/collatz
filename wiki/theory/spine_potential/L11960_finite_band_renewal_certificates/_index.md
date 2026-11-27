---
name: theory/spine_potential/L11960_finite_band_renewal_certificates
desc: "Exact radical enclosures certify the complete small-band base, FF for band 9, and three paid delayed reset boundaries."
tags: []
sources: []
id: L11960
statement: |
  For q=1/4, Base(8): sup_(0<=K<=8,t>=0)u_t(K)<=9/8.
  FF(9,9/8) holds at every future s>=0 and (9/8)kappa^9<9/10.
  For the raw dyadic reset cost C0(K,b) of L11965, the pairs
  (K,b)=(9,84),(12,100),(14,127) have C0(K,b)<9/10 and
  u_t(K)<=9/8 throughout 0<=t<=K+b.
  Their largest images at K+b are 433,3349,3644, respectively.
  In particular Base(9)<=9/8. No universal band bound is asserted.
status: proved
tier: 0
depends_on: ["L11963", "L11965"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11960_finite_band_renewal_certificates

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11960_finite_band_renewal_certificates/_proof|_proof]]: Complete author argument for L11960 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11960_finite_band_renewal_certificates/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]]: The exact signed defect retains both complete futures; a same-time domination boundary pays every later comparison.
- [[theory/spine_potential/L11965_delayed_band_renewal_consumer/_index|L11965]]: An explicitly paid positive remainder of the transported signed defect yields a delayed renewal with both clocks earlier than the target.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
