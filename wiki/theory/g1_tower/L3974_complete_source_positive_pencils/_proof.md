---
name: theory/g1_tower/L3974_complete_source_positive_pencils/_proof
desc: "Positive-root guards for complete original-source Hankel pencils without a cofinal height claim."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3974_complete_source_positive_pencils/_proof

***

[[theory/g1_tower/L3974_complete_source_positive_pencils/_index|Claim and exact scope]].

For a binary sequence epsilon_i, put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5,
    E_n=sum_(0<=i<=n) epsilon_i,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    C=16r^7, h_k=sum_(j<k)f_j,
    Phi(Z)=sum_(n>=0) f_n Z^n, T(Z)=Phi(Z)-f_0.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these exact coefficients and their valuations]]
with the complete blocks `1^(7+5i+epsilon_i)0(11010)^(5+i)`.
After the complete prefix `1110`, the original two-adic source is
`xi=-(35+C Phi(1))/27`; the prefix coordinate is `(27xi+19)/16`.
The value `Phi(1)` in this source identity is a two-adic sum. Its real sum
must not be substituted for it.

## Curvature and root guards

The fully normalized family uses

    A_k(X)=q^-binom(k,2) r^-E_k (27X+35+C h_k).

For every binary defect, all f_k are positive. Indeed z1>z0 and
c1>|c0|. Also f_1<=c0 z0+c1 z1<4/5, while
sum f_k<c1/(1-z1)<29 and C<1. The sequence decreases for k>=1:
writing theta=|c0|/c1<1, its unsigned two-exponential factor has ratio
at most z1/(1-theta); multiplying by r^epsilon and q^k gives a ratio
less than one. These are inequalities of the displayed rational constants. For k>=2 and X>=0,

    A_(k-1)(X) A_(k+1)(X)/A_k(X)^2
      >= (2187/512)(175/179) > 25/6.             (7)

Indeed the scale's ratio is at least r/q, and the head ratio is at least
`35/(35+C f_(k-1)) > 175/179`. These same bounds apply separately to
the slope and intercept sequences.

Sample k=1+2(i+j). Its adjacent curvature is at least (25/6)^4. For any
positive sequence b with curvature at least c, the symmetric Hankel matrix,
after division by the square roots of its diagonal entries, has off-diagonal
entries at distance j bounded by c^(-j^2/2). This follows by summing the
second-difference inequalities for log b. Here the sum of those bounds in
each row is less than one. Both pencil matrices are therefore positive
definite by strict diagonal dominance. Consequently every root of its
determinant polynomial is negative real, and all its coefficients have the
same positive sign. The identical proof works for stride four. This is an
elementary proof for these sampled families, without an external
total-positivity theorem.

For TM specifically, `E_(2j+1)=j+1` and `k/2<=E_k<=k/2+1`.
There is a denser, asymmetric repair with k=1+2i+j. Factor its Gaussian
row/column scales so its entries become

    q^((i-j)^2) b_(1+2i+j)(X),
    b_k(X)=r^(k/2-E_k)(27X+35+C h_k).

For X>=0 these positive b_k lie between `27X+35` and
`(3/2)(27X+64)`. The off-diagonal row sum divided by its diagonal is at most

    2*(96/35)*q/(1-q^3) < 1.                   (8)

The bound also holds separately for the X row and the constant row. A
matrix formed by choosing either type in each row is still strictly
diagonally dominant with positive diagonal, so its determinant is positive
(deform to the diagonal without losing invertibility). Multilinearity in
the rows proves that **every coefficient** of the pencil determinant is
positive. This proves no nonnegative root for all orders, without asserting
that its roots are all real.

These guards do not certify a nonzero value at an arbitrary rational formal
source; they certify nonvanishing at a hypothetical positive integer, which
is the condition actually needed for the integer ceiling.

## Consecutive pencils without cumulative defect scaling

The sampling repair increases the index span. To avoid that price, retain
consecutive indices but define

    B_k(X)=q^-binom(k,2)(27X+35+C h_k),
    D_N(X)=det B_(1+i+j)(X).

Its slope and intercept sequences have adjacent curvature greater than 6:
the lower bound is `(1/q)(175/179)>6`. For curvature c>=6 the normalized
Hankel off-diagonal sum is at most

    2 c^-1/2/(1-c^-3/2) < 60/67 < 1.

For the rational bound use `1/sqrt(6)<5/12` and
`6^-3/2<5/72`. Thus both pencil matrices are positive definite, uniformly
for **every binary defect tape** and every order. All roots of D_N are
negative real. In particular all its coefficients are positive. This guard
does not use TM, a zero estimate for a special value, or an external theorem.

A parity repair uses `r^-ceil(k/2)` in place of 1. After harmless geometric
row/column scales, the extra factor at k=1+i+j is

    alpha+beta*(-1)^(i+j),
    alpha=(1+sqrt(3/2))/2, beta=(sqrt(3/2)-1)/2>0.

Thus each pencil matrix becomes a positive sum of its original positive
definite matrix and a diagonal sign-conjugate. It remains positive definite.
The ceiling normalization is therefore also guarded for every binary tape.
The *floor* normalization at this odd offset has the opposite sign in this
decomposition; its tested positive coefficients are finite data only, not
an all-order positive-definiteness assertion.

At even stride two, k=2+2i+2j, the factor r^(-k/2) is geometric
in the row and column indices. It preserves positive definiteness of
the sampled B pencil. This justifies its root guard, not its price.

## Integrality and controls

If the actual original source were a positive integer M, these guards
would ensure P(M) is nonzero. They make no assertion about a negative
or nonreal formal source. The actual 3x-1 cycle through five has source
5=1+(4/9)sum_(j>=0)(8/9)^j, hence its corresponding head X-1-(4/9)h
has the opposite intercept sign. The 5x+1 cycle through one has inverse
ratio 32/25>1, failing the real convergence used in the head estimate.
The original seed-seven form 9(s-7)/4096 remains an actual zero and is
not a member of a newly asserted nonzero family.
