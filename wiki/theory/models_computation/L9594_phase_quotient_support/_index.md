---
name: theory/models_computation/L9594_phase_quotient_support
title: "L9594: integral phase quotients and full support of their differences"
desc: "The full cycle divisor is an ideal-membership condition, and distinct rational word cycles cannot differ in only a few weighted phase coordinates."
id: L9594
statement: "Let w start with 1, have length p and k ones at positions L_i, with 2^p>3^k, and let n_i be its odd rational unit-offset cycle phases. In R=Z[1/2][t]/(t^k-2^p), put C_w=sum_i 2^L_i t^(k-1-i) and V_w=sum_i 2^L_i n_i t^(k-1-i). Then (t-3)V_w=C_w, R/(t-3) is Z/(2^p-3^k), and C_w belongs to (t-3)R if and only if the cycle is an ordinary integer cycle. After any dyadic monomial normalizations, the difference of V polynomials of two distinct same-type cyclic word necklaces has all k coefficients nonzero. For distinct positive odd integers q,r, qV_v-rV_w cannot have two cyclically consecutive zero coefficients, so its support has size at least ceil(k/2). When gcd(p,k)=1, the equivalent height representation in O=Z[1/2][x]/(x^k-2), with delta_i=kL_i-pi, P_w=sum_i x^delta_i and U_w=sum_i n_i x^delta_i, satisfies (x^p-3)U_w=P_w, with the same full-integrality and full-support conclusions."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:56:09Z
---

# L9594: integral phase quotients and full support of their differences

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9594_phase_quotient_support/_proof|_proof]]: The odd-phase recurrence identifies the quotient, and one zero coordinate would identify the two rational periodic orbits.

***

**Standing.** Author-recorded proof. This is an explicit phase-coordinate
form of the height identity used by
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]],
with a support restriction on additive corrections. It supplies no smaller
integer cycle.

The [proof](_proof.md) retains the entire modulus and uses ordinary
integrality precisely when a rational phase with odd denominator is also
dyadic. The support restriction already holds for rational cycles; it
cannot distinguish a hypothetical nonterminal integer source by itself.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/phase_quotients|arithmetic tests and limits]]
retain a counterexample to ordering associate classes by height width,
the distinction between a norm and the required ideal, and a scalar repair.

## Verification

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence/main.py

The finite checks test both coordinate identities, noncoprime types,
full support, and exact scalar and unit certificates. They supplement the
general proof and confer no independent verification tier.

## Roadmap

- [x] Full-modulus phase quotient for every type.
- [x] Full support and the odd-scalar support bound.
- [ ] Supply a dense, decoded, capped correction from an arbitrary unit source.
