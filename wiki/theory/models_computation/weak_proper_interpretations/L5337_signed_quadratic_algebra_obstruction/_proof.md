---
name: theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction/_proof
desc: "Author proof with exact hypotheses, integral comparisons, and stated limits."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction/_proof

***

## Two-dimensional complex odd digit


**Claim.** Take real 2 by 2 matrices F,T, a nonzero real row alpha, and a
positive definite symmetric H. If T has nonreal eigenvalues, then

    W(n)=alpha A_b(n) H A_b(n)^T alpha^T

cannot be both weak and uniformly proper. No carry matrices or block Gram
condition is needed. This includes all similarities of the normal-rotation
family with a normal odd digit.

By a real similarity, assume

    T=[[a,-b],[b,a]], b!=0, r^2=a^2+b^2>0.

Similarity preserves positive definiteness of the transformed H and the
scalar value. Define the positive map on real symmetric matrices

    L(X)=F X F^T+T X T^T,   rho=spectral_radius(L).

### Positive eigenmatrices and the periodic bound

There are positive definite V,U satisfying L(V)=rho V and
L^*(U)=rho U. Here is a finite-dimensional proof of the positivity interface.
For epsilon>0 add epsilon tr(X) I to L. Normalizing by trace maps the compact
convex set of positive semidefinite trace-one matrices into its interior,
so Brouwer gives a positive definite eigenmatrix. Since it is an order unit,
its eigenvalue equals the spectral radius: compare every symmetric matrix
above and below with its multiples and iterate. Let epsilon tend to zero.
Continuity of spectral radius gives a nonzero positive semidefinite Perron
eigenmatrix of L. Its range is invariant under F and T, because the range
of a sum of positive semidefinite matrices is the sum of their ranges.
A rank-one limit would be a real invariant line of T, impossible for nonreal
eigenvalues. Thus V is positive definite. The same argument for the adjoint
gives U positive definite, since T^T also has nonreal eigenvalues. Also rho>0.

Set R=sqrt(rho/2). The signed version of [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|the inverse-period argument]] gives

    spectral_radius(A_v)<=R^|v|                       (SPB)

for every word v. The details that differ from nonnegative matrices are:

The two rows alpha and alpha T span R^2. For any complex right eigenvector
h of P=A_v, some fixed prefix p, empty or 1, has alpha A_p h!=0.
Consequently ||alpha A_p P^k||>=c spectral_radius(P)^k. Positive
definiteness of H turns this into a quadratic lower bound for W.

T is invertible, so appending 1 decreases a norm by at most a fixed
multiplicative factor. It can change a pumped multiple of 3 into a unit.

Use the subadditive functional log||A_w||_F^2. Under fair Bernoulli,

    E ||A_w||_F^2 = 2^(-N) tr(L^N(I)).

Since V is a positive definite eigenmatrix, the exponential rate on the
right is rho/2. Jensen gives an upper bound log(rho/2) for the squared
Lyapunov rate. The same fixed-t inverse periods and then k-limit prove
(SPB). Zero-radius products need no lower-bound argument.

### A two-dimensional trace identity bounds every product

For P=A_w of length N, (SPB) for P and P T gives

    |tr P|<=2 R^N,  |det P|<=R^(2N),
    |tr(P T)|<=2 R^(N+1).

Write P=((x,y),(z,t)). Since tr(P T)=a tr(P)+b(y-z),

    |y-z|<=2(R+|a|) R^N/|b|.

The exact identity

    ||P||_F^2=(tr P)^2+(y-z)^2-2 det P

therefore proves ||A_w||_F<=C R^N uniformly over all words. This is the
step that replaces any assumed nonnegative coordinates or unproved
irreducible-semigroup bound.

### Uniform stationary output and AP averaging

The stationary digit measure

    mu([w])=tr(U A_w V A_w^T)/(rho^N tr(U V))

has every cylinder bounded by C 2^(-N). Its block entropy is at least
N log 2-log C, so its entropy rate is log 2. Stationarity then forces every
block to be uniform. Thus mu is fair Bernoulli, exactly.

The initial-row measure

    nu([w])=alpha A_w V A_w^T alpha^T
            /(rho^N alpha V alpha^T)

has a bounded density with respect to fair Bernoulli, since
alpha^T alpha<=c U. It is a genuine probability measure because L(V)=rho V.
Viewed on binary mantissas it has a bounded Lebesgue density. For each fixed
odd Q, selecting residue a modulo Q among level-N cells therefore gives

    nu(I intersect selected cells)=Q^(-1)nu(I)+o(1),

uniformly over intervals I and residues a. The finite dyadic-step
approximation of the density proves this by the dyadic-step argument described here.

If rho<=2, the uniform product bound already makes W bounded above, so
properness is impossible. Suppose rho>2. Apply the AP estimate to

    n_q=2^K(q+1)-1, m_q=3^K(q+1)-1, 2^N<=q<2^(N+1).

Write P=floor(K log_2 3), gamma=3^K/2^P. Positive definiteness gives
H>=c V. The image residues and the two complementary mantissa intervals
at levels N+P and N+P+1, using the same probability nu, give

    liminf_N rho^(-N) sum_q W(m_q)>=c1 rho^P/3^K,

where c1 is independent of K. Endpoint-cell errors tend to zero by the
uniform product bound. The exact source sum is

    sum_q W(n_q)=alpha L^N(T^K H (T^K)^T) alpha^T.

Since T is r times an orthogonal matrix and V is positive definite,
this is at most C rho^N r^(2K). Also (SPB) implies r^2<=rho/2. Weakness
would require

    rho^floor(K log_2 3)/3^K <= C (rho/2)^K

for every K, which is impossible when rho>2. This proves the claim.

### Scope and first tests

This is an analytic exclusion of the entire stated normal-rotation class. The argument covers nonnormal
real similarities too. The displayed two-dimensional trace identity alone
does not cover general real-eigenvalue pairs or higher dimensions. The next
criterion covers full matrix algebras. A semidefinite H does not satisfy
the observability and lower-bound steps of either result.

The exact trace identity and the whole CP/AP interface are tested on the
signed rational pair F=(5/4)I, T=((3/4,-1),(1,3/4)), H=I, alpha=(1,0).
It has nonreal T, W(n)=(25/16)^|b(n)|, flat stationary output and positive
Perron eigenmatrices. It fails literal weakness at 3->5. This is a control
for the analytic interfaces, not a candidate certificate.

## 4A. Full matrix algebra criterion for signed quadratic values

The same proof extends in any dimension if the real algebra generated by
F,T is the full matrix algebra. Assume alpha!=0, H positive definite and
T!=0. There is then no weak uniformly proper canonical quadratic value.
The proof uses the following replacements for the specifically two-dimensional
steps. Full algebra is a sufficient condition, not a necessary condition
claimed for this exclusion.

First, no nonzero proper real subspace is invariant under both digit matrices,
or under both transposes. The positive-eigenmatrix proof above therefore
gives U,V positive definite in every dimension. The reachable row span from
alpha is the whole row space.

Second, invertibility of T is unnecessary. Put

    G=sum_(j=0)^(d-1) F^j T T^T (F^T)^j.

This matrix is positive definite. Indeed, its row kernel K is the space of
z with z F^j T=0 for 0<=j<d. Cayley--Hamilton makes K invariant under F;
it is annihilated by T, hence invariant under T too. Irreducibility and
T!=0 imply K={0}. Thus among the finitely many suffixes 0^j 1, at least
one retains a fixed fraction of the norm of any row.

To apply the inverse-period lemma, first pump a spectral mode of A_v using
a fixed reachable prefix. Restrict k to an infinite progression on which
the actual numeral's residue modulo 3 is constant. If it is a unit, use no
suffix. If it is zero, the suffixes 0^j 1 all produce a unit. By G>0, one
fixed suffix preserves a fixed exponential lower bound for infinitely many
k. It need not do so for every k. For each inverse depth t, the integer
recurrence has finitely many residue classes modulo 3^(t+1); choose a class
containing infinitely many of these k, then choose its even padding. The
upper product bound is valid throughout that class, so taking k along the
retained infinite subset proves (SPB). This avoids an unjustified claim
that a single suffix works on an entire progression.

Third, choose finitely many word products Q_i=A_(u_i) spanning M_d(R).
The bilinear trace pairing on M_d(R) is nondegenerate: testing with matrix
units recovers every entry. Consequently

    ||P|| <= C max_i |tr(P Q_i)|

for a fixed finite C and every matrix P. Applied to P=A_w, (SPB) gives
|tr(P Q_i)|<=d R^(|w|+|u_i|), and hence the same uniform product bound
||A_w||<=C' R^|w|. No joint-spectral-radius theorem is assumed.

The stationary measure, entropy, positive-density AP argument, and comparison
of actual all-odd segments now proceed exactly as above. For the source sum,
replace the normal-rotation equality by

    ||T^K||^2<=C R^(2K),

already supplied by the uniform product bound. If rho>2 the AP comparison
contradicts weakness, and if rho<=2 the product bound makes W bounded.

**Practical first test:** a basis of word products with full rank modulo a
prime proves that rational F,T generate M_d(Q), hence M_d(R). It is a
cheap exact structural filter before a joint-cone search. The transpose
convention and the actual observed H must still be respected. The finite
test does not extend the theorem to an arbitrary signed linear readout.

The case T=0 is incompatible with a proper quadratic value already on the
all-ones numerals, so it creates no certificate exception.


## AP details and the order of limits

For a probability nu with a bounded density on [0,1), approximate the
density in L1 by a dyadic step function. In each fixed step interval,
level-N cell indices in one residue modulo odd Q have asymptotic
proportion 1/Q, uniformly over a clipped interval endpoint. The L1 error
bounds the error for arbitrary intervals. This proves the AP formula
with Q fixed before N grows. For the two image levels their intervals
partition [0,1), so nu of their union is one; rho>2 only increases the
coefficient at the longer level. The resulting lower-bound constant is
independent of K. Each bounded endpoint shift contributes at most
C*(rho/2)^N, which is negligible after division by rho^N.

The positive-eigenmatrix argument also proves rho>0: if rho=0, the
nonzero range of a positive semidefinite Perron matrix is annihilated
by both digits and is invariant. Irreducibility forces full range,
whence both digits are zero, contrary to the hypotheses. The spectral
radius here is on real symmetric matrices, which is all the proof needs.

For 3x-1 the inverse congruence and odd family have the signs described
in L5334, and the same positive-density comparison applies. No assertion
that every orbit of that map is bounded, or that 5x+1 diverges, is used.
