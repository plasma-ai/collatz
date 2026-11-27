---
name: theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor
title: "A boxed predecessor floor supplies first-exit pressure"
desc: "A boxed predecessor floor supplies first-exit pressure."
id: L5400
statement: "For T(n)=n/2 on even n and (3n+1)/2 on odd n, theta=41/64 and c=236623599/222935164968095780060, every b=2 mod 3 and real x>=64b satisfy K_b(x)>=c(x/b)^theta, where K counts distinct starts reaching b with the entire path at most x. If b exits integer height A>=64b+1 at a_A then Phi_A(a_A)>=c((A-1)/b)^theta. Along an unbounded orbit one can fix such b, so a uniform bound max Phi_A=O(A^rho), rho<theta, on any unbounded set of integer heights implies boundedness of every positive integer orbit. The same implication holds for max R_A=O(A^rho), where R counts odd starting integers."
status: proved
tier: 0
lean: Collatz.L5400.claim
depends_on: ["L149", "L52", "L40"]
created: 2026-10-26T17:05:24Z
updated: 2026-11-23T16:45:28Z
---

# A boxed predecessor floor supplies first-exit pressure

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_proof|_proof]]: Exact argument and scope for the claim.

***

Use the shortcut map \(T\). Let \(K_b(x)\) count positive integers
\(n\le x\) admitting a path to \(b\) all of whose values are at most \(x\).
For \(1\le n<A\), let \(\tau_A(n)\) be its first time at least \(A\),
if finite, and define

\[
\Phi_A(a)=\#\{n<A:T^{\tau_A(n)}n=a\},\qquad
R_A(a)=\#\{n<A:n\text{ odd},\ T^{\tau_A(n)}n=a\}.
\]

All starts are positive integers and each is counted once. The support is
\(A\le a<3A/2\). Exiting paths have at most \(A-1\) steps; a path
repeating an internal vertex remains in a cycle below \(A\).

Set \(\theta=41/64\) and
\(c=236623599/222935164968095780060\). Then

\[
K_b(x)\ge c(x/b)^\theta\quad(b\equiv2\pmod3,\ x\ge64b).
\]

The dependency is the box construction inside
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]],
at its retained tier 0, specifically its proof's class bound (4.1) and
Steps A and D--F. Its unrestricted theorem statement alone is insufficient.
No larger published exponent is imported into the box count.


**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L5400.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); the Lean
proof uses the box construction of L149 (its Lemma H4 and certificate
`cert_large`) with the box sets of L52 and the designated children of L40
beneath it. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as recorded.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
