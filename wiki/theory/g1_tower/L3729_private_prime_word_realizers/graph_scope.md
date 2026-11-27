---
name: theory/g1_tower/L3729_private_prime_word_realizers/graph_scope
desc: Two positive sources with identical full-rank character laws have different original graph moments and different admissible bidisk directions.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3729_private_prime_word_realizers/graph_scope

For the parity word 1011 the sources 25 and 57 give respectively

| source | states | block-start marks | cores outside 2 and 3 |
| --- | --- | --- | --- |
| 25 | 25, 38, 19, 29 | 26, 38, 20 | 13, 19, 5 |
| 57 | 57, 86, 43, 65 | 58, 86, 44 | 29, 43, 11 |

The independent private primes give the same free character law in
both cases. Their original graphs F=sum_(t<4)s^t u^x_t differ.
The matrix with rows 1,t,x_t has rank three and primitive integer
kernel respectively

    (-29,26,35,-32),  positive order 61;
    (-65,58,79,-72),  positive order 137.

These are the multiplicity differences of two equal-length products
of graph monomials. At moment 61 the first graph has a nondiagonal
collision and the second does not. All multinomial coefficients are
positive, while the diagonal contributions agree. Therefore

    integral |F_4(25)|^122 > integral |F_4(57)|^122.

This is an exact moment inequality, not a numerical integral.

The original bidisk projection distinguishes them at lower degrees.
Autocorrelation shifts v3=(3,x_3-x_0) and v2=(2,x_2-x_0) obey

    3v3+2v2=(13,(25-n)/8).

Taking the three v3 shifts first and then the two v2 shifts stays in
the bidisk for n=25, ending at (13,0). For n=57 the endpoint (13,-4)
is inadmissible. In the restricted space span{1,su^13}, the complete
Gram matrices have diagonal 5 and off-diagonal 1 and 0 respectively.
The normalized minima are consequently 24/5 and 5.

The [exact replay](evidence/_index.md) checks the primitive kernels,
private primes, admissible paths and restricted Grams. These comparisons
disprove transport of the original graph law or of every original
finite space from the multiplicative lattice. They do not show that
the unrestricted original bidisk infima differ. No norm comparison
between the original and character problems is claimed.
