---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/phase_quotients
title: "Phase quotients, ideal orientation, and scalar repairs"
desc: "Full-support corrections replace sparse ones, while exact norm and associate-class counterexamples delimit what arithmetic classification can supply."
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:40:00Z
---

# Phase quotients, ideal orientation, and scalar repairs

[[theory/models_computation/L9594_phase_quotient_support/_index|L9594]]
identifies the complete source phases as the quotient of the word's
height polynomial by x^p-3. In coprime type, put

    O=Z[1/2][x]/(x^k-2), delta_i=kL_i-pi,
    P_w=sum_i x^delta_i, U_w=sum_i n_i x^delta_i.

Then (x^p-3)U_w=P_w and O/(x^p-3)=Z/D, D=2^p-3^k.
Thus the required arithmetic is membership in this particular ideal,
not just divisibility of a norm. For general type use the all-type
ring and the phase identity in L9594; it may have zero divisors.

The difference between phase quotients of distinct cyclic necklaces
has full support. A monomial or binomial correction to P_w therefore
cannot produce a distinct word when k>2. This is an exact failure of
that sparse additive repair. Dense corrections and scalar corrections
remain outside its hypotheses.

## Finite arithmetic domain

Normalize P_w by subtracting its least exponent. In coprime type its
constant coefficient is 1 and its multiplication determinant is odd.
The integral multiplication lattice is consequently saturated at 2.
Column Hermite normal form identifies its principal ideal in O;
exact polynomial division verifies the relevant quotients. All norm
and ideal computations here use exact integer or rational arithmetic.

The retained finite census is every coprime type with 8<=k<=12 and
3^k<2^p<4^k. The k>=9 portion has 97,877 necklaces.

| (p,k) | Necklaces | D divides norm(P) | Nonrotation divisibility hits from those sources |
| --- | ---: | ---: | ---: |
| (13,8) | 99 | 3 | 0 |
| (15,8) | 429 | 0 | 0 |
| (16,9) | 715 | 0 | 0 |
| (17,9) | 1430 | 0 | 0 |
| (17,10) | 1144 | 0 | 0 |
| (19,10) | 4862 | 0 | 0 |
| (18,11) | 1768 | 0 | 0 |
| (19,11) | 3978 | 0 | 0 |
| (20,11) | 8398 | 0 | 0 |
| (21,11) | 16796 | 0 | 0 |
| (23,12) | 58786 | 2 | 0 |

The five eligible sources are not integer unit cycles:

| Type | Word | Odd norm | Reduced unit denominator |
| --- | --- | ---: | ---: |
| (13,8) | 1111101011000 | 380023 | 233 |
| (13,8) | 1111011100100 | 363713 | 233 |
| (13,8) | 1111001011010 | 1631 | 1631 |
| (23,12) | 11111110010111001000000 | 15645226335711834104417 | 41137 |
| (23,12) | 11101101010011000010110 | 1533663998231 | 41137 |

In particular the third word has norm exactly D=1631 and still fails
the required ideal membership. A norm cofactor, without this orientation,
does not supply an integral phase quotient.

## A counterexample to ordering by width

At (p,k)=(23,12), D=7857167, the words

    A=11110000110110110001100,
    B=11110011000110011001100

have widths max(delta)-min(delta) equal to 37 and 33 respectively,
but complete maxima 60005200/D and 60194740/D. The less balanced
word A has the smaller maximum. They belong to the same associate
class, of norm 799609375, with exact certificates

    P_A=(1-x^2+x^4)P_B,
    P_B=(-1-x^2+x^6+x^8)P_A,
    (1-x^2+x^4)(-1-x^2+x^6+x^8)=1 modulo x^12-2.

The census finds ten classes of this type violating the minimum-width
prescription. Distinct maxima of distinct rational periodic orbits are
automatic from determinism, and supply no further descent theorem.

The remaining proposed class-minimum assertion is open: no proof
forces a lower native word from a hypothetical integral member of the
distinguished ideal. Neither these examples nor the finite absence of
hits resolves that assertion.

## Localizing the scalar

If qP_v=FP_w, q is odd and gcd(q,D)=1, reduction modulo the
distinguished ideal transmits unit integrality. This is a sufficient
full-D condition, already within the scalar scope of
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]].
It is weaker than requiring ring divisibility without q.

Two exact native descents test the repair:

- For the 5x+1 words 1110000 and 1100100, q=5 and F=1+x^2.
  Their type is (7,3), D=3, and the complete maxima are 208 and 108.
  The distinguished ideal for this control is x^7-5.
- At offset 13, the 3x+13 words 11101100 and 11011010 have
  q=35, F=11+8x+9x^2-3x^3+x^4, D=13, and maxima 1004 and 842.

The five norm-eligible sources in the table still have no nonrotation
target with quotient denominators coprime to D, even among all words
of their respective types. This is a finite exclusion only.

A separate bounded control domain consists of coprime types k<=12,
3^k<2^p<4^k, at common odd offsets <=200 coprime to 6. It contains
34 unordered native pairs, of which 12 are linked by global ring
divisibility, all toward larger maximum. Other slopes and noncoprime
types are outside this statement. These tests do not exhaust offset
cycles or compare them to a random ensemble.

The post-mortem is arithmetic: scalar denominators repair a real
restriction, but no source-forced quotient follows. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scalar_repairs|block construction]]
instead produces a coherent scalar, and the dyadic affine compiler
removes its prime guard on stated languages. No larger ring census
is needed to state the remaining coverage gap.
