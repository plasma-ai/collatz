---
name: theory/g2_divergence/pole_excursions/L4637_full_unit_height_barrier/_proof
title: "The full original ternary unit excludes a paid even-head height certificate: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# The full original ternary unit excludes a paid even-head height certificate: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/notation|the fixed original words and conventions]] and the literal zero bridge of L4636.

Here is an all-parameter barrier for the zero bridge of L4636, not a finite
negative search. Allow ANY number r>=0 of initial common U blocks. Let

    input  = B U^r E_i U^12 I W19,
    output =   U^r E_o U^12 ZI Z19.

Suppose an ordinary positive original pair actually follows these words,
then the output has 47+h zero steps, h>=0, reaching a positive cofactor u.
No bound on u, no convergence, and no smallest-positive-residue choice are
assumed. Write the entrance output as Y=2^(47+h)*u.

Let F=E_o U^12 ZI Z19, with length317 and weight220, and set

    H_F=C(F)-17*3^220 > 0.

The owned evidence recomputes this exact positive integer from F.
The common-U identity and m+17 being a multiple of nine imply

    2^(11r)*(2^317*Y-H_F)=3^(220+7r)*(m+17),
    0 < 3^(222+7r) <= 2^(364+h)*u-H_F < 2^(364+h)*u.      (A)

This divisibility is a necessary part of the whole original ternary guard.
It is not obtained by freeing a residue modulo three or by selecting a
new unit independently of n.

After the first 47 zeros the input is x=206*y+6. During h more output zeros
the input shadows the ordinary positive orbit of 6. If a_h is its number
of ones, then

    a_h <= h/2+1,
    a_h = 2+floor((h-5)/2) for h>=6.

The complete input multiplier at the end of that zero head is therefore

    P_end = 3^(245+7r+a_h)/2^(400+11r+h).                  (B)

Claim: if the elementary height certificate

    (u+1)^3 <= 2^(2*(47+h))                              (HC)

holds at the beginning of this zero head, then P_end<1. Thus a divergent
H2 source minimizing its completion cannot use this certificate in this language.
This includes arbitrary growing u. A height certificate at a later point
of the same zero head is stronger and is excluded as well.

Proof. Put L=log2(3), delta=1-11/(7L). From (A) and (HC), strictly

    7rL < 1186/3 + (5/3)h - 222L.

If P_end>=1, equation (B) and a_h<=h/2+1 would give

    0 <= delta*(7rL)+(245+a_h)L-400-h
       < delta*(1186/3-222L)+246L-400 + h*((5/3)delta+L/2-1).

The elementary exact inequalities 3^7>2^11, 3^5<2^8 and 3^2>2^3 give

    0<delta<1/56,       3/2<L<8/5.

The last displayed constant is at most

    187/168 - 32/5 = -4441/840,

and its h coefficient is at most

    5/168 - 1/5 = -143/840.

This is negative for every h>=0, a contradiction. The owned evidence separately
checks the integer constants, the exact orbit count through h=1024, and
a conservative integer version of the incompatible padding bounds.
These finite checks accompany the all-h proof; they are not its premise.

This does NOT say the actual full D is positive. The two finite ordinary
examples in L4636 have D=0 at the zero-head entrance. Their cofactor
depths are much smaller than the crude height bound, and their eventual
source multipliers can drop below one. The exclusion concerns the
particular certificate AND the minimum-source multiplier requirement.
It also does not cover a different acquisition word or pole phase.

A minimum of a different quantity, such as a proper-J or stable odd-part
minimum, does not by itself imply the all-time condition P_n>=1 used here.
No conclusion about such minima or a different-phase cofactor selector is
drawn from this barrier.

The proof uses the plus-three orbit 6,3,5,8,4,2,1,2,... . For 3x-1 it reaches the fixed point 1, so its odd count eventually has slope one and the bound a_h<=h/2+1 fails. For 5x+1 the unchanged bridge has a nonzero linear residual and the logarithmic inequalities change. The theorem concerns this particular complete original language and certificate.
