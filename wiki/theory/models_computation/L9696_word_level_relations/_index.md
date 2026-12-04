---
name: theory/models_computation/L9696_word_level_relations
title: "L9696: exact word-level congruences at every type"
desc: "A two-generator congruence includes nonprimitive types, while the primitive relation identifies mechanical words and rules out exactly two level changes."
tags: []
sources: []
id: L9696
statement: "For a positive exponent word of type (n,E), n<E<2n and D=2^E-3^n>1, write d=gcd(n,E), m=n/d, e=E/d, choose alpha*m+beta*e=1, and set z=2^e*3^(-m), t=2^alpha*3^beta modulo D. Then z^d=1, t^m=2*z^(-beta), t^e=3*z^alpha. Rotate at a minimum of m*A_j-e*j and write m*A_j-e*j=rho_j+m*k_j with 0<=rho_j<m and k_j>=0; eta_j=(j+beta*rho_j)/m is integral. The full numerator N is congruent to the unit t^(e(n-1))*z^(-alpha(n-1)) times Q=sum_j 2^k_j*t^rho_j*z^eta_j. Thus D|N iff Q=0 modulo D. If d=1, this reduces to N=t^(E(n-1))*P(t), P=sum_(i<n)2^k_i*t^i, and (t-1)P=sum_i c_i*t^i, with c_0=2^(k_(n-1)+1)-1 and c_i=2^(k_(i-1))-2^k_i for i>0. Here t-1 is a unit, exactly one nonzero c_i occurs precisely for a mechanical word, and exactly two never occur. Primitive mechanical numerators are coprime to D; a d-fold repeated mechanical word instead has reduced denominator 2^e-3^m and gcd(N,D)=D/(2^e-3^m)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-29T14:11:15Z
---

# L9696: exact word-level congruences at every type

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9696_word_level_relations/_proof|_proof]]: Termwise substitution proves the two-generator identity, and level validity proves the primitive low-complexity classification.

***

The [_proof.md](_proof.md) gives the termwise identity and the exact
repeated-word correction.

**Standing.** Author-recorded tier 0. These are exact languages for the
integrality condition. They do not exclude general nonmechanical ordinary
cycles or prove any unbounded lower bound on level-change complexity.

## Verification

The [[research/models_computation/native_offset_descent/closed_decoders/evidence/_index|all-word finite congruence checks and repeated mechanical witness]]
cover all 7,835 positive words with $3\leq n\leq8$ and
$3^n<2^E<4^n$. The proof covers all stated types.

## Roadmap

The identities are proved. The
[[research/models_computation/native_offset_descent/closed_decoders/arithmetic_limits|failed uniform norm bound]]
does not exclude the exact ordinary subdomain; a genuinely stronger
integrality estimate is still missing.

[[theory/models_computation/L9723_three_jump_exclusion/_index|The three-jump exclusion]]
uses the reversed primitive phase orientation to obtain an interval
normal form and a conductor-versus-norm comparison. It excludes ordinary
integrality at coprime types with exactly three jumps; it does not extend
the general two-generator identity to a universal ordinary exclusion.
