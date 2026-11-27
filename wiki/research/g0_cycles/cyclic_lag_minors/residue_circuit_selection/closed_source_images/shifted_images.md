---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/shifted_images
desc: "Five charged homogeneous certificates, failed smaller repairs and the coefficient-dependent index guard."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T07:23:48Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/shifted_images

***

Throughout, the real height of an affine form F on I=[l,H] means
sup_(x in I) |F(x)|=max(|F(l)|,|F(H)|). Native strictness compares
this absolute height with the complete native fixed divisor.

For an integer coefficient vector c of sum zero, let C(z)=sum_i c_i z^i
after a harmless common shift. For a closed shortcut source of period n,
let F_s=sum_i c_i x_(i+s). If

    gcd_Q[z](C(z),z^n-1)=z-1,                       (CY1)

then F_s cannot vanish for every s unless the source is constant.
Indeed a polynomial Bezout identity expresses z-1 as a combination of
C(z) and z^n-1; apply it to the cyclic shift operator. This proves joint
nonvanishing without constraining the odd support to two edges. It does
not say which shift is nonzero or that its paid bound is strict.

All five retained broader coefficient vectors satisfy (CY1). Direct
cyclotomic division and a separate finite-field gcd of degree one certify
it; the latter keeps the leading coefficient nonzero and therefore bounds
the rational gcd degree. Their degrees, coefficients, actual periods and
prime certificates are retained. The native fixed points 1 for 3x-1 and
-1 for 3x+1 are explicit constant-kernel exceptions, not excluded controls.

For each source, all shifts 0 through 8 were evaluated on the **same**
paid minimum interval, with the full common window [L,R+8] and separately
computed native divisors. Original306 has strict shifts
0,1,3,4,5,6,7,8, but they are all proportional as affine forms.
Each other source has only shift zero strict. No independent strict pair
appears in these nine shifts. The first independent shift is two for
original306 and one for every other source, and fails native strictness
in each case. Thus cyclic nonvanishing alone does not repair the height
loss when a genuinely new affine direction first appears.

The best immediate one-parameter repair keeps the strict F and sets
G=F_d+kF for that first independent shift d. Its determinant with F is
constant and nonzero. Every native divisor of G divides the native part
of the endpoint determinant W=det(F_d,F). Enumerating those divisors and
intersecting the exact open k intervals decides **all integer k**, with
no coefficient cap. The five native W valuation pairs are

    (17,11), (13,9), (22,7), (9,8), (17,6).

Only third306 succeeds, with k=19, label-coefficient l1=120 and G bound
below 0.824350. Every nonempty divisor progression contains one candidate.
The other four complete one-parameter images fail. This is not a failure
of the two-parameter span or of a larger shifted basis.

## Charged homogeneous witnesses

| Source | Native saturation exponents removed | Nonnative index retained | Largest G coefficient, bits |
| --- | --- | --- | ---: |
| Original306 | 2^15, 3^11 | 19 | 242 |
| Modified306 | 2^6, 3^9 | 1 | 4772 |
| Third306 | 2^16, 3^7 | 1 | 7364 |
| Long-first | 2^4, 3^8 | 1 | 17783 |
| Long-third | 2^10, 3^6 | 1 | 2666 |

Every row has a second independent strict form in the full span of the
nine declared shifts. Upward rounded G bounds are respectively
3.335e-5, 1.383e-41, 1.331e-42, 1.770e-96 and 1.391e-12.
These are displays only; the witnesses store exact fractions. The native
integer lifts have 25,15,24,16,18 bits, respectively. Their small lift
sizes do not erase the much larger coefficients used to express the
saturated basis in the original affine generators. Actual expanded label
coefficients, l1 sizes, full class/window, both affine rows, divisors,
determinants and source evaluations are retained in `evidence/assets/shift_saturation.json`.

The full selector was checked against 1000 independently enumerated small
lattices. All lifted target witnesses are reconstructed from the actual
ordered rows. Literal clearing by their actual q leaves the complete
native divisor unchanged, scales the real height by q and restores the
ordinary norm floor. The same homogeneous selector was run on all five
coefficient templates over all 31 native/cleared controls: 155 cases,
including the 18 interleavings and offset 5077565. Their paid test interval
contains the actual ordinary root. No two independent strict forms occur.
The multiplier-five tests saturate only at two and five.

### A coefficient-dependent index guard

The five small nonnative indices do not imply a uniform small-index
theorem. Even for the fixed actual rational unit word (1,1,3), of shortcut
period n=5, take the primitive coefficient filter

    C_p(z)=z^n-1+p(z-1),  p a prime other than two and three.

It has coefficient content one and cyclic gcd z-1: at a nontrivial nth
root, C_p=p(z-1)!=0. Modulo p, its shifted affine rows are the closing
residual x_(s+n)-x_s, all proportional to S-DX over the native localization.
Their two-dimensional image therefore has rank at most one modulo p, so
p divides its nonnative index whenever the image has rank two. The
declared tests have nonnative indices

    p=5:395, 7:1883, 11:407, 101:19897, 1009:16447709.

This gives an unbounded family, not just five observations. Each endpoint
vector is affine in p on the fixed class and window, so every two-by-two
minor is a polynomial in p. The nonzero minor at p=5 proves that one such
polynomial is nonzero. Only finitely many primes can annihilate it; at all
other primes the image has rank two and its retained index is at least p.

The coefficient l1 is 2p+2 and the full window is [0,10]. This refutes
discarding coefficient costs even with a fixed word length and a primitive
cyclic filter. It does not refute selecting a different low-cost filter.
Conversely, index one alone cannot force a second strict vector when the
paid interval contains an ordinary class point; the native controls retain
that obstruction. Both the index and the located endpoint geometry matter.

[[theory/g0_cycles/L2992_native_saturation_affine_selector/_index|L2992 proves the complete homogeneous criterion and constructs its integer lifts]].
The finite witness file retains actual expanded coefficients, native lifts,
both affine rows, full windows and paid intervals. The seed filters are in
`evidence/assets/shift_templates.json`. The generic proof and all five
certificates are author-recorded; successful author replay is not independent
verification and does not select a useful filter on arbitrary sources.
