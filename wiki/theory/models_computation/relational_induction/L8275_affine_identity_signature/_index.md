---
name: theory/models_computation/relational_induction/L8275_affine_identity_signature
desc: "Finite convergence signatures decide the existence of native affine word identities and exclude a complete specified rung bank on an ordinary original."
id: L8275
statement: "For a positive integer v reaching 1 under the shortcut 3x+1 map, let tau(v) and kappa(v) be its first hitting time and number of odd steps to 1, and put s(v)=2*kappa(v)-tau(v). Let X(z)=a*z+b and Y(z)=c*z+d have positive rational slopes, a/c=3^p*2^q with integers p,q, and positive integer values x,y at z0, both reaching 1. There exist finite words F,G native at x,y for which T_F(X(z))=T_G(Y(z)) identically in z if and only if s(y)-s(x)=2p+q. The defect s(y)-s(x)-2p-q is unchanged by native advancement or a fixed affine incoming prefix on either side. For the full native original specified in the proof, the source X=3^5*w-1 and every Y_delta=3^(5-delta)*w-1, 1<=delta<=5, have defect -193. The genuine top-bit pair has defect -150. Thus none of these parameterized pairs admits such an identity through that original. This does not exclude guarded singleton equalities or a differently chosen smaller head."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:51:37Z
---

# theory/models_computation/relational_induction/L8275_affine_identity_signature

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8275_affine_identity_signature/_proof|_proof]]: The orbit-signature criterion, its invariance, and an exact full-source obstruction with a paid repair.

***

The [proof](_proof.md) is author-recorded at tier 0. It assumes finite
convergence certificates for both values when using the signature test.
It cannot provide a missing source certificate or a global termination
argument.

The ordinary original retains the full source word, its genuine smaller
top-bit head, and the unchanged original price. Its first descent occurs
at clock 1097, so the identity obstruction is not an uncovered integer
or a counterexample to convergence.

[[research/models_computation/relational_induction/original_price_clauses/phase_completion/_index|The completion analysis]]
gives the explicit price repair and the scope of the remaining gap.
Its [shared executable evidence](../../../../research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence/_index.md)
checks all finite certificates and the repaired native guard.

## Roadmap

The criterion and stated obstruction are complete at author standing.
The full finite-input calculus may use other heads or arithmetic guards
which force a singleton. Its coverage and global trace remain open.
