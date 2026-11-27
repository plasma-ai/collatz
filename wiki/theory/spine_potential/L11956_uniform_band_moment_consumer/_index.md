---
name: theory/spine_potential/L11956_uniform_band_moment_consumer
desc: "A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence."
tags: []
sources: []
id: L11956
statement: |
  For the positive shortcut Collatz map, put B_K=[2^K,2^(K+1)),
  lambda_t(E)=3^o_t(E)/2^t and u_t(K)=2^(-K)sum_(E in B_K)lambda_t(E)^q.
  Fix q>0. If u_t(K)<=U<infinity for all K,t>=0, every orbit repeats,
  and its first repetition index and largest value are at most
  C_(q,U) E^(6(1+q)/(5q)). In particular L529 follows.
  Moreover, L529 is equivalent to sup_t u_t(K)<infinity for each fixed K;
  this equivalence supplies no bound uniform in K.
status: proved
tier: 0
lean: Collatz.L11956.claim
depends_on: [L529]
created: 2026-10-29T07:10:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L11956_uniform_band_moment_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11956_uniform_band_moment_consumer/_proof|_proof]]: Complete author argument for L11956 at its stated scope.

***

**Standing.** Proved, author tier 0. The declaration named in the `lean:`
field, `Collatz.L11956.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); the
Lean proof uses [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]'s
statement module for the divergence notion. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, so
the tier stays as recorded.

The complete argument is [[theory/spine_potential/L11956_uniform_band_moment_consumer/_proof|the author proof]].

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
