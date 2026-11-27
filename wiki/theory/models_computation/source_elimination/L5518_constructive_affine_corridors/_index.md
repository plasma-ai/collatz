---
name: theory/models_computation/source_elimination/L5518_constructive_affine_corridors
desc: "Constructive merger cylinders for every compact affine pair and every finite power corridor, with original-rank admission at each finite ternary reserve."
tags: []
sources: []
id: L5518
statement: "For T(x)=x/2 on even integers and (3x+1)/2 on odd integers, every compact relation y=3^e*x+a/3^max(0,-e), e,a integers, admits equal-length native parity words giving an affine merger on a nonempty positive integer cylinder. With M=max(|a|,3^|e|) and B=bitlength(M), a constructive controller uses at most |e|*(B+1)+8B+3 letters. Consequently every finite chain of heads 3^k-1,3^(k-2)-1,...,3^(k-2h)-1, h>=1, has a binary exponent guard refining any prescribed odd class k=k0 mod2^b, b>=1, on which the heads meet at a finite common clock T with odd endpoint, for k>=2h+1. For each i>=2, choose r minimal with 2^(i+r)>3^i, g=2*ceil(r/2), and such a g/2-edge corridor. Its guard intersects k+1=3^(i-1) or2*3^(i-1) mod3^i in two infinite progressions. For k>=max(3T,g+1,5), w=(2^(k+1)-1)/3^i, R=2^i*w and n=R-1 have a literal merger with p=2^(k-g)-1 at original clocks k+i+1+T and k-g+T, with rho(p)<R/2 and no earlier source rank drop below R. The unchanged original atom 2^(-i)*w^(-2) has correction boundary delta_n-delta_p and weighted length below36*(k+1)^3*4^(-k), summable for one chosen corridor per i. These are selectable guarded families; neither native occurrence for a prescribed source nor extinction is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:57:54Z
---

# theory/models_computation/source_elimination/L5518_constructive_affine_corridors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_proof|_proof]]: An integer controller, compatible exponent refinements and an original-rank consumer with summable signed correction cost.

[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_qualification|_qualification]]: Exact finite-profile, cofactor and native-choice counterexamples separating controllable merger cylinders from fixed-original coverage.

[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/evidence/_index|evidence/]]: Exact checks of compact steering, positive CRT realizations, finite corridors and unchanged original-rank admission.

***

The [argument](_proof.md) replaces bounded corridor search with a terminating
integer controller. Its quantifiers concern the existence of a refinement,
not the native continuation of a fixed original. Standing is author-recorded.

The [evidence](evidence/_index.md) checks the compact identities, positive
integer realizations, five constructed corridors and the original-rank
consumer. The proof supplies the universal quantifiers.

## Roadmap

The stated existence and guarded-consumer claims are closed at author scope.
The [[research/models_computation/recursive_source_guards/_native_steering_gap|native steering analysis]]
retains exact counterexamples to replacing actual occurrence by selectable
descendants. The [[research/models_computation/recursive_source_guards/_coverage_compiler|whole-source sketch]]
still needs payment on the actual complementary branches and fixed-original
exhaustion; this theorem does not discharge either obligation.
