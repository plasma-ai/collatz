---
name: theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_proof
desc: Exact binary moments and ternary coefficient content prove irrationality of one shallow-interval clock.
tags: []
sources: []
created: 2026-10-30T01:53:59Z
updated: 2026-10-30T01:53:59Z
---

# theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_proof

***

This is a complete author-derived argument for one formal word, with no
independent verification claim. It proves irrationality of the P12 seed
and an unbounded, fully normalized polynomial margin. It does not prove
the arbitrary-H1 supplier or its affine Schur estimate. The polynomial
degree is paid explicitly. The construction follows the auxiliary
Hankel idea of Rochev (2011), but all estimates consumed below are
derived here. No unproved source-specific estimate is a premise.

## Source and original coordinate

The fixed word is the product, for i >= 1, of

    O^(4i+8) E (OE)^i.

Its literal formal H1 property and normalized state recurrence are supplied by
[[theory/g1_tower/L12397_fixed_order_hankel_obstruction/_index|L12397]]. Put C=x0+1 at the original first deep start and

    z_1 = C/2^12,
    z_(i+1) = a_i z_i+b_i,
    a_i = 3^(5i+8)/2^(6i+13),
    b_i = (4^(i+1)-3^(i+1))/2^(6i+13).

Let q=243/64, Q=1/q, x1=2^15/3^13, x2=2^13/3^12, and
T(x)=sum_(n>=0) Q^binom(n,2) x^n in Q_2. Unrolling the recurrence
gives, exactly,

    C2 = (1-4T(x1)+3T(x2))/2.                         (1)

For example the finite sum through n=j-1 is exactly -q_j/p_j when
z_j=p_j C+q_j. The first omitted summand in (1) has valuation tending
quadratically to infinity, so the limit is justified. In particular
this is ONE fixed source, not changing finite realizers.

Set

    alpha1=q*x1=512/6561, alpha2=q*x2=128/2187,
    u_n=4 alpha1^n-3 alpha2^n,
    v_n(C)=q^binom(n+1,2)
       [2C-1+sum_(k=0..n) u_k q^(-binom(k+1,2))].     (2)

These are affine polynomials with coefficients in Z[1/6]. They obey
v_0=2C and v_n=q^n v_(n-1)+u_n. Direct substitution in the source
recurrence gives

    v_n(C)=2^13 (2^13/3^8)^n z_(n+1)(C).              (3)

Thus the original prefix is retained. Define

    D_h(C)=det(v_(i+j+1)(C))_(0<=i,j<h), h>=1.        (4)

Its primitive integer coefficient polynomial W_h is the same, up to
sign, as the primitive polynomial of det(z_(i+j+2)(C)). The factors
in (3) multiply rows and columns by rational scalars and disappear
under complete coefficient content division. In particular this is
the UNNORMALIZED Hankel determinant. Dividing its entries by
q^binom(i+j,2), as in L12397's affine construction, changes the
polynomial and forfeits the content used here.

The degree is h. Indeed the coefficient of C^h is a nonzero scalar
times det(q^(ij)); factoring row and column powers of q reduces it
to a Vandermonde at 1,q,...,q^(h-1). A degree bound <=h would also
suffice for the consumer below.

## Exact nonzero binary valuation

At C=C2, (1) changes (2) into the convergent moment expansion

    v_n(C2)=sum_(s=1,2; ell>=1) w_(s,ell) beta_(s,ell)^n,
    beta_(s,ell)=alpha_s q^(-ell),
    w_(1,ell)=-4 alpha1^ell q^(-ell(ell+1)/2),
    w_(2,ell)= 3 alpha2^ell q^(-ell(ell+1)/2).         (5)

The binary orders of the nodes and weights are

    b_(2,ell)=6ell+7,   c_(2,ell)=3ell^2+10ell,
    b_(1,ell)=6ell+9,   c_(1,ell)=3ell^2+12ell+2.

In increasing node order the labels are (2,1),(1,1),(2,2),(1,2),...
Both b_r and c_r strictly increase. All node orders are distinct, so
v2(beta_r-beta_s)=min(b_r,b_s) for r!=s.

Cauchy--Binet applied first to a finite moment sum, then to its
2-adic limit, expresses (4) as the sum over h-node subsets of the
product of their weights, their nodes (the offset 1 in (4)), and
the square of their Vandermonde. For an ordered subset r_0<...<r_(h-1)
its valuation is

    sum_(k=0..h-1) [c_(r_k)+(1+2(h-1-k))b_(r_k)].

All coefficients of b are positive. Replacing any member by a later
node strictly increases this expression, because both b and c
increase. Hence the first h nodes give the UNIQUE least valuation.
The other terms have larger integer valuations and converge. No
cancellation can remove the least term. Consequently

    v2(D_h(C2))=d_h
       :=sum_(r=0..h-1)[c_r+(1+2(h-1-r))b_r]
        =(5/4)h^3+O(h^2),                           (6)

and D_h(C2) is nonzero for EVERY h. This nonvanishing is established
before assuming any ordinary integer or rational realization.

## Ternary content of every coefficient

Write nu3(P)=min v3(coefficient of P), omitting zero coefficients.
For each nonnegative L define the exponential truncation

    E_L(n)=sum_(s=1,2; 0<=ell<L)
          c_s alpha_s^(-ell) q^(-ell(ell-1)/2)
          (alpha_s q^ell)^n,
    c_1=4, c_2=-3,
    R_L(n)=v_n-E_L(n).

This is an algebraic finite sum, not a purported convergent series
at 3. Expanding (2) backwards from its last summand proves

    nu3(R_L(n)) >= 5Ln-(5/2)L^2-8n,   n>=0.          (7)

Here is the endpoint check, including n<L. If n>=L, the remaining
terms have L<=ell<=n; if n<L, the terms subtracted in excess have
n<ell<L. Each has q-exponent ell*n-ell(ell-1)/2. In either range
ell*n-ell^2/2 >= L*n-L^2/2. Its alpha contribution is at least -8n,
because v3(alpha1)=-8 and v3(alpha2)=-7, even when n-ell<0. The
homogeneous term q^binom(n+1,2)(2C-1) also satisfies (7), since its
valuation exceeds the proposed bound by at least (5/2)(n-L)^2.

Let B be the backward shift in n and define

    A_L=product_(0<=ell<L; s=1,2)(1-alpha_s q^ell B).

It annihilates E_L exactly. The coefficient of B^t in A_L has
ternary valuation at least

    5 sum_(r=0..t-1) floor(r/2)-8t
        >= (5/4)t^2-(21/2)t.                        (8)

Indeed the 2L nodes have valuations 5ell-8 and 5ell-7; every
t-fold product is bounded below by the sum of the t least ones.
Combining (7) at n-t with (8), and minimizing for 0<=t<=2L, gives

    nu3(A_L v_n) >= 5Ln-(15/2)L^2-8n-5L,
    n>=2L.                                         (9)

The quadratic in t decreases through this interval and attains its
minimum at t=2L. This is a bound on EVERY coefficient of the affine
polynomial, not merely its value at C2 or at one rational test seed.

For row i of (4) choose

    L_i=min(floor(i/2),floor(h/3)).

Apply A_(L_i) to that row. Since its order is 2L_i<=i, this is a
unit lower triangular row transformation of the Hankel matrix and
preserves the determinant. The L_i are nondecreasing. Rearrangement
therefore minimizes sum L_i(i+sigma(i)+1) at the reverse permutation,
where every i+sigma(i)+1 equals h. Equation (9) yields the exact bound

    nu3(D_h)>= B_h,
    B_h=5h sum L_i-(15/2)sum L_i^2-8h^2-5 sum L_i
        =(35/54)h^3+O(h^2).                         (10)

To compute the leading coefficient, L_i/h tends to min(x/2,1/3).
The integrals of this function and its square over [0,1] are 2/9
and 5/81. Thus 5*(2/9)-(15/2)*(5/81)=35/54. Floors contribute
O(h^2) only. No presumed anchor-independent odd gcd is used.

## Archimedean cost and complete primitive normalization

Both alpha_s are less than 1/8 in absolute value, and q>1. The
coefficient l1 norm of (2) is therefore less than

    11 q^binom(n+1,2).

The polynomial l1 norm is submultiplicative. Convexity maximizes
the sum of the triangular exponents in a determinant term at the
identity permutation, giving

    log2 ||D_h||_1 <= log2(h!)+h log2(11)+A_h log2(q),
    A_h=sum_(i=0..h-1) binom(2i+2,2)
        =(2/3)h^3+O(h^2).                           (11)

For any nonzero rational coefficient polynomial P, its primitive
integer polynomial W satisfies the exact projective identity

    v2(W(C2))-log2||W||_1
      =v2(P(C2))-log2||P||_1
          +sum_(p odd) nu_p(P) log2(p).              (12)

This follows by scaling P to W and using the product formula for
that rational scalar. It accounts for all denominator clearing and
the complete coefficient gcd. Here all denominators divide powers
of 6, so the p>=5 terms are nonnegative and may be discarded in a
LOWER bound. Equations (6), (10), and (11) give

    v2(W_h(C2))-log2||W_h||_1
       >= d_h+B_h log2(3)-A_h log2(q)
                           -h log2(11)-log2(h!)
       = delta h^3-O(h^2+h log h),
    delta=21/4-(145/54)log2(3)>103/108>0.             (13)

The last strict inequality uses only 3^5<2^8. The explicit rational
lower bound for h a power of 2 is

    d_h+6A_h+(B_h-5A_h)*(8/5)-4h-h log2(h),           (14)

since B_h-5A_h<0. At h=16 this is 16616/5, and at h=32 it is
144024/5. These are consequences of the formula, not inferred
asymptotics from a determinant table.

## Fixed rational consumer

Suppose C2=a/b in lowest terms. Since C2 is 2-adically integral, b
is odd. The integer b^h W_h(a/b) is nonzero by (6) and has size at
most ||W_h||_1 max(|a|,|b|)^h. Its binary valuation consequently gives

    v2(W_h(C2))-log2||W_h||_1
        <=h log2 max(|a|,|b|).

This contradicts (13). Therefore C2 is irrational. In particular
no positive integer realizes P12, or any eventual shift of its
parity tail, since a finite Collatz prefix is an invertible rational
affine change of seed. The paid margin per polynomial degree tends
to infinity. Positivity is not needed for this restricted exclusion.

## Published comparison and remaining scope

[[../library/rochev_2011_q_series_linear_independence/_index|Rochev,
*On linear independence of values of certain q-series*]],
Izvestiya: Mathematics 75 (2011), Theorem 1.1, also covers (1).
Its two points alpha1,alpha2 have ratio 4/3 outside q^Z: the
valuation vector (2,-1) is not an integral multiple of (-6,5).
Its height ratio is lambda=5log2(3)/6<4/3. At P(y)=y, m=2 and
s_1=s_2=1, the printed threshold exceeds 189/116>4/3. Hence the
special source is not beyond the located literature window. The
published theorem's proof is not audited here; (5)--(13) provide
the self-contained mechanism needed for this source instead.

This polynomial construction is not an affine member of K(n,N)
and does not prove an estimate for the entire odd dual in L12392.
Its consumer pays h, rather than treating its cubic gain as affine.
The old affine family still has only L12397's fixed-h obstruction;
an all-h obstruction requires its separate uniform content and real
coefficient bounds. A failed affine family does not obstruct (4).

The limitation is the exact finite exponential form of u_n. Literal
H1 by itself does not imply it. Replacing the last OE in stage i
by EO according to an arbitrary bit epsilon_i leaves every stage's
odd/even counts unchanged and changes the normalized forcing by

    b_i -> b_i+epsilon_i/2^(4i+14).                  (15)

All these formal words remain H1. Outside the deep runs the depth
is bounded by 1, except a possible final O that joins the next deep
run and has depth 4i+13. Every other shallow position is dominated
by the next deep start. Inside the original deep run, the same
comparison as in L12397 bounds a pd offset by floor((12i+6)/5),
so its depth is at least (8i+34)/5. Thus the full tending-depth
quantifier survives every choice of the bits.

The normalized forcing then contains the arbitrary sequence
epsilon_i/4 besides 2-(3/2)(3/4)^i. For epsilon_i supported on powers
of 2 this is not a finite exponential polynomial: otherwise epsilon
would satisfy an eventual constant-coefficient linear recurrence.
A binary sequence satisfying such a recurrence is eventually
periodic, since its finite state tuple determines its next entry.
The power-of-two support has unbounded gaps and infinitely many
ones, so is not eventually periodic. This refutes only the formal-H1
fixed-rank forcing inference; it is not an integer counterexample.

The arbitrary-H1 price theorem must therefore replace the two
annihilator estimates by bounds on the complete variable forcing,
or prove an additional restriction using the one ordinary integer.
The Schur image-kernel alternative and increasing-excess transport
remain open in the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/_index|complete-class sketch]]. The signed and quinary
root controls are not excluded: (6) uses this particular infinite
nonperiodic source, not a generic cycle lattice. The whole argument
does not transfer blindly to multiplier 5; the analogous coefficient
21/4-(145/54)log2(5) is negative. No root allowance or source-seven
discrepancy is altered.
