---
name: theory/spine_potential/paid_excursion/L11410_arbitrary_width_residue_barrier/_proof
title: "L11410: Proof"
desc: "The periodic character products retain their residual divisibility at every finite width, including their superexponential odd-primary cost."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11410: Proof

***

The hypotheses and construction are exactly the fixed-base family in
[[theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier/_index|L11402]].
There Q(z)=Q_0(z^ell), deg Q=D, and every shifted periodic generating
function is proper with this denominator. Thus the residual numerator
has degree <D. Its first D-1 coefficients vanish, so it is s z^(D-1).
This argument makes no restriction on the degree of c.

In the Laurent quotient by Q the numerator identity is

    N(z)c(z^-1)=s z^(D-1) mod Q(z).

L11402 proves N(z)=b A_ell(z) mod(z^ell-1), where A_ell is the
symbol of its invertible character circulant C and b is an integer.
Since z^ell-1 divides Q, this makes s times a coordinate vector an
element of C Z^ell. All coordinate classes have order D_C; hence
D_C divides s. If s=0 the entire residual vanishes. Otherwise the
binary alphabet gives |s|<=delta(c).

To identify the two-primary part, ell is odd, so Z_2^ell splits as
its constant line and its sum-zero submodule. Both are C-invariant.
The constant eigenvalue is k=(ell+3)/2. The mod-2 kernel of C is
exactly the constant line, as proved in L11402; its restriction to
the sum-zero submodule is therefore invertible over Z_2. Each
coordinate projects to 1/ell times the constant vector, a unit
multiple, so its cokernel order has two-valuation nu_2(k).
The determinant has the same valuation. Removing this O(log ell)
contribution from L11402's order lower bound of order ell log ell
leaves log(oddpart(D_C))/M tending to infinity for fixed base periods.

Thus no arbitrary-width non-annihilator from this family can satisfy
delta(c)<p^M eventually, for any fixed p. Even the full formal
two-adic valuation does not repair a residue-only price. For q=2^a,
p odd and d=p-q, the periodic formal state evaluation is

    -(d/p)s(q/p)^M/Q(q/p),

of valuation aM+nu_2(s), since Q(q/p) is a two-adic unit. Its
normalized tail price is at least

    delta(c)/(p^M 2^nu_2(s)) >= oddpart(D_C)/p^M.

This is a formal periodic comparison, not new integer admission of
a positive source. In particular it does not rule out positive
global annihilators, source-conditioned subsequences, or all finite
sign-certified constructions. The same residual identity applies to the
smaller test product with ell=13 and base period 3:
D=39, M=38 and D_C=1256=8*157. Complete kernels at widths
76,114,152 verify the next-row image is contained in 8Z.
