---
name: theory/spine_potential/L10868_joint_likelihood_consumer
desc: "A fixed original-source moment through 28 un-killed actual windows would imply no divergent positive orbit."
tags: []
sources: []
id: L10868
statement: |
  Use T,R,ell,gamma,w,B_H,W_H as in L10864. Define
  q(x)=(3/2)^o_ell(x)(x)/(5/4)^ell(x),
  A_G(z)=product_(i<G)q(R^i(z)), J_(H,G)=sum_(z in B_H)w(z)A_G(z).
  If J_(H,28)<=C W_H2^(H/4) on an infinite set S of band indices,
  with C independent of H, then all sufficiently large H in S have
  gamma(z)<=28 for every z in B_H, and L529 holds.
  If S contains all sufficiently large H, every positive orbit enters a
  fixed finite set and only finitely many positive cycles exist.
status: proved
tier: 0
depends_on: [L10851, L10864, L10866]
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10868_joint_likelihood_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10868_joint_likelihood_consumer/_proof|_proof]]: Author argument for L10868 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Dependency roles.** [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851 supplies the original-weight band and atom comparison]]. [[theory/spine_potential/L10864_higher_degree_finite_source_consumer/_index|L10864 supplies the forward-minimum argument on infinitely many bands]]. [[theory/spine_potential/L10866_exact_inherited_image_transfer/_index|L10866 supplies the exact inherited endpoint interval]].

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
