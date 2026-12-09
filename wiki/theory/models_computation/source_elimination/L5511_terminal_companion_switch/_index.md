---
name: theory/models_computation/source_elimination/L5511_terminal_companion_switch
desc: "An infinite companion-deadline counterexample admits a fresh smaller-rank companion on an exact terminal guard."
tags: []
sources: []
id: L5511
statement: "Let N=181549864782+188286357654*j for integer j>=0, A=2N/3+2,K=(2^(N+6)+17)/3^23,n=2^30*K-5,m=2^27*K-5,R=n+1. These are positive integer labels with rho(m)<R. The first visit of m to1 is at N+33, while T^(N+36)(n)=3^A-10 and every source rank through N+36 is at least R. If j=18 modulo2^18, b=2*3^(A+2)-1 has rho(b)=2^(A+3)<R and T^(N+58)(n)=T^23(b)=(3^(A+13)+3522821)/2^22, with no strictly earlier source rank decrease. If j=262162 modulo2^19, the meeting endpoint is odd and also has rank greater than R. The signed switched boundary is delta_n-delta_b and weighted cost is at most256*(N+81)*4^-N."
status: proved
tier: 0
lean: Collatz.L5511.claim
depends_on: ["L5508", "L5510"]
created: 2026-10-27T22:50:25Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5511_terminal_companion_switch

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_proof|_proof]]: An infinite companion-deadline counterexample admits a fresh smaller-rank companion on an exact terminal guard.

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/evidence/_index|evidence/]]: Exact native words, rank inequalities, original labels and complete positive control cycles.

***

Let N=181549864782+188286357654*j for integer j>=0, A=2N/3+2,K=(2^(N+6)+17)/3^23,n=2^30*K-5,m=2^27*K-5,R=n+1. These are positive integer labels with rho(m)<R. The first visit of m to1 is at N+33, while T^(N+36)(n)=3^A-10 and every source rank through N+36 is at least R. If j=18 modulo2^18, b=2*3^(A+2)-1 has rho(b)=2^(A+3)<R and T^(N+58)(n)=T^23(b)=(3^(A+13)+3522821)/2^22, with no strictly earlier source rank decrease. If j=262162 modulo2^19, the meeting endpoint is odd and also has rank greater than R. The signed switched boundary is delta_n-delta_b and weighted cost is at most256*(N+81)*4^-N.

The [proof](_proof.md) gives the complete argument; [executable evidence](evidence/_index.md) checks exact affine coefficients, guards and stated finite witnesses. Standing is author-recorded only (tier 0): the declaration named in the `lean:`
field, `Collatz.L5511.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded.

**Dependency role.** [[theory/models_computation/source_elimination/L5510_double_packet_companion/_index|L5510 supplies the native head construction used in the proof]]. The Lean proof uses the Lean modules of L5510 for its prefixes, ranks and cylinder lemmas, and those of L5508 for its packet-phase and rank lemmas.

The [[research/models_computation/recursive_source_guards/_coverage_compiler|whole-source coverage sketch]] states the remaining global input and the scopes of the failed repairs.

## Roadmap

The stated companion-deadline counterexample and fresh terminal companion switch are closed at author standing (tier 0), with `Collatz.L5511.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Discharge the remaining global source-coverage input in [[research/models_computation/recursive_source_guards/_coverage_compiler|the whole-source coverage sketch]].
