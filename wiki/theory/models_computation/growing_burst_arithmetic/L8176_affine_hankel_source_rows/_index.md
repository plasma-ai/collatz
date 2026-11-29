---
name: theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows
title: "L8176: Hankel determinants retain affine dependence on the original source"
desc: "Hankel determinants retain affine dependence on the original source."
tags: []
sources: []
id: "L8176"
statement: "For complete bursts of a positive odd original n_0, write n_t+1=2^{k_t}v_t, e_t=v_2(3^{k_t}v_t-1), K_t=sum_{j<t}k_j, a_t=sum_{j<t}(e_j+k_{j+1}), V=v_0, and q_t=sum_{j<t}(2^{e_j}-1)2^{a_j}/3^{K_{j+1}}. Then W_t=V+q_t=2^{a_t}v_t/3^{K_t}. For r>=1 and b>=0 the polynomial D_{r,b}(X)=det(X+q_{b+i+j})_{0<=i,j<r} has degree at most one. Write D=AX+B. If D is not identically zero, let m be the least common denominator of A,B, g=gcd(mA,mB)>0, (a,c)=(mA/g,mB/g), eta=gcd(a,a+2^{k_0}c), and L(n)=(a/eta)n+(a+2^{k_0}c)/eta. Then m is a power of three, eta is a power of two, and L is a primitive integer row. Set nu=min_pi sum_{i<r} a_{b+i+pi(i)} and H=|a/eta|+|(a+2^{k_0}c)/eta|. If D(V) is nonzero, then v_2(L(n_0))>=nu+k_0-v_2(g)-v_2(eta) and 2^{v_2(L(n_0))}/H<=n_0. Thus the source exponent is one at every determinant order; no unbounded precision-minus-height gain is asserted."
status: "proved"
tier: 0
lean: Collatz.L8176.claim
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-11-24T18:27:42Z
---

# L8176: Hankel determinants retain affine dependence on the original source

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_proof|_proof]]: Author proof with all source, content and height qualifications.

***

For complete bursts of a positive odd original n_0, write n_t+1=2^{k_t}v_t, e_t=v_2(3^{k_t}v_t-1), K_t=sum_{j<t}k_j, a_t=sum_{j<t}(e_j+k_{j+1}), V=v_0, and q_t=sum_{j<t}(2^{e_j}-1)2^{a_j}/3^{K_{j+1}}. Then W_t=V+q_t=2^{a_t}v_t/3^{K_t}. For r>=1 and b>=0 the polynomial D_{r,b}(X)=det(X+q_{b+i+j})_{0<=i,j<r} has degree at most one. Write D=AX+B. If D is not identically zero, let m be the least common denominator of A,B, g=gcd(mA,mB)>0, (a,c)=(mA/g,mB/g), eta=gcd(a,a+2^{k_0}c), and L(n)=(a/eta)n+(a+2^{k_0}c)/eta. Then m is a power of three, eta is a power of two, and L is a primitive integer row. Set nu=min_pi sum_{i<r} a_{b+i+pi(i)} and H=|a/eta|+|(a+2^{k_0}c)/eta|. If D(V) is nonzero, then v_2(L(n_0))>=nu+k_0-v_2(g)-v_2(eta) and 2^{v_2(L(n_0))}/H<=n_0. Thus the source exponent is one at every determinant order; no unbounded precision-minus-height gain is asserted.

## Standing and verification

The [complete argument](_proof.md) is author-recorded, tier 0. The declaration
named in the `lean:` field, `Collatz.L8176.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent review is
claimed; the tier stays as recorded.


The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/_index|shared exact evidence]] checks finite native instances, full coefficients and the stated control failures. It does not establish an infinite-orbit estimate by enumeration. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/main.py
```

## Roadmap

The stated proposition is proved at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|source Hankel sketch]] records its role and the remaining original-height estimate. This result does not prove L529.
