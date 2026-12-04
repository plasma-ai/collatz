---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/dual_orientation
desc: "The zero-free binary orientation has exact orbit minimum and explicit forward-source costs."
tags: []
sources: []
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:25:00Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/dual_orientation

***

# The other guarded orientation

This is a conditional constructor, not a universal supplier. It uses the same
complete source and literal unit u as L9662. It adds a different exact orbit,
so failure of a three-division channel does not imply failure here.

## Zero-free family and costs

For a=N/D, epsilon in {+1,-1}, and B=N-epsilon D nonzero, write
B=2^b 3^s H with H signed and prime to six. Put

    c = 3 if s=0, otherwise 1,
    r = 2^b if s=0, otherwise 2^b 3^(s-1),
    v_t = (r-c epsilon t)u + c t E_a.

Then cB=3rH and

    F_t = v_t.a = r(D+3Ht)/D.

The numerator D+3Ht is never divisible by three and never zero. Multiplication
by the smooth r leaves the {2,3} product norm unchanged. Literal costs are

    mass(v_t) <= 5r+6c|t|,
    height(v_t) <= 3r+4c|t|, support <= 3.

The coefficient sum of v_t is even, since r is even. This alone does not give
a small literal image: the consumer still needs a product norm below one and
the actual-source division compiler.

## Exact finite orbit minimum

Let M=3|H| and h_j=center(D 2^(-j) mod M). It is a finite permutation orbit
of nonzero residues not divisible by three. Its centering is in (-M/2,M/2).
The recurrence is

    h_next=h/2 if h is even;
    h_next=(h-sign(h)M)/2 if h is odd.

If D+3Ht=2^j z with z odd, then z is in the centered orbit class h_j mod M,
and |z|>=|h_j|. Conversely a least absolute state m is odd, since an even
one would halve to a smaller state. Its index j supplies

    t=(2^j h_j-D)/(3H),

which is integral, with

    |t| <= 2^(j-1)+D/(3|H|).

Thus min_t sigma(F_t)=min_j |h_j|/D exactly. A visiting state need not be odd:
if |h_j|<D, its further power of two only improves the norm. The orbit has
at most 2|H| states (the residues prime to three, with repetition possibly
earlier). L9663 compiles a successful F_t through the actual source: its
three-division depth is s-1 when s>=1 and zero when s=0; its two-division
depth is b+v_2(D+3Ht). It therefore uses a potentially long **forward**
window, in contrast to the potentially long backward window of L9662.
The compiler's displayed literal window costs, plus the unit conversion, apply
unchanged. No reduced denominator or unrelated residue assignment is used.

For an ordinary integer coordinate, H=D eta. Every state is D times an
integer not divisible by three, and h_0=D. Its minimum is exactly D. The
same proof with M=p|H| works in the native {2,p} norm for the 3x-1 and
5x+1 integer controls. Terminal repetitions also have minimum one.

## Exact first point tests

At a=151/5 the old three-division orbits for both shifts have minimum five.
The new a+1 channel has b=2,s=1,H=13,M=39,r=4,c=1, with complete orbit

    5,-17,11,-14,-7,16,8,4,2,1,-19,10.

At depth nine, h=1 and t=13. The literal raw form

    17u+13E_a

has image 2048/5 and norm 1/5, mass at most 98, height at most 64 and
support at most three. Division by 2^11 produces 1/5; on an actual source
the compiler would realize that division by its own forward window. This
point is not asserted to be on a closed source.

Allowing both orientations is still not a pointwise nonintegrality test.
At a=871/5,

    N+5=876=2^2*3*73,
    N-5=866=2*433.

All four complete channel orbits have minimum five. A concise certificate
uses the subgroups modulo 73 and 433. For a three-division orbit, a strict
visit below five could only have h=+-1 or +-3, so would force
5 in +-<3> modulo H. For a two-division orbit, h is not divisible by
three, so a strict visit would force 5 in +-<2> modulo H. None of those
four subgroup memberships holds. The subgroup orders are respectively

    ord_73(3)=12, ord_433(3)=27,
    ord_73(2)=9, ord_433(2)=72.

The direct finite-orbit tests and all four subgroup nonmemberships passed in
`evidence/util/binary_channel.py`; the optimized binary visitor also agreed with the direct
recurrence in 1120 tests. These are author checks, not independent review.
The source-dependent union supplier is still open; this point is not a
complete positive Collatz word and cannot refute that supplier.


## Complete-source scope

[[theory/models_computation/L9664_matched_source_horizon/_index|The matched-horizon refutation]] excludes the stronger universal
union with ternary depth K and binary depth A. Unbounded source selection
remains open. On the 15601-letter source, q_164+1 succeeds at binary depth
96, forward window length 79 and weight 104, with no backward window.
The even literal residual has support four, mass below 2^125, height below
2^124 and value approximately 0.05969466444. Its exact coefficients are in
`evidence/assets/compiled_binary15601.json`, and the replay reconstructs
the input witness and compiler from the same source.
