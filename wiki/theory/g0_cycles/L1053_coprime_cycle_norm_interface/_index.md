---
name: theory/g0_cycles/L1053_coprime_cycle_norm_interface
desc: "Full cycle divisibility implies the normalized norm bound in coprime cells."
tags: []
sources: []
id: L1053
statement: "Let e_i>=1, K=len(w), A=sum(e_i), gcd(A,K)=1, Delta=2^A-3^K nonzero, E_i=sum_{j<i}e_j, alpha^K=2 with alpha positive, R=Z[1/2][alpha], beta=alpha^A-3, F=sum_i alpha^(K E_i-Ai), and rho=sum_i 3^(K-1-i) 2^E_i. Then R/(beta) is Z/Delta Z and Delta divides rho iff F is in beta R. For any h,g in R and nonzero f=hF+beta g=sum_{j=0}^{K-1} f_j alpha^j, normalize f*=alpha^(-v)f with v=min_j(K v_2(f_j)+j). If Delta divides rho, then f* has integer coefficients and odd constant, and |Delta| divides |Norm(f*)|, with |Delta|<=odd_part(|Norm(f)|)=|Norm(f*)|<=E(f)^(K/2), E(f)=4^(-v/K) sum_j f_j^2 4^(j/K). Moreover F/beta=sum_i x_i alpha^(K E_i-Ai), where x_i are the rational periodic odd values; integer normalized quotient coefficients are exactly full orbit integrality."
status: proved
tier: 0
lean: Collatz.L1053.claim
depends_on: []
created: 2026-10-24T10:53:50Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L1053_coprime_cycle_norm_interface

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_proof|_proof]]: Argument and exact scope for L1053.

[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/evidence/_index|evidence/]]: Exact executable author evidence for L1053.

***

The norm estimate is a rigorous interface for a proposed carry
certificate. It consumes full divisibility, but does not construct a nonzero
representative of sufficiently small norm or energy.

**Standing.** Author-recorded, tier 0; no claim about the maximal order of
the number field is needed. All work uses the explicitly defined order
$\mathbb Z[1/2][\alpha]$. The declaration named in the `lean:` field,
`Collatz.L1053.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded.

**Domain and controls.** The assumption $\gcd(A,K)=1$ is substantive.
The inequality is insensitive to the sign of the orbit and is consistent
with negative 3x+1 and positive 5x+1 controls (using their respective
$\beta$). Their computed norms are retained in the evidence.

Read [_proof.md](_proof.md) and run [the exact checks](evidence/_index.md).
[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056 refutes the unrestricted small raw norm supplier]];
that refutation concerns rational candidates, not the integrality hypothesis.

## Roadmap

The interface is proved at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]] records the missing
integrality-specific carry rule, nonzero remainder, size bound, and
separate noncoprime-cell treatment.
