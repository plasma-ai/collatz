---
name: theory/models_computation/L9673_two_sided_window_literal_compiler/_proof
desc: "Actual forward and backward source windows compile one mixed residue into an even literal residual with explicit cost."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9673_two_sided_window_literal_compiler/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9673_two_sided_window_literal_compiler/_index|L9673]].

## Construction from the same source

The symbols E_j denote coordinate vectors, whereas E and H are exponent
sums. Empty windows have exponent sum and affine offset zero. The two
congruences in the statement have coprime moduli 2^(E+1) and 3^b.
They specify one odd r modulo 2M. They arise from the actual forward
and backward windows of one source; they are not free CRT inputs.

Choose centered integer representatives a and b0 with

    a 3^(f+b) = 1 (mod 2^E),
    b0 2^(H+E) = 1 (mod 3^b).

Use zero for a representative when its modulus is one. Define

    c0 = (1-a3^(f+b)-b0 2^(H+E))/M,
    d0 = (-r-a c_f3^b+b0 c_b2^E)/M,
    v = a E_(i+f)+b0 E_(i-b)+c0 E_i+d0 u.

Each numerator defining c0 and d0 is zero modulo 2^E and modulo 3^b.
For d0 this follows by substituting the two defining congruences for r.
Thus both coefficients are integers. Substitution of the two affine source
equations gives v.x=(x_i-r)/M exactly, over the original source denominator.

## Parity and cost

At the formal integer input r, the two endpoints
(3^f r+c_f)/2^E and (2^H r-c_b)/3^b are odd integers. The extra binary
digit in the first congruence is essential for this parity assertion.
The same algebraic identity has value zero there. Reducing it modulo two
shows a+b0+c0+d0=0 modulo two. The coefficient sum of u is -1, also odd,
so v has even coefficient sum. This reasoning does not require r to satisfy
every internal integer itinerary condition; the two endpoints suffice.

The union of the three endpoint coordinates and the two unit coordinates
has size at most five. After aggregating coincident coordinates,

    mass(v) <= |a|+|b0|+|c0|+5|d0|,
    height(v) <= mass(v),
    |a| <= 2^(E-1) when E>0,
    |b0| <= (3^b-1)/2.

The displayed integer formulas therefore give finite explicit costs for
every chosen window, without a uniform cost claim.

## Strict band versus the zero fibre

If r>=theta, then 0<x_i<theta<=r<2M, whence -2<(x_i-r)/M<0.
If r<L<=x_i, then 0<x_i-r<theta<=2M. Both conclusions are strict.
A minimum-based backward lower cap is

    L_b = max_(1<=j<=b) c_(back,j)/(2^H_j-3^j),

when all displayed denominators are positive. It is valid because every
backward coordinate is at least the minimum. An arbitrary record cannot
use that minimum premise; the counterexample in
[[theory/models_computation/L9672_record_cap_finite_decoder/_index|L9672 explains the distinction]].
That result is contextual here; the compiler assumes whatever valid caps
its consumer supplies.

If x_i is an ordinary integer in (0,theta), both actual congruences hold at
x_i and 0<x_i<theta<=2M. Uniqueness of the representative gives r=x_i.
Hence every such image, and every difference between them, is exactly zero.
For a rational source v.x=0 if and only if x_i=r. This entire zero fibre
must be retained when counting images.

The generic construction replaces 3 by an odd native multiplier p and uses
an actual edge unit c(-pE_h+2^e_h E_(h+1)), where c is 1 or -1. Its
mass is at most p+2^e_h, allowing coincident coordinates. All four native 3x-1/5x+1 controls and
terminal repetitions stay in the even-integer zero branch whenever their
height is below the chosen modulus. The construction alone supplies no
3x+1-specific exclusion.
