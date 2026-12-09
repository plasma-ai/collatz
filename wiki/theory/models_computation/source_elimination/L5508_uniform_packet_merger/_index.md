---
name: theory/models_computation/source_elimination/L5508_uniform_packet_merger
desc: "A uniform packet merger pays the clock-64 original families at an earlier meeting."
tags: []
sources: []
id: L5508
statement: "For integers ell>=5,K>0 with 3 dividing n=8^ell*K-5 and Q=9^ell*K congruent to3662167 modulo2^23, put m=2^(2ell+4)*K-1 and R=rho(n)=n+1. Then rho(m)=m+1<R and T^(3ell+23)(n)=T^(2ell+27)(m)=(3^14*Q+3027169)/2^23, by the two literal words in the proof. If ell>=12 every source rank strictly before this meeting is at least R. Every ell>=5 has infinitely many positive K satisfying the guards."
status: proved
tier: 0
lean: Collatz.L5508.claim
depends_on: []
created: 2026-10-27T22:50:25Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5508_uniform_packet_merger

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5508_uniform_packet_merger/_proof|_proof]]: A uniform packet merger pays the clock-64 original families at an earlier meeting.

[[theory/models_computation/source_elimination/L5508_uniform_packet_merger/evidence/_index|evidence/]]: Exact native words, rank inequalities, original labels and complete positive control cycles.

***

For integers ell>=5,K>0 with 3 dividing n=8^ell*K-5 and Q=9^ell*K congruent to3662167 modulo2^23, put m=2^(2ell+4)*K-1 and R=rho(n)=n+1. Then rho(m)=m+1<R and T^(3ell+23)(n)=T^(2ell+27)(m)=(3^14*Q+3027169)/2^23, by the two literal words in the proof. If ell>=12 every source rank strictly before this meeting is at least R. Every ell>=5 has infinitely many positive K satisfying the guards.

The [proof](_proof.md) gives the complete argument; [executable evidence](evidence/_index.md) checks exact affine coefficients, guards and stated finite witnesses. Standing is author-recorded only (tier 0): the declaration named in the `lean:`
field, `Collatz.L5508.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded.

The [[research/models_computation/recursive_source_guards/_coverage_compiler|whole-source coverage sketch]] states the remaining global input and the scopes of the failed repairs.

## Roadmap

The stated uniform packet merger on clock-64 original families is closed at author standing (tier 0), with `Collatz.L5508.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Discharge the remaining global source-coverage input in [[research/models_computation/recursive_source_guards/_coverage_compiler|the whole-source coverage sketch]].
