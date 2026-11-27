---
name: theory/g1_tower/L3348_primitive_character_quotient/_proof
desc: Odd saturation and real fibre minimization give the exact primitive-character quotient; Gauss reduction and a Pade division identity supply its finite consumers.
tags: []
sources: []
created: 2026-10-27T02:35:00Z
updated: 2026-10-27T02:35:00Z
---

# theory/g1_tower/L3348_primitive_character_quotient/_proof

***

## Scope and verification record

This is an author-recorded proof of
[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348]],
with no independent review claimed. All norms below are norms of the
coefficient vector in its stated ambient coordinates. In particular,
an image norm is not silently substituted for a lift norm.

## The real fibre metric

Let B be the integer row basis in the statement, J=BT, and
E=BB^t. Both E and J^t E^(-1)J are positive definite on their
respective spaces. For a prescribed row image w, write z=cB.
Its squared norm is c E c^t and its image condition is cJ=w.
Set

    Q=(J^t E^(-1)J)^(-1),
    c_*=w Q J^t E^(-1),   z_*=c_*B.                 (1)

Then c_*J=w. Every other solution c=c_*+h satisfies hJ=0,
and c_* E h^t=w Q J^t h^t=0. Consequently

    ||z||_2^2=w Q w^t+h E h^t >= w Q w^t.           (2)

The minimizer z_* is rational when w is rational. The metric is
independent of the choice of row basis B, since it was characterized
by minimization in the unchanged real coefficient space.

For positive rational coordinate weights omega_i replace E by
B diag(omega_i^2) B^t. The same orthogonality calculation gives
the weighted Euclidean minimum. Every later argument applies
unchanged, with weighted one-norm error in the reconstruction and
the pointwise comparison between the weighted one-norm and the
weighted Euclidean norm. The dimension factor remains sqrt(v).

## The exact odd saturation

Write a row Hermite basis of the image lattice as

    (a,b), (0,c),   a,c>0,   0<=b<c.

Put a_2=2^v2(a), c_2=2^v2(c), and choose b_2 modulo c_2 by

    b_2 = b (a/a_2)^(-1) mod c_2.                  (3)

The inverse exists because a/a_2 is odd. A basis of Lambda_odd is

    (a_2,b_2), (0,c_2).                            (4)

Indeed a vector (x,y) has an odd-denominator lift in the original
basis exactly when x/a and (y-bx/a)/c have odd denominators.
This is equivalent to x=a_2 u and y=b_2 u+c_2 v for integers
u,v. Formula (4) proves both inclusions, including the shear in (3).
In particular the index of Lambda_odd in Z^2 is a power of two.

The slope-divisibility sublattice

    Gamma={w in Lambda_odd:p divides w_1}

has index p in Lambda_odd. A basis is

    (p a_2, p b_2 mod c_2), (0,c_2).               (5)

Reduction modulo the odd prime p is nonsingular on (4), since its
determinant is a power of two. In particular the character
chi(w)=w_2 mod p is nonzero on Gamma: (0,c_2) already witnesses it.
Thus the set in the asserted minimum is nonempty and discrete.
Its positive definite norm has a positive minimum mu.

## Complete content and the equality of infima

Let z be admissible, write g(z)=2^nu o with o positive and odd,
and put

    w=zT/o=2^nu (alpha,beta),
    (alpha,beta)=zT/g(z).

The vector w is integral, belongs to Lambda_odd, and satisfies
p|w_1 and p not dividing w_2. By (2),

    ||z||_2/odd(g(z)) >= sqrt(w Q w^t) >= mu.       (6)

Conversely, a minimizing w has no common odd coordinate divisor.
If h>1 were such a divisor, then h is prime to p, w/h is integral
and lies in the odd saturation, and its character is still nonzero.
Its norm is smaller, a contradiction. Thus gcd(w)=2^nu.

Choose a rational coefficient lift z_0 in the real span of K, with
image w and odd denominators in its B coordinates. It exists by the
definition of Lambda_odd. Choose integer vectors u_1,...,u_s in K
spanning the real zero-image space. For example, a unimodular Hermite
transformation of J gives two image rows and r-2 zero rows. Express
the difference from the fibre minimizer as

    z_*-z_0=sum_i lambda_i u_i.

Let d tend to infinity through positive odd multiples of a common
odd denominator of z_0, and round each d lambda_i to an integer m_i.
Then

    z_d=d z_0+sum_i m_i u_i in K,
    z_d T=d w,   g(z_d)=d 2^nu.                   (7)

Also z_d/d tends to z_*. The primitive image of every z_d is
w/2^nu, so every z_d is admissible. Equations (6)-(7) give the
claimed equality of infima. The normalized integral infimum need not
be attained, whereas the image minimum mu is attained.

The pointwise inequalities ||z||_2<=||z||_1<=sqrt(v)||z||_2,
together with the same reconstruction, prove

    mu <= inf_admissible ||z||_1/odd(g(z)) <= sqrt(v) mu.       (8)

More explicitly, rounding in (7) gives one-norm error at most
sum_i ||u_i||_1/(2d). Arbitrarily large odd d are permitted.
This is division by the complete image gcd, not by coefficient
content. The reconstructed coefficients need not all be divisible by d.

For a fixed original precision V the primitive gain of all these
lifts is exactly

    2^(V-nu)/(|alpha|+|beta|)=2^V/(|w_1|+|w_2|).   (9)

Reconstruction improves the coefficient charge within one direction;
it does not increase that direction's dyadic gain.

## Computing the minimum in two dimensions

Use the inner product defined by Q and a Gauss-reduced basis u,v
of Gamma, ordered so that

    U=||u||_Q^2 <= V=||v||_Q^2,
    |<u,v>_Q|<=U/2.

Such a basis is obtained by interchanging the vectors and subtracting
the nearest integer multiple of the shorter one. Each nonterminal
step decreases the norm of a lattice vector, so discreteness proves
termination. Write v=t u+v_perp, where |t|<=1/2. Then
||v_perp||_Q^2=V-t^2 U>=3U/4. For x,y integers with |y|>=2,

    ||x u+y v||_Q^2 >=4(V-t^2 U)>=4V-U>=3V.

For |y|=1 the best x is zero, up to a possible boundary tie;
for y=0 the shortest nonzero vector is u. Hence u is a shortest
nonzero lattice vector. If chi(u)!=0, it gives mu. Otherwise
chi(v)!=0, since the character is nonzero on Gamma. Every admissible
vector has y!=0, and the displayed inequalities prove that v gives mu.
This proves the exact algorithm, including ties.

Let d_Q be the covolume of Gamma in this metric. If chi(u)=0,
the exact remaining charge is

    mu^2=V=(d_Q^2+<u,v>_Q^2)/U
          <=d_Q^2/U+U/4.                         (10)

An area estimate alone does not bound it. For an explicit family,
take odd H>=1,

    B=((1,0,0),(0,1,H)),
    T=((H,0),(0,1),(0,0)).

Here K is the primitive kernel of the integer row (0,-H,1),
Lambda_odd=Z^2, and

    Q=diag(H^(-2),1+H^2).

For any fixed odd prime p the admissible minimum is
mu=sqrt(1+H^2), attained at (0,1), while
d_Q=p sqrt(1+H^2)/H<=p sqrt(2). Thus bounded area, complete
odd saturation, and even a vanishing first minimum do not force an
affordable admissible direction. This is a countermodel to that
general geometric inference, not a carry-source counterexample.

## Rank two in the full Pade space

Work over any field, let f=sum_(k>=0) f_k q^k, and assume that
H_n=(f_(i+j+1))_(0<=i,j<n) is nonsingular. Let n<N<=2n and
q_0 be nonzero in the field. The rows

    (f_k,...,f_(k-n+1)),  n<=k<N,

are independent, since they are rows of H_n with reversed columns.
The window conditions on deg P<=n therefore have rank
m=N-n-1, so the Pade space has dimension n+1-m.

Its zero-image vectors satisfy P(q_0)=C(q_0)=0. Write
P=(q-q_0)R and C=(q-q_0)D, with deg R,deg D<=n-1.
Since q-q_0 has nonzero constant term,

    ord_q(P f-C)>=N iff ord_q(R f-D)>=N.

The latter is equivalent to D=[Rf]_(<=n-1) and
[Rf]_k=0 for n<=k<N. Those m+1 equations on the n coefficients
of R are independent. Thus the zero-image subspace has dimension
n-(m+1), exactly two less than the original space. Evaluation has
rank two at every nonzero q_0.

[[theory/g1_tower/L3346_linear_complexity_jump_escape/_index|L3346]]
gives nonsingular H_n at every complexity jump. Unbounded complexity
also holds over Q for a source with infinitely many nonzero coefficients
and arbitrarily long zero strings. To see this without a compactness
assumption, bounded complexity by r would give a nested family of
nonempty affine recurrence-solution spaces in Q^r. Their dimensions
can drop only finitely often; thereafter inclusion forces equality,
so one recurrence fits the entire sequence. After its starting index,
r consecutive zeros force all later terms to vanish, a contradiction.
If the complexity were eventually bounded it would be bounded from
the start as well, so its jump values are unbounded.

For an H1 word with infinitely many even steps, the odd-index source
has exactly these zero-string and nonzero-coefficient properties.
This covers sources whose multiplier-prime orders tend to infinity.
An eventually all-odd positive integer 3x+1 trajectory is separately
impossible, since it would require its fixed positive chart bank to
be divisible by every power of two. Thus full-space rational rank
does not require a fixed nonperiodic residue sequence. Passing from
the full Pade space to a prescribed polynomial band still requires
its own rank-two lift; the theorem does not provide it.
