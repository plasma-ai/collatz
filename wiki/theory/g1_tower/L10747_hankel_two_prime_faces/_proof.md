---
name: theory/g1_tower/L10747_hankel_two_prime_faces/_proof
desc: "Complete author argument with every source, denominator, content and scope condition retained."
tags: []
sources: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T17:57:00Z
---

# theory/g1_tower/L10747_hankel_two_prime_faces/_proof

***

Use [[theory/g1_tower/L10746_positive_source_hankel_guard/_index|the complete original-source pencil and positive-root guard]].

Write

    A=sum_(i=0..N-1) binom(a+2i,2),
    J=sum_(i=0..N-1) E_(a+2i),
    R=48N^2+48aN-40N-15a-8.

The complete entry denominators have no primes other than two and three.
Indeed f_k belongs to Z[1/3]; the apparent factor five cancels directly
in the two terms. Its exact valuations are

    v2(f_k)=10 binom(k,2)+38k+E_k,
    v3(f_k)=-8 binom(k,2)-30k-E_k-15.

If D2 denotes the binary exponent of the complete row clearing, then

    v2(content I_(N,a))=D2-10A-J.                   (P4)

To prove this, all affine coefficients of A_k are integral units times
2^(-10 binom(k,2)-E_k). The exponent 10 binom(k,2)+E_k is strictly
convex. In the leading coefficient determinant the identity permutation
is the unique maximal assignment for that exponent, so its term is the
unique least binary valuation. No coefficient has smaller valuation;
the leading coefficient attains it. In particular P_(N,a) has odd
leading coefficient after complete primitive division.

At the original source A_k(xi)=-c T_k, where

    T_k=w_k sum_(j>=k)f_j.

After factoring z0^k, this is a sum of two rank-one moment terms and a
remainder:

    T_k/z0^k = c0+c1(32/27)^k+R_k,
    v2(R_k)>=38+10k,
    R_k/2^(38+10k) = 1-epsilon_(k+1) mod 2,

up to a fixed and geometric odd unit, which is immaterial modulo two.
The next tail terms have strictly higher valuation. The first rank-one
term has valuation zero; the second has 28+5k. In a determinant expansion
the uniquely cheapest choice assigns these two terms respectively to the
last and penultimate rows and columns. The other N-2 rows and columns
give the residual determinant

    C_(N,a)=(1-epsilon_(a+i+j+1))_(0<=i,j<N-2) over F_2.

The empty determinant for N=2 is one. Including the row/column factors,
the least possible raw determinant valuation is

    38N(a+N-1) + [28+5a+10(N-2)]
      +(N-2)(38+10a)+10(N-3)(N-2)=R.

The coefficient of that least power of two is det C_(N,a). Choices
omitting one of the two rank-one terms, or assigning either to an earlier
row or column, cost strictly more. Therefore, allowing infinity for a
zero value,

    v2(P_(N,a)(xi)) >= 10A+J+11N+R,
    equality iff det C_(N,a) is nonzero in F_2.       (P5)

The 11N is the literal original bank factor c, not a precision awarded
from an image index. Thus a generic full-rank first defect face prevents
the large additional cancellation enjoyed by the unperturbed moment sum.

### The ternary defect face and an exact norm estimate

For k>=1 the latest head deposit is uniquely dominant at three. The
constant coefficient of A_k has valuation -22k+epsilon_k; its slope
has much larger ternary valuation. After removing a fixed unit and the
geometric factor (2^33/3^22)^k, the constant coefficient reduces modulo
three to 1-epsilon_k. Hence the relevant face is

    B_(N,a)=(1-epsilon_(a+i+j))_(0<=i,j<N) over F_3.

Let D3 be the ternary exponent of the row clearing. Then

    v3(content I_(N,a)) >= D3-22N(a+N-1),
    equality iff det B_(N,a) is nonzero in F_3.       (P6)

The explicit floor is

    D3-22N(a+N-1)
      =11N(N-1)-sum_(k=a+N-1..a+2N-2)epsilon_k.

Every positive-degree coefficient is strictly above the constant-face
minimum before clearing. This proves the iff clause as well as the lower
bound, without selecting just a few polynomial coefficients.

Assume now that B_(N,a) is nonsingular and let d be the entire part of
content I_(N,a) coprime to six. Put

    F=8A+J+22N(a+N-1).

There is a uniform two-sided norm bound

    (31/50)^N 3^F/d < ||P_(N,a)||_1 < 100^N 3^F/d.  (P7)

Here is a proof requiring only the published Theorem 2.2, not an additional
external determinant estimate. Normalize the real positive matrix at X=1
to have diagonal one by a positive diagonal congruence. Its adjacent
cross ratios stay above 25/6. Subtract (1/100)I. The diagonal entries
remain positive, and an adjacent numerator loses at most (99/100)^2;
a changed denominator can only improve the ratio. The new threshold
(25/6)(99/100)^2 is still above c_*, checked by substituting into its
cubic. The same theorem makes this new symmetric matrix positive
definite. Thus the normalized determinant is greater than 100^(-N)
and at most one, the latter by the Gram/Hadamard inequality.

The exact inequalities f_0<17 and 2z1<1/10 bound the entire real
deposit sum by 170/9. Thus 62<27+35+c h_k<100. Multiply the diagonal terms, restore the
exact binary factor from (P4), and remove exactly the ternary content in
(P6). Every power of two cancels from the real norm expression, leaving
3^F/d times those bounded real factors. This proves (P7). All content
away from two and three remains explicitly inside d.

When both faces are nonsingular, put V=10A+J+11N+R. Equations (P5)-(P7)
show that the degree-paid gain differs from

    [V-log2(3) F+log2 d]/N                           (P8)

by an absolute bounded amount, between -log2(100) and -log2(31/50).
For fixed a=1 its cubic numerator is

    ((20-16log2 3)/3)N^3 + log2 d + O(N^2).          (P9)

The first coefficient is negative. Thus on such orders a subcubic
logarithm of d makes this family's gain tend to negative infinity;
conversely a sufficiently large cubic divisor can repair it. No uniform
upper or lower bound on d is supplied. No statement that every useful
order has nonsingular faces is supplied. Singular faces, a different
priced auxiliary and actual-H1 selection remain outside this conditional
failure. In particular this is stronger than a negative crude lower
estimate, but only under its explicitly tested two-face hypotheses and
the stated content-rate condition.
