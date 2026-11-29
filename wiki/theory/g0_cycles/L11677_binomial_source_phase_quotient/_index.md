---
name: theory/g0_cycles/L11677_binomial_source_phase_quotient
desc: "Every nonidentity binomial of a primitive raw prefix carry has an exact nonzero source-phase quotient retaining the full divisor."
tags: []
sources: []
id: L11677
statement: |
  Let w be a primitive positive exponent word of length K and sum A, let m>=3 be odd, D=2^A-m^K, C=sum_i m^(K-1-i)2^P_i, g=gcd(abs(D),C), and d=D/g. Let X_i be its positive odd native cycle, X_0=C/g. In Z[Z^2/Z(K,A)] put F=sum_i[(i,P_i)] and N=([(ell,s)]-1)F for 0<=ell<K and (ell,s)!=(0,0). N is formally nonzero. In any rotated clock window let l=K-ell, let T be the sum of the final ell exponents, b=s-T, and let a_* and k_* be the least exponent and greatest clock of its surviving terms in rotated coordinates. With alpha=a_*-min(0,b), beta=K-1-k_* and V=2^max(b,0)X_l-2^max(-b,0)X_0 in that rotation, alpha,beta>=0 and the cleared numerator equals g*V/(2^alpha*m^beta), a nonzero integer. The denominator divides V. For m=3, core6(Nhat)=g*core6(V).
status: proved
tier: 0
lean: Collatz.L11677.claim
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L11677_binomial_source_phase_quotient

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11677_binomial_source_phase_quotient/_proof|_proof]]: Every nonidentity binomial of a primitive raw prefix carry has an exact nonzero source-phase quotient retaining the full divisor.

***

**Statement.** Let w be a primitive positive exponent word of length K and sum A, let m>=3 be odd, D=2^A-m^K, C=sum_i m^(K-1-i)2^P_i, g=gcd(abs(D),C), and d=D/g. Let X_i be its positive odd native cycle, X_0=C/g. In Z[Z^2/Z(K,A)] put F=sum_i[(i,P_i)] and N=([(ell,s)]-1)F for 0<=ell<K and (ell,s)!=(0,0). N is formally nonzero. In any rotated clock window let l=K-ell, let T be the sum of the final ell exponents, b=s-T, and let a_* and k_* be the least exponent and greatest clock of its surviving terms in rotated coordinates. With alpha=a_*-min(0,b), beta=K-1-k_* and V=2^max(b,0)X_l-2^max(-b,0)X_0 in that rotation, alpha,beta>=0 and the cleared numerator equals g*V/(2^alpha*m^beta), a nonzero integer. The denominator divides V. For m=3, core6(Nhat)=g*core6(V).

**Standing.** Author-recorded proved statement, tier 0. The declaration
named in the `lean:` field, `Collatz.L11677.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent review is retained, so the tier stays as recorded.

The [proof](_proof.md) covers every gcd(K,A), either sign of d,
arbitrary positive exponents and every clock window. The full pair coordinate
is retained. The conclusion does not extend to arbitrary multipliers Q.
Ordinary admission at m=3,d=1 still requires a separate strict size bound.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/phase_admission/evidence/_index|shared exact replay]] states its finite coverage and limitations.

## Roadmap

The stated result has no remaining proof obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_admission/_index|whole-source sketch]] records the unresolved source-selection theorem.
