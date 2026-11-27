---
name: theory/g1_tower/L11126_full_scale_residual_credit/_proof
desc: An actual native head circuit gives certified negative signed residual credit at unit scale while its complete return mass still increases.
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# theory/g1_tower/L11126_full_scale_residual_credit/_proof

The actual states through time14 are

    97,146,73,110,55,83,125,188,94,47,71,107,161,242,121.

The shifted head marks at0,2,4,8,9 are98,74,56,95,48. Primes37,19,7
successively eliminate a,b,z in a relation among the old characters, and
the 3-coordinate eliminates w. Thus these four characters are independent.
The exact new relation is eta_9=w z^2, since 2*48*98=3*56^2 and9=1+2*4.
Both even steps7,8 and every final row through14 are included in B and R_14.

For the nonlinear decomposition in
[[theory/g1_tower/L11124_residual_geometric_tail/_index|L11124]], averaging
the new phase independently gives

    integral delta=M(I)-M(B),
    integral kappa=M(R_14)-M(I).

The old residual remains inside the weight. The computation below is at
lambda=1; it does not continue a small-lambda expansion without its tail.

## Analytic quadrature remainder

For A=1-w^2 and C independent of a, integration of the a circle gives

    integral_a log(1+|C+A a|^2)
      =log[(1+|C|^2+|A|^2
        +sqrt((1+|C|^2-|A|^2)^2+4|A|^2))/2].

For a polynomial Q=sum c_v z^v of at most ten monomials with coefficients
of modulus one, put C_i=sum_(v,v')|c_v c_v'|(v_i-v'_i)^2. Complexifying
one angle by y and pairing conjugate terms in W=1+Q Q^* gives

    Re W>=1-(3/5)C_i y^2

when every |(v_i-v'_i)y|<=1, since cosh(t)-1<=(3/5)t^2 on [-1,1].
For R_14, C_i in (w,z,a,b) are728,128,32,32. For I they are
608,32,32,32,32. Use strip widths1/24 for w,1/12 for actual z, and1/6
for every other phase. Then Re W>1/5, |W|<exp(5), and the principal
logarithm satisfies |log W|<7. Its a-average preserves this analytic bound.

For a periodic analytic function bounded by7 in a strip of width sigma,
the m-point trapezoid error is at most14/(exp(m sigma)-1), by bounding
the nonzero aliased Fourier coefficients. Use grids (256,128,64) for
actual (w,z,b), and (256,64,64,64) for free (w,z,b,e). All relevant
m sigma=32/3, with exp(32/3)>40000. Thus the total errors are at most
42/39999 for the old and actual masses and56/39999 for the free mass.

## Executable enclosure and arithmetic model

The linked evidence recomputes the integrals. It constructs pi using
Machin's formula and rational alternating arctangent bounds, evaluates root
grids by 80-digit Decimal Taylor sums with remainder below1e-55, and converts
each real coordinate with error below2e-16. The logarithm uses range
reduction and twenty atanh-series terms, whose tail is below1e-20. It checks
every square-root residual. A further1e-7 per integral is charged for
binary64 round-to-nearest evaluation and averaging. Indeed |C|<=8, |A|<=2,
the radicand is at least1 and below12000, the checked root-square residual
is below1e-8, and the logarithm argument is at least1 and below110. Each
coordinate is formed with fewer than one hundred bounded operations;
the grid average is performed in chunks of at most262144 positive entries.
The input and accumulation errors are below1e-9, the root residual contributes
below1e-8 after the root and logarithm, and the stated1e-7 allowance covers
them with slack. This is a reproducible author computation under that
arithmetic model, not a kernel proof or an independent verification.

The resulting outward intervals are

    -0.025183 < M(R_14)-M(I) < -0.020281 < -1/50,
     0.169594 < M(I)-M(B) < 0.174496,
     0.147212 < M(R_14)-M(B) < 0.151414.

Hence the saving is genuine and the full return still costs more than7/50.
For a finite sanity check, the power moments of R_14 and I at orders
2,4,6,8,10 are respectively

    actual: 10,202,5620,189850,7305210;
    free:   10,198,5500,190534,7711610.

Their differences change sign, so a fourth-moment sign alone is not this
unit-scale certificate. The time-outer construction in L11124 translates
residual upper bounds to complete Z energies with its explicit factor4;
these numerical differences are not asserted to equal Z mass differences.

## Source and control scope

For the same word101011100, preserve a,c and set y=(a-2)x+c. Exact iteration
gives y_4=(a^2 y_0+2c(a+4))/16 and
y_9=(a^5 y_0+2c a^3(a+4)+384c)/512. Thus

    2y_9 y_0-a y_4^2
      =[c(384-2a^3(a+4))y_0-4a c^2(a+4)^2]/256.

For (3,1) this is3(n-97)/128. For (3,-1) its zero is y_0=-98, outside
the positive chart. For (5,1) the numerator is negative for y_0>0.
This particular positively realized circuit is native-specific; this makes
no assertion against other control circuits or their periodic multipliers.
The sources97+k*2^14, k=1,2,3, have the identical fourteen-digit word
but five independent phase coordinates, verified by exact prime valuations.
Their conditional signed term is zero. Finite word data do not force this
credit. Neither these moving comparisons nor the bounded source97 is an
infinite divergent H1 witness.
