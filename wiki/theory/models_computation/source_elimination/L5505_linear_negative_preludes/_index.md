---
name: theory/models_computation/source_elimination/L5505_linear_negative_preludes
desc: "A linear-length native negative preimage compiler controls one ternary residue and avoids one higher lift."
tags: []
sources: []
id: L5505
statement: "Let q>=2, let U be a unit residue modulo 3^q, let F be a residue modulo 3^(q+1) reducing to U, and let P>=7q+9 satisfy 2^(-P)*U=1 modulo 3. There exists a word W over O(x)=(3x+1)/2 and E(x)=x/2, of length P, with exactly q letters O, first letter O, no factor OO and a final E-run of odd length at least 3, whose affine preimage xi=N_W/3^q of -1 has native rational parity word W and satisfies N_W=U modulo 3^q and N_W!=F modulo 3^(q+1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:38:33Z
---

# theory/models_computation/source_elimination/L5505_linear_negative_preludes

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5505_linear_negative_preludes/_application|_application]]: Original-size and precision guards, repaired integer centers, and the separate small-order fallback.

[[theory/models_computation/source_elimination/L5505_linear_negative_preludes/_proof|_proof]]: A digit-by-digit construction with a separated finisher and an exact native inverse word.

[[theory/models_computation/source_elimination/L5505_linear_negative_preludes/evidence/_index|evidence/]]: Exact native compiler panels and explicit qualification counterexamples.

***

The [proof](_proof.md) gives a constructive all-order digit invariant.
The [evidence](evidence/_index.md) checks exact numerator residues and native
rational paths. The result has author standing only.

The [guarded application](_application.md) substitutes this word into
[[theory/models_computation/source_elimination/L5504_negative_prelude_suppliers/_index|L5504's original-label construction]].
It retains its size, positivity and actual binary-depth conditions.
The present statement consumes no result from L5504; that link is an
application, not a premise.

## Roadmap

The compiler theorem is proved. A least admissible length need not qualify
for a fixed original. The [recursive construction](../../../../research/models_computation/recursive_source_guards/_recycled_compilers.md)
separates this local word theorem from fixed-original coverage.
