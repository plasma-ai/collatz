---
name: theory/g1_tower/L3438_long_constant_run_banks/_proof
desc: Uniform prefix clearing and a nonresonant Gaussian remainder yield a quadratic gain for either symbol.
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# theory/g1_tower/L3438_long_constant_run_banks/_proof

***

Put h=2/3, q=h^4 and alpha=log_2(3). Passing to a subsequence of the
given intervals fixes one constant symbol epsilon in {0,1}. Use the
reference coefficients

    c_j^epsilon=2^(2j^2+(8+epsilon)j)/3^(2j^2+(7+epsilon)j),
    T_j^epsilon=2j^2+(8+epsilon)j,
    U_j^epsilon=2j^2+(7+epsilon)j.

Replacing the bits from p onward by epsilon gives exactly

    f_star=h^K f_epsilon+r, K=B_(p-1)-epsilon(p-1),
    r=sum_(j<p-1)(c_j-h^K c_j^epsilon), |K|<=p-1.

The term at j=p-1 is zero in the difference and is omitted. All these
identities are identities of dyadically convergent series with rational
finite corrections.

## Reference approximants and prefix cost

Take n=floor(nu p), m=p+n, for a fixed positive nu to be chosen. The
Gaussian construction of
[[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_proof|L3433]]
applies with z replaced by z h^epsilon. Its coefficient product identity
is unchanged. At the first remainder index m+n, replacing z multiplies
the term by h^(epsilon(m+n)); later terms still have strictly increasing
dyadic valuation. The maximum ternary denominator in the numerator
evaluation is still uniquely at coefficient m-1, column n. Thus the
cleared integers a_e,b_e satisfy

    v2(b_e f_epsilon-a_e)=E_e,
    E_e=2m^2+4mn+8m+6n+epsilon(m+n),
    J_e=2(m^2+n^2-m+n)+5(m-1)+epsilon(m-1),
    max(|a_e|,|b_e|)<2*3^J_e,
    a_e,b_e odd, v3(b_e)=U_(p-1)^epsilon.

Indeed the unique denominator maximum for Q gains epsilon n, while
the numerator maximum gains epsilon(m-1). Their difference gives
U_(p-1)^epsilon. The real bound used for the two finite evaluations is
uniform: replacing z by the smaller z h only strengthens the positive
series and Gaussian bounds. These are real estimates on rational
coefficients, without identifying a real series value with a dyadic one.

Each c_j in r has denominator 3^U_j, where
U_j<=U_(p-2)^0+p-2. Each h^K c_j^epsilon has ternary denominator exponent
at most U_(p-2)^epsilon+p-1. Both bounds are below U_(p-1)^epsilon for
large p. Hence b_e r has no ternary denominator. Any dyadic denominator
in r divides 2^(p-1). Also h^K a_e needs at most 2^(p-1)3^(p-1).
Consequently

    (A,B)=2^(p-1)3^(p-1)(h^K a_e+b_e r,b_e)

is integral. Since |K|<=p-1 and both reference and actual positive real
coefficient series have uniformly bounded sums, |r|<=C(1+h^K) for a
constant C. It follows that

    log_2 max(|A|,|B|)<=alpha J_e+O(p+n),

uniformly over the arbitrary prefix. This is a sufficient clearing and
height bound; it makes no claim that the pair is primitive.

## The first mismatch and the gain

If there is a first later mismatch q>=p', its bit is 1-epsilon. The
coefficient difference there is h^K c_q^epsilon(h^(1-2epsilon)-1).
The parenthesized factor has valuation -epsilon. All later differences
have larger valuation, since the quadratic clock increases strictly
faster than a change of one bit can compensate. Therefore

    v2(f_b-f_star)=T_q^epsilon+K-epsilon.

If there is no mismatch the difference is zero. The transported
reference error has valuation E_e+K. Provided

    R^2>(1+nu)(1+3nu),

the mismatch valuation exceeds this for all sufficiently large selected
p: their leading quadratic coefficients are at least 2R^2 and exactly
2(1+nu)(1+3nu). The actual cleared error is therefore nonzero and

    v2(B f_b-A)=E_e+K+p-1.

On the other hand

    E_e-alpha J_e=G(nu)p^2+O(p),
    G(nu)=2-2alpha+(8-4alpha)nu+(6-4alpha)nu^2.

The elementary bounds 3/2<alpha<8/5 show that this concave quadratic
is negative at zero, positive at one, and negative for sufficiently
large nu. Its smaller positive root nu_- lies in (0,1). Given R>R_0,
choose nu>nu_- sufficiently close that G(nu)>0 and the strict mismatch
inequality holds. This proves

    v2(B f_b-A)-log_2 max(|A|,|B|) -> +infinity.

If f_b=a/b were a fixed rational with a,b integers and b>0, the nonzero
integer aB-bA would have valuation v2(B f_b-A)+v2(b) but absolute value
at most (|a|+b)max(|A|,|B|). The displayed unbounded gain contradicts
the elementary lower bound |N|>=2^v2(N) for a nonzero integer N.
This is the only rational-realizer assumption; finite residues do not
replace it.

An eventually constant tape is a rational affine transform of the
corresponding eventual affine bank, and is irrational by
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]].
Alternatively its arbitrarily long constant intervals satisfy the
proved condition. Multiplication by -1/243 transfers irrationality to
rho_b.
