---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof
desc: |
  Proof of the finite-cone Perron theorem: exact word and joint carrier,
  functional independence, TENDING membership, finite intersections with
  proper torus cosets, and value independence from the arbitrary-place
  S-unit theorem with explicit projective-height control.
tags: []
sources: []
created: 2026-10-20T01:15:00Z
updated: 2026-10-20T01:20:11Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof

The setting and conclusion are those of
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765]].
All bounds below concern one fixed pair of initial vectors. No uniform
constant over the whole family is claimed. Fix an embedding of the
algebraic numbers into C_2.

## 1. The recurrence and the finite cone

Let M have rows

    (0,1,0,0,0), (0,0,1,0,0), (0,0,0,1,0),
    (0,0,0,0,1), (1,1,0,0,0).

The ordinary matrix action shifts the state of U_{j+5}=U_{j+1}+U_j.
Its characteristic polynomial is p(X)=X^5-X-1 and its determinant is 1.
It is primitive: its directed graph is strongly connected and has cycles
of lengths 4 and 5. For an entirely finite certificate, all entries of
M^17 are positive. Consequently the Perron eigenvalue rho is real,
rho>1, simple, and strictly larger in modulus than the other eigenvalues.

The polynomial p is irreducible over Q. Modulo 3, its value is 2 at each
element of F_3. Its remainders modulo the three monic irreducible quadratics
X^2+1, X^2+X+2, X^2+2X+2 are respectively 2, X+2, X+2.
A reducible polynomial of degree five has an irreducible factor of degree
at most two, so these tests prove irreducibility modulo 3 and hence over Q.

Positive right and left Perron eigenvectors are

    v=(1,rho,rho^2,rho^3,rho^4)^t,
    ell=(1,rho^4,rho^3,rho^2,rho)^t.

For every fixed column b with positive rational entries,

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
uses their additive equations directly.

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
F_2 is a nonpolynomial power series. This last, weaker fact suffices
for the value argument; no finite rank test supplies either conclusion.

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
points it is itself rational; its two valuations in (13)–(14) are
fixed, which contradicts their unbounded absolute values.

A proper coset of a connected algebraic subgroup of G_m^10 has a
nontrivial character constant on it. Thus its intersection with the
orbit is finite. In particular no finite union of proper cosets
covers an infinite tail of the orbit. This conclusion uses both
valuation blocks; contraction in one scalar weight alone would not
establish it.

## 7. Value independence at the place above 2

Use [[../library/corvaja_zannier_2005_ens/_index|Corvaja–Zannier,
Theorem 1, printed page 78]], with its notation on page 77.
Its input is an algebraic-coefficient power series analytic near zero
over the completion at a fixed place nu of a number field K, and
points beta_k in (K^*)^n tending to zero at that place, with
f(beta_k) in K. Besides near-S-unit coordinates, the theorem requires
the sum of coordinate heights to be bounded by a constant times
-log max_i |beta_{k,i}|_nu; the outside-S height of the values must
be little-o of the projective point height, and their ordinary height
must be big-O of that projective height. It concludes that finitely
many torus cosets cover the points and that f restricts to a
polynomial on each coset. The place is arbitrary in the published
statement; the coefficients must be algebraic.

Suppose, seeking a contradiction, that

    lambda_0+lambda_1 F_1(alpha)+lambda_2 F_2(alpha)=0       (15)

with algebraic lambda_i, not all zero. Then lambda_1 and lambda_2
are not both zero. Put f=lambda_1 F_1+lambda_2 F_2 and
eta=-lambda_0. Choose a number field K containing these three
numbers, with its induced place nu above 2. Choose S containing
all archimedean places, all places above 2 and 3, and the finitely
many denominator places of the lambda_i. Iterating the additive
functional equations gives

    f(alpha_k)=eta-sum_{i=0}^{k-1}
                        (lambda_1 (alpha_i)_1
                         +lambda_2 (alpha_i)_6).           (16)

Thus every f(alpha_k) is in O_{K,S}. The coordinates of alpha_k
are S-units, so their outside-S heights and the outside-S heights
of their inverses vanish. This verifies the theorem's condition (1).

Here are the other height checks; h denotes absolute logarithmic
Weil height, and h(alpha_k) denotes the PROJECTIVE height of its
ten coordinates, without an extra coordinate 1.

First, (1) and (5) give upper bounds O(rho^k) for every coordinate
height, and a lower bound by a positive multiple of rho^k for every
coordinate's 2-adic valuation. Normalizing the chosen place with
respect to K multiplies its logarithm by a fixed positive constant.
Therefore

    sum_i h((alpha_k)_i)=O(rho^k),
    -log max_i |(alpha_k)_i|_nu >> rho^k.                   (17)

This verifies condition (2), as well as convergence to zero. The
coordinate heights themselves tend to infinity, so the zero
outside-S heights also give the required little-o statements.

Second, the ratio of coordinates 2 and 1 is

    (alpha_k)_2/(alpha_k)_1
       =2^{N_{k+2}-N_{k+1}}/3^{W_{k+2}-W_{k+1}}
       =2^{d_{k+1}+g_{k+1}}/3^{d_{k+1}}.

Both exponents are positive. These numerator and denominator
powers are coprime, and hence the ratio has height

    max((d_{k+1}+g_{k+1}) log 2, d_{k+1} log 3) >> rho^k.

The height of a coordinate ratio is at most the projective height
of the whole point: apply the product formula to its denominator
coordinate in the sum of local maxima. It follows that

    h(alpha_k) >> rho^k.                                  (18)

This lower bound cannot be replaced merely by a lower bound for
the sum of coordinate heights.

Third, the elementary height inequalities for sums and products
applied to (16) and (17) give

    h(f(alpha_k))=O(k+sum_{i<k}rho^i)=O(rho^k)
                 =O(h(alpha_k)).                          (19)

Condition (4) follows. Since f(alpha_k) is an S-integer, its
outside-S height is zero, which gives condition (3) by (18).

For completeness the nonzero-value convention causes no problem.
The summand valuations strictly increase in each of F_1(alpha_k)
and F_2(alpha_k), giving

    v_2(F_1(alpha_k))=N_{k+1},
    v_2(F_2(alpha_k))=N_k+d_k.

Their difference is g_k->infinity. If both coefficients in f
are nonzero, for all sufficiently large k the second term has
strictly smaller valuation after coefficient multiplication; their
sum is then nonzero. If one coefficient is zero the same conclusion
is immediate. Discarding finitely many indices is harmless.

All hypotheses of Corvaja–Zannier's theorem are now verified.
Section 6 rules out a finite cover of this tail by proper cosets.
One coset in the conclusion must therefore be the full G_m^10.
The conclusion on that coset says f is a polynomial, also as a
formal power series. This contradicts Section 4. Thus (15) is
impossible and the three values are linearly independent over Qbar.

Finally, if nu(w) were algebraic, (6) would be a nontrivial
algebraic linear relation with coefficients 1+nu(w), c, -c.
This contradiction proves its transcendence. A 2-adic integer with
only finitely many nonzero binary digits is a nonnegative integer,
so the asserted TIF* conclusion follows.

## Scope and standing

This is an author proof at tier 0. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source
audit distinguishes the inspected published proof from imported
Subspace Theorem and S-unit-equation inputs, and records the unresolved
concern about printed Lemma 3]]. Whether that concern affects the
exact-unit consequence used here remains unsettled. The value argument
retains that consequence as a premise; this source qualification is
not a refutation of the claim or a verified repair. No full C_2 version
of AF admissibility condition (c), no general Mahler lifting
theorem, and no conclusion on L527 outside this finite cone is used
or supplied.
