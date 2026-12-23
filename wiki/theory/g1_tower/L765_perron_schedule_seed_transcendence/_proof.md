---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof
desc: |
  The run sums give the seed identity. The finite-place Subspace
  Theorem confines a tail and a fixed number of terms to finitely
  many proper subspaces under a putative value relation. Growing
  valuation gaps exclude each subspace.
tags: []
sources: []
created: 2026-10-20T01:15:00Z
updated: 2026-12-22T21:23:32Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof

The setting and conclusion are those of
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765]].
All bounds below concern one fixed pair of initial vectors. No uniform
constant over the whole family is claimed. Fix an embedding of the
algebraic numbers into C_2. Section 7 uses the finite-place Subspace
Theorem directly on the two series. The torus calculation in Section 6
is separate.

## 1. The recurrence and the finite cone

Let M have rows

    (0,1,0,0,0), (0,0,1,0,0), (0,0,0,1,0),
    (0,0,0,0,1), (1,1,0,0,0).

The ordinary matrix action shifts the state of U_{j+5}=U_{j+1}+U_j.
Its characteristic polynomial is p(X)=X^5-X-1 and its determinant is 1.
It is primitive: its directed graph is strongly connected and has cycles
of lengths 4 and 5. For an entirely finite certificate, all entries of
M^17 are positive. The polynomial has a unique positive root rho>1,
since it is negative on [0,1] and strictly increasing thereafter.
Any root z satisfies |z|^5<=|z|+1, so |z|<=rho. Equality forces z
positive by equality in the triangle inequality for z+1.

The polynomial p is irreducible over Q. Modulo 3, its value is 2 at each
element of F_3. Its remainders modulo the three monic irreducible quadratics
X^2+1, X^2+X+2, X^2+2X+2 are respectively 2, X+2, X+2.
A reducible polynomial of degree five has an irreducible factor of degree
at most two, so these tests prove irreducibility modulo 3 and hence over Q.

Positive right and left Perron eigenvectors are

    v=(1,rho,rho^2,rho^3,rho^4)^t,
    ell=(1,rho^4,rho^3,rho^2,rho)^t.

By irreducibility in characteristic zero the five roots are distinct.
Diagonalizing M, the projection onto the rho eigenspace is
v ell^t/(ell^t v). Thus for every fixed positive rational column b,

    M^k b = rho^k v (ell^t b)/(ell^t v) + o(rho^k).            (1)

In particular, every component is bounded above and below by positive
constant multiples of rho^k for large k. For every nonzero rational row a,
irreducibility gives a v != 0, and (1) gives

    |a M^k b| -> infinity.                                  (2)

The absolute value in (2) is the real absolute value of that rational
number. It does not assert that an arbitrary linear recurrence has no
zeros: the positive column and rational independence of v are essential.

Every fixed linear combination of shifts of W and N satisfies the same
recurrence. Thus each of the six streams in the statement does. Positive
initial entries propagate, and (1) shows that each stream tends to infinity.
In particular d_j,g_j>0 for every j, so the stated infinite word exists.
There are infinitely many runs and gaps, and their endpoints tend to infinity.

For the explicit witness, the six initial rows are

| Stream | Entries at j=0,1,2,3,4 |
| --- | --- |
| d_j | 5, 6, 7, 8, 9 |
| g_j | 2, 2, 2, 3, 3 |
| D_j=5d_j+2g_j-3d_{j+1} | 11, 13, 15, 19, 18 |
| Q_j=3d_{j+1}-2g_j | 14, 17, 20, 21, 27 |
| Q_{j+1}-Q_j | 3, 3, 1, 6, 4 |
| h_{j+1}-h_j | 1, 2, 3, 2, 3 |

These are finite linear inequalities in the ten initials, after extending
the recurrence only as far as the displayed tests require. Simultaneous
positive integer dilation preserves all of them. This defines the entire
family proved here; the inequalities are sufficient, not claimed necessary.

## 2. The word, seed, and exact signed streams

Put

    r_j=N_j-N_0,  A_j=W_j-W_0,  e_j=r_j+d_j.

Block j occupies [r_j,r_{j+1}), with its ones on [r_j,e_j) and its
zeros on [e_j,r_{j+1}). Thus r_0=A_0=0 and

    O_t=A_j+min(t-r_j,d_j)  for r_j<=t<=r_{j+1}.

The rational partial sums S_t converge in Z_2: their summands at position
t have 2-adic valuation at least t. They give the cylinder seed in the
statement. Indeed, if C_0=0 and
C_{t+1}=3^{w_t}C_t+w_t 2^t, induction gives C_t 3^{-O_t}=S_t;
the residue -S_t modulo 2^t is compatible with the next prefix.

Set

    a_j=2^{r_j}3^{-A_j},  b_j=2^{e_j}3^{-A_{j+1}}.

Summing the finite geometric progression over the ones of block j gives

    sum_{h=0}^{d_j-1} 2^{r_j+h}3^{-(A_j+h+1)} = a_j-b_j.

Consequently, for every J>=1,

    S_{r_J}=1+sum_{j=0}^{J-1}(a_{j+1}-b_j)-a_J.             (3)

All three sequences a_J, a_{j+1}, b_j tend to zero 2-adically as their
indices tend to infinity. Passing to the limit in (3) yields

    -nu(w)=1+sum_{j>=0}(a_{j+1}-b_j).                       (4)

This is an identity of convergent infinite series, not an inference from
a modular match.

## 3. A single ten-variable carrier and analytic gauge

Write z=(x,y) with two blocks of five variables. For a matrix with
nonnegative integer entries, its monomial action is
(Tz)_i=product_l z_l^{T_{il}}. Take T=diag(M,M), and write
q_j=e_1^t M^j. Then

    F_1(z)=sum_{j>=0} x^{q_j},  F_2(z)=sum_{j>=0} y^{q_j}.

The exponent vectors are distinct, since q_j v=rho^j. Their total
degrees grow like a positive multiple of rho^j, by (1). The series are
therefore well-defined formal power series and converge uniformly on
each closed polydisc of radius R<1 over C_2. In particular they are
analytic on the open unit polydisc.

Use exactly the point alpha in the statement. The exponent columns in
its two blocks are

    v_2(alpha)=(MN, N+(M-I)W),
    v_3(alpha)=(-MW,-MW),                                    (5)

where N and W now denote the initial columns. Every numerator exponent
is positive. Under T^k, the two valuation columns in (5) are multiplied
by M^k, so all orbit points alpha_k=T^k alpha lie in the convergence
domain and tend to zero. Coordinate identities are

    (alpha_j)_1=2^{N_{j+1}}3^{-W_{j+1}},
    (alpha_j)_6=2^{N_j+d_j}3^{-W_{j+1}}.

With c=3^{W_0}/2^{N_0}, multiplying these two streams by c gives
respectively a_{j+1} and b_j. Equation (4) is exactly

    -nu(w)=1+c(F_1(alpha)-F_2(alpha)).                       (6)

For the displayed witness, the first and second numerator-exponent
columns are (47,55,64,75,87) and (45,53,62,72,84), and both
denominator-exponent columns are (35,41,48,56,65). In particular the
normalizing factor in (6) is 3^30/2^40, and cannot be suppressed.

There is one functional system, with ten independent variables and
three functions. For f=(1,F_1,F_2)^t,

    f(z)=A(z)f(Tz),
    A(z) has rows (1,0,0), (z_1,1,0), (z_6,0,1).

Let Y(z) have rows (1,0,0), (F_1(z),1,0), (F_2(z),0,1). Then

    A(z)=Y(z)Y(Tz)^{-1},
    A(z)A(Tz)...A(T^{k-1}z)=Y(z)Y(T^kz)^{-1}.               (7)

Both Y and its inverse are analytic in the stated domain; all these
matrices have determinant 1. Thus the system has an explicit analytic
gauge to the identity and no orbit singularities. Formula (7) fixes the
gauge convention without identifying the two equal-radius variable
blocks as two systems for a purity theorem. The value argument below
uses the two evaluated series directly.

## 4. Functional linear independence

In fact 1,F_1,F_2 are linearly independent over K(z) for every
characteristic-zero coefficient field K. Clear the denominators of a
putative relation to obtain

    P_0+P_1 F_1+P_2 F_2=0,  P_i in K[x,y].                 (8)

Give the first-block monomial x^a the real weight a v. The first-block
weights appearing in P_0 and P_2 F_2 form a finite, bounded set.
Those in P_1 x^{q_j} lie in rho^j+E, where E is the finite set of
first-block weights in P_1. Since rho>1, these translates are disjoint
for distinct sufficiently large j, are above the weights of P_0 and
P_2 F_2, and are above all translates with the finitely many smaller j.
If P_1 is nonzero, the polynomial P_1 x^{q_j} is nonzero for any such
j, and none of its monomials can cancel against another summand of
(8). This is a contradiction. Hence P_1=0. Interchanging the blocks
proves P_2=0, and then P_0=0.

In particular, every nonzero constant linear combination of F_1 and
F_2 is a nonpolynomial power series. Section 7 proves independence
at alpha separately.

## 5. DIV* and the TENDING horn on the literal word

At the jth anchor the score is B_{r_j}=3d_j-2r_j. Direct subtraction
gives

    B_{r_{j+1}}-B_{r_j}=-D_j<0.                             (9)

Within a run the score drops by 5 at each step, and within a gap it
equals -2t. Also

    B_{r_{j+1}}+2e_j=3d_{j+1}-2g_j=Q_j>0.                 (10)

Thus the next anchor dominates every point in the preceding gap.
Together with (9), this shows that all anchors are pd and that the
maximum future score after an exit is the next anchor's score.
All the relevant maxima are attained: anchor scores tend to minus
infinity by (9), and gap scores do as well. No hypothesis that the
word is realized by an integer is used.

At a point of depth a in run j, t=e_j-a and B_t=5a-2e_j.
The next anchor supplies the only possibly larger later maximum, so

    pd(t) iff 5a>=Q_j.                                    (11)

There are no pd points in its gap by (10). Since Q_j tends to infinity,
for any V choose J such that Q_j>5V for every j>=J. For every
t>=r_J, pd(t) now implies a_t>V. This is the eventually-always
TENDING quantifier. It also gives recurrent pd anchors, rather than
relying on vacuity. Equations (10)–(11) reproduce the relevant
word-level clearance statements of L577(E) directly; the source
claim's positive-orbit maximum theorem has not been applied to an
unrealized word.

For real divergence, h_j-h_0>0 for j>0 gives
3A_j>=2r_j. Hence

    P_{r_j}=3^{A_j}/2^{r_j}
            >= (3^{2/3}/2)^{r_j} -> infinity,              (12)

because 9>8. Inside a block P_t increases across the ones and
decreases across the zeros, so its minimum is at one of the two
block endpoints. Equation (12) therefore proves P_t->infinity
at all integer times. Finally S_t>=0 in the real ordering, and
P_t(1+S_t)->infinity follows. This proves DIV* separately from H1.

## 6. Every proper torus coset meets the orbit finitely

Let (u,v) be a nonzero integer row of length ten, split into two
rows of length five. Apply its character to alpha_k. Equation (5)
gives

    v_3(alpha_k^{(u,v)})=-(u+v) M^k MW.                   (13)

If u+v is nonzero, (2) with the positive column MW shows that the
absolute value of (13) tends to infinity. If u+v=0, then u is
nonzero, and instead

    v_2(alpha_k^{(u,-u)})
       =u M^k [MN-N-(M-I)W]
       =u M^k (M-I)(N-W)
       =u M^k (g_0,...,g_4)^t.                            (14)

The last column is strictly positive, so (2) again applies.
Consequently a nontrivial character cannot take a fixed value at
infinitely many alpha_k. If that value occurs at one of these rational
points it is itself rational. Its two valuations are fixed, whereas
at least one of (13) and (14) grows without bound in absolute value.

A proper coset of a connected algebraic subgroup of G_m^10 has a
nontrivial character constant on it. Indeed, choose a nonzero Laurent
polynomial vanishing on the coset with as few terms as possible.
There are at least two terms. Translation by any subgroup element
multiplies all terms by the same scalar, since otherwise subtracting
a scalar multiple would cancel one term without canceling all of them.
The ratio of two distinct monomials is therefore constant on the coset.
Thus its intersection with the orbit is finite. In particular no finite
union of proper cosets covers an infinite tail of the orbit.

## 7. Value independence at the place above 2

Write the terms from Section 2 in increasing order of 2-adic valuation,

    Y_j=2^{r_j+d_j}/3^{A_{j+1}},   X_j=2^{r_{j+1}}/3^{A_{j+1}}.

By Section 3, sum X_j=c F_1(alpha) and sum Y_j=c F_2(alpha), where
c is a nonzero rational. Thus a dependence would give

    lambda_0 + sum_{j>=0} (lambda_1 X_j + lambda_2 Y_j) = 0  (15)

with algebraic coefficients and at least one of lambda_1, lambda_2
nonzero. Fix these coefficients. Let K be the number field they
generate in C_2, v its induced place above 2, and S the archimedean
places, the places over 2 and 3, and all denominator places of the
coefficients. Both X_j and Y_j are S-units. Write |.|_u for the
extension of the usual absolute value at p raised to
[K_u:Q_p]/[K:Q], also at infinity. With natural logarithms and
v_2(2)=1 we have

    -log |x|_v = gamma v_2(x),  gamma = [K_v:Q_2] log(2)/[K:Q] > 0.

**Valuation gaps.** In the order Y_j, X_j, Y_{j+1}, the consecutive
2-adic valuation differences are g_j and d_{j+1}. Both tend to
infinity. For any fixed finite set of nonzero coefficients in K,
these gaps eventually exceed the spread of the coefficient valuations.
Thus on a sufficiently late tail, even after deleting arbitrary terms
and multiplying each remaining term by any of those coefficients,
the valuations strictly increase. They tend to infinity for an
infinite series. Every nonempty such sum, finite or infinite, has
the valuation of its first term.

**Height of the tail.** By (15),

    T_k = sum_{j>=k} (lambda_1 X_j + lambda_2 Y_j)
        = -lambda_0 - sum_{j<k} (lambda_1 X_j + lambda_2 Y_j). (16)

The finite expression makes T_k an S-integer in K. The infinite one
and the valuation gaps give, after dropping zero terms,

    -log |T_k|_v >= gamma r_k - O(1)                         (17)

for all sufficiently large k. Write H(a)=product_u max(1,|a|_u) for
scalar height. Every unit in the finite sum has real size at most
2^{r_k} and denominator dividing 3^{A_k}. At each place first bound
the coefficients by max(1,|lambda_0|_u,|lambda_1|_u,|lambda_2|_u).
At infinity the remaining factor is at most (2k+1) 2^{r_k}, raised
to the local normalizing power. At finite places it is at most
|3^{-A_k}|_u by the ultrametric inequality. The local normalizing
powers sum to one over each rational place. Multiplying gives

    log H(T_k) <= r_k log 2 + A_k log 3 + log(2k+1) + O(1)
               <= 4 r_k                                     (18)

eventually, since A_k<=r_k and r_k>=2k.

**One fixed system of forms.** Choose a positive multiple J of five
such that 2^{J/5}>16/gamma. Since r_{k+5}=r_k+r_{k+1}+N_0,
we have r_{k+5}>2r_k and R=r_{k+J}>16 r_k/gamma for k>=1.
Take the vector xi=xi(k) in K^n, n=2J+1, with coordinates

    xi_0=T_k,   xi_{2i+1}=Y_{k+i},   xi_{2i+2}=X_{k+i}  (0<=i<J).

Its projective height H_p(xi) is the product of the maximum coordinate
norms ||xi||_u over all places. It is at most the product of the scalar
heights. Each unit has scalar height at most 3^R, by its numerator
and denominator. Hence log H_p(xi)<=B R for B=4+2J log 3 and large k.
With epsilon=gamma/(4B), (17) and (18) give

    log H(T_k) + epsilon log H_p(xi)
        <= 4 r_k + gamma R/4 < gamma R/2 < -log |T_{k+J}|_v  (19)

for all sufficiently large k.

Use coordinate forms at every u in S except that at v we replace
the zeroth form by

    Z_0 - sum_{0<=i<J} (lambda_2 Z_{2i+1} + lambda_1 Z_{2i+2}).

Its value at xi is T_{k+J}. The coefficient of Z_0 is 1, so the
forms remain independent even if one stream has coefficient zero.
All the forms L_{u,i} are fixed as k varies. Outside S the maximum
norm of xi is one, since T_k is integral there and all the other
coordinates are units. Each unit has product of norms one over S
by the product formula. Thus the normalized product is

    product_{u in S} [(product_{0<=i<n} |L_{u,i}(xi)|_u) / ||xi||_u^n]
      = H_p(xi)^{-n} |T_{k+J}|_v product_{u in S, u!=v} |T_k|_u
      <= H_p(xi)^{-n} |T_{k+J}|_v H(T_k)
      < H_p(xi)^{-n-epsilon}

by (19). The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place
Subspace Theorem in Evertse and Ferretti (2013), Section 1.1,
equation (1.1)]] puts these nonzero vectors in finitely many proper
K-linear subspaces. We use the qualitative statement on pages 513–514.
The library checked the statement against the print and did not verify
the theorem's proof.

**Excluding the subspaces.** One fixed nonzero K-linear form
sum_i beta_i Z_i must vanish on xi(k) for infinitely many k. Expand
beta_0 T_k using the infinite sum in (16). In the first J blocks
the coefficients of Y_{k+i} and X_{k+i} become

    beta_{2i+1}+beta_0 lambda_2,   beta_{2i+2}+beta_0 lambda_1.

If beta_0 is nonzero, at least one stream survives beyond these
blocks. If beta_0 is zero, some displayed coefficient is nonzero.
After dropping zeros, all coefficients belong to a fixed finite set,
including beta_0 lambda_2 and beta_0 lambda_1 when nonzero.
Apply the valuation-gap argument with this set, now that the form
is fixed. For every sufficiently large k the resulting nonempty
series is nonzero, a contradiction. This rules out (15) and proves
the claimed linear independence of the three values.

Finally, if nu(w) were algebraic, (6) would be a nontrivial
algebraic linear relation with coefficients 1+nu(w), c, -c.
This contradiction proves its transcendence. A 2-adic integer with
only finitely many nonzero binary digits is a nonnegative integer,
so the asserted TIF* conclusion follows.

## Scope and standing

This is an author proof at tier 0. The
[reviewed argument](evidence/assets/verification_2026_10_20/reviewed/assets/proof.md)
uses a general analytic coset theorem in Section 7. The
[common-scale counterexample](_refutation.md) defeats that inference.
The direct application of the Subspace Theorem above needs no coset
theorem, Mahler lifting theorem or general nonvanishing condition over
C_2. It gives no conclusion on L527 outside this finite cone.
