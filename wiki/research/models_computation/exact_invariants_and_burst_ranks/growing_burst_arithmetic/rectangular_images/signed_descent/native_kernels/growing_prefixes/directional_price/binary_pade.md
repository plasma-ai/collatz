---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/binary_pade
title: "Binary Pad\u00e9 directions and the rational point"
desc: "The exact height budget, the generic short-span counterexample, and higher-degree and quotient repairs at their actual scope."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T20:53:04Z
---

# Binary Padé directions and the rational point

***

## The source direction and the available budget

For one unchanged paired source write qy_(j+1)=py_j+R epsilon_j, with p=243,q=128,R=115 and lambda=q/p. The binary series F(z)=sum epsilon_j z^j has 2-adic value -p y_0/R; its real value is nonnegative. These are different completions, not equal real numbers.

[[theory/models_computation/growing_burst_arithmetic/L8204_binary_pade_source_charge/_index|L8204 proves the complete source identity]] for AF-B=O(z^M), deg A,B<=N, M=N+1+floor(3N/4):

    Z=p^N[p y_0 A(lambda)+R B(lambda)]
     =q^(N+1)sum a_i y_(N+1-i),   q^M divides Z.

If Z!=0 and H=max |a_i|, then

    H>=q^M/W_N,
    W_N=q^(N+1)sum_(j=1)^(N+1)y_j
       <=p^(N+1)(y_0+1)/(1-lambda).

All denominator primes, including 5 and 23 from R, remain in the full original lift. The coefficient budget grows with exponent

    kappa=(3/4)log128-log(243/128)=2.9979915185...,
    exp(kappa)=20.0452359796... .

L8204 proves that a full rational spanning family with integer heights at most C(y_0)exp((kappa-delta)N), delta>0, on dense cofinal scales would force the source functional to vanish on the entire kernel. Local recurrences would then glue and contradict positive growth. This exponential spanning supply is open. It is a conditional alternative for GE_bin, not a construction of the native Gamma direction and not a supplied interface to another argument.

For a binary matrix of rank t, Cramer's rule produces an integer family spanning its rational kernel, with entries bounded by t^(t/2) from Hadamard's minor bound (the zero-rank case is immediate). Here t<=L, so the available general bound is exp((3/8+o(1))N log N) at full row rank. It does not reach the fixed exponential budget as N tends to infinity. No improved bound specialized to legal fixed-source Hankel matrices is asserted.

## Why the subexponential strengthening fails

Take the genuine infinite positive ceiling orbit y_0=1, y_(j+1)=ceil(3y_j/2). Its digits epsilon_j=y_j mod2 are binary and qy_(j+1)=py_j+(p-q)epsilon_j with p=3,q=2. The same exact conductor identity gives, whenever Z!=0,

    H>=2^M/(18*3^N),  M=N+1+floor(3N/4).

The exponent (7/4)log2-log3 is positive. The source functional cannot vanish on the full kernel on all sufficiently large dense scales, since the gluing argument would make this growing positive orbit's digits eventually periodic. Hence the claim that binary entries alone yield a subexponential full spanning family at those scales is false. This control is not an ordinary Collatz orbit. It refutes that generic strengthening; it does not refute the much larger native exponent kappa.

Exact saturated kernels, obtained from verified unimodular HNF transformations before LLL, give these finite tests on the same source y_0=1:

| N | Kernel dimension | Zero-direction basis rows | Maximum height of those rows | Height of the remaining computed row | log2(q^M/W_N) |
| --- | --- | --- | --- | --- | --- |
| 32 | 9 | 8 | 4 | 19 | 2.413269 |
| 64 | 17 | 16 | 16 | 360 | 7.694461 |
| 128 | 33 | 32 | 39 | 602797 | 18.256861 |
| 256 | 65 | 64 | 171 | 1161899025559 | 39.381660 |

The large row is a computed row, not a minimum certificate. The lower bound applies to every nonzero source direction. The exact image gcd is q^M in all four cases, so conductor-normalized image primitivity does not make that direction cheap.

The native first test fixes one positive source realizing the entire linearized order-six de Bruijn word of length 69. The evidence reconstructs its full ordinary source and all 483 shortcut parities. The kernels at N=16 and N=32 have dimensions 5 and 9, every computed row has nonzero Z, and the smallest computed heights are 1 and 4. The full source is large enough to pay the bill. These are finite original-source checks, not evidence of an infinite GE_bin path.

## Higher contact order leaves an exceptional point

Allow a polynomial P(z,w)=sum_(h=0)^D sum_(i=0)^N c_(h,i)z^i w^h with integer coefficients and P(z,F(z))=O(z^M). There are K=(N+1)(D+1) coefficient variables, so M can exceed 2N. At the native rational 2-adic point (lambda,c), c=-p y_0/R, the integer

    Z_P=p^N R^D P(lambda,c)

is divisible by q^M. All powers of the denominator R are paid. To justify divisibility, p and R are units at 2, F(lambda)=c in Q_2, and the integral Taylor remainder starts at order M. Thus the larger contact order is real information, but does not prove nonvanishing at that point.

In the rectangle deg_z<=N, deg_w<=D the point-vanishing subspace has dimension K-1 and this explicit rational basis:

    (pz-q)z^i w^h, 0<=i<N, 0<=h<=D;
    (Rw+p y_0)w^h, 0<=h<D.

All coefficients are at most max(p,q,R,p y_0), independently of N,D. Evaluate a linear dependence at z=lambda: the second family becomes (Rw+p y_0) times a polynomial of degree at most D-1, so its coefficients vanish. Then cancel pz-q to eliminate the first family. This proves independence. When N,D>=1 the family contains both generators of the point ideal, which have no common nonconstant polynomial factor. Thus many independent short relations can vanish at a common point without any common polynomial factor. Intersecting with M Taylor equations still leaves dimension at least K-M-1. Vector counting and independence alone cannot eliminate this exceptional point.

On the same genuine ceiling control y_0=1, p/q=3/2, the exact tests are:

| N | D | M | Taylor-kernel dimension | Zero-point rows | Nonzero-point rows | Height of the computed nonzero row |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 2 | 20 | 7 | 6 | 1 | 10 |
| 8 | 4 | 32 | 13 | 12 | 1 | 4871 |
| 8 | 10 | 80 | 19 | 18 | 1 | 14344021162822974 |

Even at M/N=10 the nonzero point direction remains expensive in this basis. No shortest-vector assertion is made. The native fixed finite word is also tested at N=4,D=10,M=44: the Taylor constraint rank is 37, its kernel dimension is 18, and adding the point functional raises rank by one. Its source pays the conductor. The point-ideal family is checked as a rank-54 basis in the 55-dimensional coefficient rectangle.

The required repair is a height-controlled polynomial nonzero at the rational point, or a valid implication from all available zeros to a global source restriction. Neither follows from increasing D. This input remains unknown.

## Quotient and positivity repairs

For Y(z)=sum y_j z^j and Y_1(z)=(Y(z)-y_0)/z,

    (q-pz)Y=qy_0+RzF,
    RF+p y_0=(q-pz)Y_1.

For a Padé row with Z=0, the integer polynomial RB+p y_0 A has rational root q/p. Since pz-q is primitive, Gauss's lemma gives an integer quotient J with RB+p y_0 A=(pz-q)J. Exactly,

    R(AF-B)=(q-pz)(A Y_1+J).

The point quotient therefore returns a Padé relation for the growing integer orbit itself. The checker verifies integer division and every required coefficient for all zero-direction rows in the control table. At the real point lambda, Y_1 has a pole with positive geometric coefficient: y_j=C(p/q)^j-phi_j, 0<=phi_j<=1, and the bounded remainder is analytic in the open unit disk. In Q_2, Y_1 converges at lambda. Using the 2-adic zero as a real substitution is invalid. Removing the real pole introduces the unknown arithmetic constant C and does not retain integer coefficients for free.

Positivity of y_j and of the carry does not provide positive semidefinite Hankel matrices. Two literal positive paired realizers give

    word 01, y_0=1827456: y_0 y_2-y_1^2=1641855>0;
    word 10, y_0=1482111: y_0 y_2-y_1^2=-2527930<0.

Both lie in the required coset 106 mod115 and have complete ordinary realizers. The uniform sign inference is false; stronger word-dependent sign information is not ruled out.

The exact price identity, exceptional point ideal, and quotient identity survive these tests. The unbounded source-direction estimate does not follow from them. A direction-specific exponential construction remains the next question, with no blanket impossibility theorem for the frame.

For a single binary convolution polynomial, [[theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal/_index|exact factors pX-q can be removed within the integer kernel under the explicit conductor threshold]]. This does not settle the higher-degree rational-point ideal or pay a small nonzero evaluation. [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/height_and_roots|The quantitative analysis]] gives a polynomial-size nonvanishing row, an actual ceiling-path small-value control, and the source-specific nonresonance estimate still needed.
