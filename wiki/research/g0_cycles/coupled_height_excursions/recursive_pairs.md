---
name: research/g0_cycles/coupled_height_excursions/recursive_pairs
desc: "A uniform cross-difference invariant closes recursive pair exclusions; an exact rational source separates that arithmetic from source coverage."
tags: []
sources: []
created: 2026-10-26T10:22:00Z
updated: 2026-10-26T10:22:00Z
---

# research/g0_cycles/coupled_height_excursions/recursive_pairs

***

The [two-run macro argument](two_run_macros.md) suggests regrouping complete
returns to cancel their forcing. An arbitrary regrouping may leave the
original problem in a small exceptional case. Two centered closure equations
remove that defect for a precisely specified recursive class.

## Preserved pair arithmetic

For chronological words U,V, write their maps as
$F(Y)=(pY+c)/q$ and $G(Y)=(sY+b)/r$, with the unreduced powers of three
and two in numerator and denominator. Put

$$\kappa(U,V)=c(r-s)-b(q-p).$$

Each operation

$$
(U,V)\longmapsto(U,UV),\ (U,VU),\ (UV,V),\ (VU,V)
$$

multiplies this cross-difference by one of $q,p,s,r$. Starting from A,B,
its part coprime to six is therefore always $K=111031013$. This invariant
controls all depths of the recursion, including pairs whose two maps both
contract. It does not require one expanding and one contracting block.

At a positive fixed point of $G^\ell\circ F^k$, let
$D=q^kr^\ell-p^ks^\ell>0$ and

$$E_k=(p^k-q^k)/(p-q),\qquad H_\ell=(r^\ell-s^\ell)/(r-s).$$

Ordinary integrality of that same fixed point implies both
$D\mid K E_k$ and $D\mid K H_\ell$. Thus it would imply
$D^2\le K^2E_kH_\ell$. The exponent bound for these macros gives
$E_kH_\ell<2^{8v/5}$, where v is the total number of physical steps.
Qualified L328 gives $D>3^v/(720v^{14})$. Exact exponential-tail
inequalities contradict these bounds for $v\ge240$.

No finite exception remains: when both powers are at least two, positivity
already forces $v\ge274$. When either power is one, the corresponding
geometric sum is one and $D\mid K$, while the same qualified measure and
a separate exact tail give $D>K$ for every possible $v\ge142$.
[[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109 states and proves the resulting uniform exclusion]].
This closes the numerator-saving and small-exception problems throughout
the recursive class, rather than on another isolated pair.

## Source coverage is a separate input

The word $AB^{12}AB^{14}AB^{16}$ gives a primitive positive rational
source with half totals $(456,723)$, changing absolute height at most three,
and ordinary integer U. No cyclic cut is $U^kV^\ell$ for a generated pair.
Even adding arbitrary power operations on either component does not provide
such a representation. The complete finite parser and literal rational
replay are retained in
[[theory/g0_cycles/L2110_recursive_pair_coverage/_index|L2110]].
Its sum coordinate is not an ordinary integer; the reduced denominator has
721 binary digits. The failure therefore concerns coverage from rational
closure and integer differences, not coverage from a full ordinary source.

Power operations also alter the arithmetic. Replacing V by $V^d$
multiplies $\kappa(U,V)$ by a positive geometric sum coprime to six.
For the pair $(A,B^2)$ the invariant part becomes 13832798754605; it grows
without bound as the inserted power grows. This tested repair therefore
needs a new estimate, and still does not cover the retained counterword.

## Remaining link

A global use of L2109 must supply a decomposition forced by full ordinary
S,U closure, or a bound on the enlarged cross-difference for more general
block operations. Positive rational closure and integer U cannot replace
that missing input. Arbitrary source seed intervals also need not belong to
the two-macro alphabet at all. Neither coverage obligation is supplied by
the local inverse lifts or by the now-closed recursive-pair calculation.

The original changed-value selector remains the target. The successful
invariant identifies a complete arithmetic consumer; the precise coverage
failure says where an integer-aware supplier must enter.
