---
name: theory/models_computation/L9588_threefold_height_carries/_proof
title: "Proof of L9588"
desc: "Three powers average to a power exactly in the equal or (a,a,a+2) cases; cyclic gap construction and invertibility modulo three pay the native transport."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# Proof of L9588

The q_j are 1 or 2 and sum to p0. Telescoping the chosen exponents gives
sum ell_j=3p0. Positivity of the ell_j therefore constructs the literal
word with one odd letter followed by ell_j-1 even letters at each gap.
Its height vector, before harmless common monomial normalization, has
coefficients 2^a_j in the basis of
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]].

Multiplication by y permutes the three copies of a fixed reduced height.
Their coefficient average is 2 for an unchanged fiber and also for a
modified fiber, because (1+1+4)/3=2. Thus (1+y+y^2)C=3C', where each
coefficient of C' is a power of two. A common monomial normalization
commutes with this equality and preserves the power property.

More generally, three dyadic powers average to a dyadic power exactly
when their exponents are all equal or, in some order, (a,a,a+2). To see
this, remove the least power. A unique least exponent makes the sum odd
and at least 5, so it cannot be 3 times a power of two. Two least
exponents give 2+2^d, which has the required form only for d=2. The
three-equal case is immediate.

D is coprime to 3. Reduce the native identity
(K-3I)(1+y+y^2)U=3sC' modulo 3. The determinant of K-3I is D up to sign,
so (1+y+y^2)U is divisible by 3 in every coordinate. Hence the averaged
phases are native. This uses the full D, not just its primitive factor,
and does not divide the native labels by s.

The target vector is invariant under y, so its odd gaps repeat every
k0 positions and its primitive length divides p0. Since p0 and k0 are
coprime, its primitive type is exactly (p0,k0). The source is primitive:
any repetition multiplicity would divide gcd(3p0,3k0)=3; multiplicity
three would force y-invariance, contradicted by a modified fiber. The
positive average has three distinct phase shifts, so L9586 makes every
target odd phase and its complete maximum strictly smaller than the
source maximum.

For the specified (46,29) instance the gap formula gives positive gaps.
Exact integer composition gives

    D=25191233797866452294221617288770376677557,
    S=13880151649108576383065730937673518751864993,
    gcd(D,S)=157,
    s=160453718457748103784851065533569278201,
    min(source)=30106598300793496803492053475460297504367,
    max(source)=199016709366209101122752185414299380403212,
    max(target)=132629728828383359292173125889833867126370.

The retained evidence reconstructs the word from the five chosen positions
and verifies these equalities, gcd(s,157)=1, min(source)>5s and every
phase. The factor 157 therefore comes from the source numerator; the
offset does not pay all of D. None of this forces such a fiber pattern
in a hypothetical unit source.
