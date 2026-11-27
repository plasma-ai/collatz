---
name: theory/g1_tower/L3990_qualified_derivative_faces/_proof
desc: "Qualified derivative faces, nonconsecutive head bounds and exact displacement certificates."
tags: []
sources: []
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T07:45:00Z
---

# theory/g1_tower/L3990_qualified_derivative_faces/_proof

***

## 2. Notation and the content-free bound

Use the complete word 1110 followed by 1^(7+5i+epsilon_i)0(11010)^(5+i), epsilon_i=popcount(i) mod 2. The complete original heads alpha_k and source xi are defined in [[theory/g1_tower/L3981_two_prime_complete_price/_proof|the source normalization]]. Set:

    lambda=3^32/2^40,
    D_(N,a)(X)=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)),
    A_k(X)=27X+alpha_k,
    v2(A_k(xi))=20k^2+67k+11+epsilon_k,
    v3(alpha_k)=-(16k^2+37k).

Write D=sum c_j X^j, r<N, d=N-r, and Q=primitive(D^[r]). Let

    k2=-40 sum_(i<N) binom(a+2i,2),
    B2=v2(D^[r](xi))-k2,
    Delta3=v3(binom(N,r)c_N)-min_(j>=r) v3(binom(j,r)c_j),
    J'=log2(||Q||_1/|lead Q|).

For a nonzero source value, the following bound holds:

    gain(Q) <= B2 - log2(3) Delta3 - J'.                  (D0)

Proof: write D^[r]=kappa Q. At each prime the valuation of kappa is the minimum coefficient valuation. In particular v2(kappa)>=k2, and v3(lead Q)=Delta3. Since lead Q is a nonzero integer, its magnitude is at least 3^Delta3. Substitute in the gain.

There is a slightly stronger bound. The original slope determinant has v2(c_N)=k2, so the leading two-power also survives with valuation
`v2 binom(N,r)+k2-v2(kappa)`. Counting both leading prime powers cancels v2(kappa) and proves

    gain(Q) <= B2-v2 binom(N,r)-log2(3) Delta3-J'.        (D0+)

Both statements allow every six-free content factor. No assumption E=1 is made. The full critical pencil has roots in (-3,-1), by L3983's real matrix estimates, which use only the uniform head bounds and apply at every a>=1. Rolle's theorem therefore gives d<J'<2d for every derivative.

For comparisons below define the *relaxed* bound

    U(N,r,a)=B2-log2(3) Delta3-d.                         (U)

Then gain(Q)<U. The actual J' terms differ between polynomials and cannot be omitted from an exact difference of bounds that retain them. The difference formula is exact for U, not for two bounds retaining their distinct J'. D0+ can further subtract v2 binom(N,r).

## 3. Binary canonical placement: proved on the stated selection, open generally

The evaluated Y^r coefficient is expanded by a tail row set I and column set J of size d, and complementary slope minors. Tail entries have valuation

    87(a+i+j)+11+epsilon_(a+i+j).

Every tail minor has valuation at least `87 da+87(sum I+sum J)+11d`. Every slope minor is at least as large in valuation as the globally least slope minor, on rows and columns d,...,N-1, with its unique diagonal permutation. A noncanonical tail placement increases `sum I+sum J` by at least one. Thus it is at least 87 places above the canonical *raw* bound.

Consequently, if the actual canonical tail determinant has excess less than 87, the first d rows/columns win. To identify that excess with omega2=v2(det W_(a,d)), L3981 also requires omega2<28+10a. The clean sufficient residual condition is therefore

    omega2 < min(87,28+10a).

One must not silently replace this by omega2<87 alone in the L3981 substitution. On a=1, d=0,3,4,5 modulo six, L3983 proves omega2=0, so both conditions are discharged and

    B2(N,r,1)=H0(d)=(80d^3+201d^2+13d)/3.                (B)

This is an all-order statement for that d selection, for every N>=d. It does not settle all binary singular windows or arbitrary moving starts.

## 4. Nonconsecutive head divisibility: proved

This is the missing input for a rigorous nonsingular version of P-ter.

L3981 normalizes each head to

    h_k=1+D u^k+t v^k Z_k,
    v3(D)=13, v3(u)=6, v3(t)=14, v3(v)=16,
    Z_k in Z_3,
    original head entry = K rho^k h_k,
    v3(K)=0, v3(rho)=-53.

Here h_k includes every original deposit; this is the proved complete-head decomposition, not a truncation. For increasing I=(i_0,...,i_(d-1)), J=(j_0,...,j_(d-1)), d>=2, define

    L_a(I,J)=13+6a+6(i_(d-2)+j_(d-2))
        +(d-2)(14+16a)+16(sum_(q<d-2) i_q+sum_(q<d-2) j_q).

Then

    v3 det(h_(a+i+j))_(I,J) >= L_a(I,J).                 (M)

Proof: expand by the two rank-one matrices 1 and D u^(a+i+j), and the integral residual t v^(a+i+j)Z_(a+i+j). At most one selected column can come from each rank-one summand. The least possible valuation uses both, since replacing a residual by the u mode saves `1+10a+10(i+j)>0`, and replacing a residual or u mode by the constant mode also saves valuation. For each row and column set, rearrangement assigns weight zero to the largest index, weight six to the second largest, and weight sixteen to the other indices. That is exactly L_a. Residual minors are integral, so cancellation can only increase the valuation. This also proves the bound for all terms omitting either rank-one mode.

Restoring K rho^k gives

    v3(head minor) >= -53(da+sum I+sum J)+L_a(I,J).       (M')

In this bound the coefficients of successive ordered head indices are -37,...,-37,-47,-53. Increasing any selected head index by delta therefore decreases the bound by at least 37 delta, including when its position in the sorted set changes.

For d=1 the exact normalized head valuation is zero. No formula (M) is asserted with nonexistent second-largest indices.

## 5. Canonical ternary coefficient theorem: proved under omega<10

Set b=a+2r and, for d>=2,

    e0(d,b)=16d^2+(16b-54)d+57-26b,
    F(N,r,a)=3r+32r binom(a+r-1,2)
                 -53d(b+d-1)+e0(d,b).                   (F)

For every coefficient c_r with d>=2,

    v3(c_r) >= F(N,r,a).                                (F0)

The canonical placement has slopes in rows/columns 0,...,r-1, and heads in r,...,N-1. Its slope minor has the unique reverse-permutation minimum; its head bound from (M') is exactly the displayed F.

To prove that no other placement has a smaller lower bound, exchange a head row i<r with a slope row j>=r, keeping the slope's matched column v. Put delta=j-i. The slope decrease is

    delta[32(a+i+v)+16delta-16].

The head-bound decrease is at least 37delta. The total improvement is at least

    delta[32(a+i+v)+16delta+21].                         (E)

Column exchanges are identical. Sorting all misplaced rows and columns proves (F0). Every noncanonical placement lies at least

    32(a+r)+5                                             (E1)

above F: minimize (E) using delta>=r-i, 0<=i<r, v>=0. The endpoints of the resulting concave quadratic give (E1). For r=0 there are no competing row/column sets.

Now let

    omega=v3 det W_(b-1,d-2) < 10.

L3981 supplies the complete canonical head valuation `-53d(b+d-1)+e0(d,b)+omega`. Since (E1)>omega, the canonical block cannot cancel against another placement. Therefore

    v3(c_r)=F(N,r,a)+omega.                              (T)

Moreover c_r is the unique coefficient attaining the minimum three-valuation in D^[r]. For consecutive j in the range of (F),

    F(N,j+1,a)-F(N,j,a)
       =16a^2+64aj+21a+48j^2+26j-11 >=26.               (I)

The d=1 and d=0 exact endpoint costs are above the extension of F needed in this comparison: e0(1,b)=19-10b<=0 for their b>=3, and e0(0,b)=57-26b<=0 for b>=5. Thus every later coefficient's raw lower bound exceeds F(N,r,a)+omega. Hasse binomial valuations are nonnegative, and the constant derivative coefficient has multiplier one. This proves the minimum assertion without any assumptions on the later residual determinants.

This theorem discharges P-ter on every nonsingular residual window with omega<10. It is not a theorem at a singular W, or at omega>=10.

## 6. Corrected derivative comparison: proved on the residual-qualified windows

Let a=1, d>=2 lie in the binary selection in section 3, and suppose both

    omega_b=v3 det W_(2r,d-2)<10,
    omega_1=v3 det W_(0,d-2)<10.

Sections 3 and 5 give all inputs, so no P-gr assumption is needed. In particular

    eta3c(d,1+2r)-eta3c(d,1)
       =2r(16d-26)+omega_b-omega_1.                      (G)

The coefficient of the shifted start is linear in d. A term proportional to d^2 r is not this nonsingular shift formula. Under these hypotheses the difference of relaxed bounds is exactly

    U(d+r,r,1)-U(d,0,1)
      =-log2(3)[v3 binom(d+r,r)
          +dr(48(d+r)+42)+52r-(omega_b-omega_1)].        (D)

It is strictly negative for r>=1. D0+ subtracts another v2 binom(d+r,r). This proves the desired domination on the stated windows, not on every derivative order and start.

The cubic term, with r/d tending to rho, is

    [80/3-16l-48l rho(1+rho)]d^3,  l=log2(3).

Thus along any such residual-qualified sequence with d tending to infinity and

    liminf r/d > 0.016897665334819956...,

the gain is eventually negative regardless of E. The threshold is the positive solution of `48l rho(1+rho)=80/3-16l`. Strict slack is needed to dominate lower-order terms. This is an exact asymptotic implication, not a rounded universal cutoff.

Small r remains a real exception to this content-free argument. At N=40,r=1,d=39 the binary residual is a unit, the shifted ternary residual has valuation four, and section 5 applies. The relaxed upper bound is +5118.003448666539 bits (D0+ improves it to +5115.003448666539). This is not a positive actual gain; it demonstrates why the negative finite bound through N=24 cannot close all derivative orders. For r=o(d), the original full-content bill still demands approximately `(64l-80)d^3/3` bits of residual content, about 84.5 percent of the maximal Vandermonde cubic content. No such dividend is proved.



## 7. Singular placement certificates


The nonsingular theorem is not enough to justify global P-ter. Direct literal-head determinant valuations show

| N | r | d | b | excess tau beyond e0(d,b) |
|---:|---:|---:|---:|---:|
| 24 | 8 | 16 | 17 | 680 |
| 32 | 8 | 24 | 17 | 232 |
| 40 | 16 | 24 | 33 | 1160 |

Their W residuals are singular. The simple placement margin (E1) is smaller than tau in some rows, so that argument genuinely stops there.

A repair can compare **every possibly competitive placement**, not a sample. For a head set I write its displacement from the canonical set as

    mass(I)=sum_(k<d)(r+k-i_k).

These differences are a nonincreasing partition with parts at most r. From (E), every unit of row or column displacement costs at least

    c=32a+16r+21.

Indeed for any exchange with i<r<=i+delta, the bracket in (E) is at least c. Therefore a placement of total row/column mass s>tau/c is already later than the exact canonical term. Enumerate the finitely many partitions at s<=floor(tau/c); use (M') to discard any whose stronger actual lower bound is already late; compute only the remaining head minors. Slope-minor valuations are exact from their unique reverse permutation.

This procedure is exhaustive **for that fixed coefficient**, because every unenumerated set has a proved larger bound. It is not an all-order proof until the surviving comparisons are controlled uniformly.

First tests:

- N=24, r=4,...,12: every potentially competitive minor is later. At r=8 seven competitors need actual determinant evaluations and the least margin is 182 ternary places.
- N=40, r=14,...,18: all survive in favor of the canonical term. At r=16 seven actual competitors remain after pruning; the least margin is 342 places.
- The direct head values for all r at N=24 agree with the values implied by the retained full polynomial. Direct heads were also computed for all r at N=32,40. Those latter head computations alone do not verify every polynomial coefficient.

**Exact remaining singular obligation:** uniformly compare the residual valuation of the canonical head minor with the residual valuations of these displaced minors, or derive a head excess bound small enough that (E) settles them. This input is unknown, not refuted. Rank alone gives no such comparison.



## Integrality and controls

Every polynomial uses one original X. At a positive integer M, a nonzero value obeys v2(P(M))<=log2||P||_1+deg(P)log2 M. A formal source or independent finite realizers do not supply one such M. The seed-seven zero Delta(s)=9(s-7)/4096 remains an actual zero. The signed 3x-1 cycle through five changes the sign guard, and multiplier five changes the prime costs; neither bounded-depth control cycle has this growing grammar. No displayed ternary formula is transferred to multiplier five. The arbitrary-H1 supplier and six-free content estimates remain open.
