---
name: theory/g2_divergence/L4953_p5_displacement_rigidity
title: "P5 fixed-point strips and synchronous displacement rigidity"
desc: |
  L4953: Every P5 word has affine fixed-point parameter in [8/11,4]; this gives
  injective same-time displacement within a dyadic band, but fails for general shallow pd returns.
tags: []
sources: []
id: L4953
statement: |
  For a nonempty word W of depths two and three with one even step per
  block, write f_W(z)=M_W z+(M_W-1)h_W, where M_W=3^O/2^J>1.
  Then 8/11<=h_W<=4. If two such words U,V have the same multiplier,
  and ordinary P5 anchors a,p satisfy a-p=f_U(a)-f_V(p), then a=p.
  For every J>0 and dyadic band [2^b,2^(b+1)), b>=2, the map
  z -> T^J(z-1)+1-z is injective on starts whose next J shortcut steps
  form a complete P5 word. The bound h<=4 does not extend to all
  growing segments with shallow pd endpoints: the word (1,2,2,2)
  has J=11,O=7,E=4930 and h=4930/139, and maps z=4090 to 4370,
  whose x-coordinates 4089 and 4369 are both pd of depth one.
status: proved
tier: 0
depends_on: [L4954]
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# P5 fixed-point strips and synchronous displacement rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4953_p5_displacement_rigidity/_proof|_proof]]: L4953: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Dependency role.**
[[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|L4954 supplies the complete finite pd test]]
used to certify the two endpoints of the counterexample. The P5 strip and
injectivity arguments themselves are elementary and independent of that test.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/carry_transport|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The stated strip, injectivity, and counterexample are complete at author
standing. Applying rigidity to the full six-history equation requires an
unproved coherence or mixed-history counting argument.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
