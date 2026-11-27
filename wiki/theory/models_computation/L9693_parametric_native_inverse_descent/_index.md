---
name: theory/models_computation/L9693_parametric_native_inverse_descent
title: "L9693: a complete parametric inverse descent constructor"
desc: "Four positive-word rules give strict rational inverse height descent for every mixed closed cover, with a separate exact ordinary-integrality condition."
tags: []
sources: []
id: L9693
statement: "Let P,Q be nonempty positive exponent words, k>=0 and r>=2 integers, A=PQ, B=A^k Q, L=A^r B and H=AB. Write F_A(x)=a x+b, F_B(x)=c x+d and assume a>1 and ac<1. On every mixed cyclic L/H word w with D_w>0, assign state 0 after L and state 1 after H. The output rules (0,L)->(P A^(r-1) Q B,0), (0,H)->(AA,1), (1,L)->(A^(r-1) BB,0), (1,H)->(BA,1) define a positive word v of the same type, with strictly greater whole rational maximum. With S=sum_(i=0)^(r-2) a^i, K=a^2 c^2 S-ac+1, the cut maps H_s(x)=mu_s x+delta_s are mu_0=K/(a^2 c S), mu_1=K/(a c^2 S), delta_0=b((c-1)/a-1/(a^2 S))+d(1/a-1/(a^2 c S)), delta_1=b(1-1/(a c S))-d/(a c^2 S). Their inverses have integer coefficients divided by C, the reduced numerator of K, with gcd(C,6)=1. If the image cycle v is ordinary, its decoded preimage w is ordinary iff one inverse cut is integral; gcd(C,D_w)=1 is sufficient. In that case inverse decoding strictly lowers the whole maximum. If E(w)<2|w| the ordinary preimage is nonterminal. No universal source-cover or resonant-integrality assertion is made."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:45:22Z
---

# L9693: a complete parametric inverse descent constructor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9693_parametric_native_inverse_descent/_proof|_proof]]: An affine normalization gives four explicit word rules; a common terminal segment gives strict whole-height comparison; inverse denominators isolate integrality.

***

The [_proof.md](_proof.md) gives all four positive-word identities and
compares every preimage production with an actual image segment. The
strict inequality needs no integer lower bound. Ordinary integrality is
an additional condition on the inverse, not a consequence of height.

This supplies one class of closed decoders for the
[[research/models_computation/native_offset_descent/inverse_covers/_index|least-whole-height strategy]].
The coefficient formulas permit source-dependent choices of P,Q,k,r;
they do not prove that such a choice exists for every ordinary source.

**Standing.** Author-recorded tier 0, with no independent or formal
verification. The complete conditional theorem leaves the universal
cycle-exclusion target open.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/inverse_covers/evidence/main.py

The [[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|exact evidence checks the four identities, the height identity and conductor coefficients]]
on explicit parameter families and closed rational witnesses. The
all-parameter proof is algebraic, not an extrapolation from those checks.

## Roadmap

The stated conditional construction has no remaining author-proof gap.
[[research/models_computation/native_offset_descent/inverse_covers/limits|Global image coverage and inverse residues at conductor primes]]
remain open. A universal supplier would be equivalent to nonterminal
ordinary cycle exclusion, not a separately verified weaker keystone.
