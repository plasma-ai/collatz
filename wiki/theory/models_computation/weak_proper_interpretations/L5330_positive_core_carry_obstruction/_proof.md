---
name: theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_proof
desc: "Positive Perron profiles, finite phases and irrational mantissa returns exclude positive cores; stable images and rank-one arguments supply corollaries."
tags: []
sources: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:45:00Z
---

# theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_proof

***

## Positive invertible core

Assume M=F+T is irreducible and the carry equalities hold. A positive
invertible core means a real subspace V invariant under all five matrices,
containing a
strictly positive vector u, such that the restrictions of F,T,B0 to V are
invertible. The other carries preserve V and are invertible there if the
six equalities restrict to V. These are the hypotheses in this section;
they are not asserted for an arbitrary singular tuple.

Put H(n)=alpha A_b(n) u. Since beta and u are strictly positive, there
is a single constant K>=1 with H(n')<=K H(n) along every finite shortcut
segment whose source steps are at least 2. This follows by comparing beta
and u above and below and using weakness of W; K is paid once per entire
finite segment, not once per step. H also inherits the uniform exponential length lower
bound. We will contradict even this fixed-factor version of weakness.

On V, [[theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form/_index|the invertible normal form]] gives U=S exp(N), with S^q=I for some q coprime to six,
N nilpotent, and S,N commuting. Explicitly, U^q is unipotent; set
N=(1/q)log(U^q), using its finite nilpotent logarithm, and S=U exp(-N).
These are real matrices. Conjugating the finite logarithm gives
F^-1 N F=2N and hence F^-1 S F=S^2. If L=floor(log2 n) and
x=n/2^L, then the exact word identity becomes

    A_b(n)|V = S^(2^(-L)*n-1 mod q) exp((x-1)N) F^L|V.

Let rho be the spectral radius of the original nonnegative F. Row growth
implies rho>=lambda>1. There are integers p>=1 and h>=0 such that

    F^L/(rho^L L^h) -> C_j >=0  as L -> infinity with L=j mod p,

where some C_j is nonzero. Enlarge p to be a multiple of the order of 2
modulo q. Here is the standard finite-dimensional justification of the
only spectral fact used: put F into Frobenius block triangular form.
Every peripheral eigenvalue of an irreducible diagonal block is its
Perron root times a root of unity. After positive diagonal normalization,
equality in the triangle inequality for a unit-modulus eigenvector of a
stochastic irreducible block forces its phases to advance by that eigenvalue
along each directed edge. Every directed cycle therefore gives a root of
unity equation. The finitely many peripheral phases admit a common period.
Jordan expansion, taking h to be the largest peripheral block size minus
one, then gives the displayed limits. Nonnegativity of C_j follows from
nonnegativity of every power of F.

For j modulo p and r modulo q, define the polynomial

    H_jr(x)=alpha S^(2^(-j)*r-1 mod q) exp((x-1)N) C_j u.

It is nonnegative on 1<x<2: choose integers n with bit length L, n=r mod q,
L=j mod p and n/2^L tending to x, and use the exact identity and H(n)>0.
Some H_jr is nonzero. Indeed C_j u is nonnegative and nonzero for some j,
since u>0. Irreducibility of M supplies a word w with
alpha A_w C_j u>0. The integers obtained by appending L zero digits to
that fixed prefix have, along a residue class of L, a positive normalized
limit. The same identity expresses it as a value of one H_jr. If that
value occurs at x=1, polynomial continuity makes a neighboring open
interval positive too.

Write a0=3/2, delta=log2(a0), and eta=log2(rho)>0. For each fixed k>=1,
use starting integers satisfying n=-1 mod 2^k and n=r mod q. The Chinese
remainder theorem permits these integers at any limiting mantissa x in
(1,2), because q is odd. They have exactly the needed finite odd prefix

    n -> a0^k*(n+1)-1.

Let ell=floor(log2(a0^k*x)), away from the finitely many boundary values
for this k, and r' = a0^k*(r+1)-1 modulo q. Taking limits in the weakness
inequality with fixed factor K gives

    rho^ell H_(j+ell,r')(a0^k*x/2^ell) <= K H_jr(x).

Set G_jr(y)=2^(-eta*y) H_jr(2^y), 0<y<1, and regard Y=j+y as a point
on a circle of length p. The displayed inequality says

    a0^(eta*k) G_(new j,new r)(new y) <= K G_jr(y),

where Y advances by k*delta and r advances by k iterations of the
permutation r -> (3r+1)/2 modulo q. That map is a permutation because
q is coprime to six. On any residue cycle of length v, return times k
that are multiples of v rotate Y by v*delta on the circle of length p.
This rotation is irrational: a rational value of log2(3/2) would equate
a positive power of three with a power of two.

Choose a point in an open interval where one G_jr is positive, avoiding
the countable set of boundary orbits. Its returns with the same r are
dense, so G at infinitely many unbounded return times is at least some
epsilon>0. The left side then tends to infinity, contradicting its fixed
upper bound K G_jr(y). Thus no positive invertible core is possible.

This is an exclusion of a finite interpretation class, not a construction
of an unbounded orbit. Each k uses an actual positive integer with its
own finite odd prefix. For 3x-1 the same proof uses n=1 mod 2^k and
r -> (3r-1)/2, also a permutation. Bounded cycles are not excluded.

## Stable-image reductions

### Both digit matrices invertible; carry matrices may be singular

Since F,T are invertible, B1=T B0 T^-1 and B2=F^-1 B1 F. Let I1=im B0.
Commutation with F gives F I1=I1. The equality FB1=B0T gives
im B1=I1, and B1=T B0 T^-1 then gives T I1=I1. Also im B2=I1.
Restrict to I1 and repeat. Inductively every Ik=im B0^k is invariant
under F,T and every carry, and F,T restrict invertibly to Ik.

B0 is nonzero by the initial inequality. I1 contains a nonzero
nonnegative column of B0, and is M-invariant. Irreducibility gives a
strictly positive vector in I1 by summing its first d M-translates.
Consequently B0 has no zero row. Its nonnegative powers send a strictly
positive vector to a strictly positive vector, so every Ik contains one.
At the stabilized image V, B0 is invertible, and the positive-core argument applies.

Thus in every dimension the criterion is impossible when F+T is
irreducible and both digits are invertible. No invertibility assumption
on the original carries is needed.

### All carry matrices invertible; digits may be singular

From B0T=FB1 and FB0=B0F, invertibility of the carries gives
im T=im F=:J1. Each carry preserves J1 bijectively: use its commutation
relation for B0 and B2, and B1F=FB2 for B1. Restrict and repeat.
The stabilized images Jk=im F^k are common invariant spaces, and at the
stable space both digit restrictions are invertible. Every Jk contains
F^k 1>0, and all carries restrict invertibly. The positive-core argument applies again.

Therefore a still possible irreducible tuple must have at least one
singular digit and at least one singular carry, and cannot admit any
positive invertible core. This is a necessary condition, not evidence
that such a tuple exists.

## Rank-one digit reductions

This argument uses exact carry equalities; joint irreducibility is one
sufficient reason they hold. All carries B0,B1,B2 are nonzero by the
initial inequalities and the positive row sums of the digits.

If F=u*v^T has rank one, take u>0,v>=0 and f=v^T u>1. Commutation
gives B0u=b0u>0. The equality B1F=FB2 gives B1u=b1u>0; zero would
force the nonnegative B1 to vanish. B1T=TB0 then shows that Tu>0 is
another positive eigenvector of B1, with eigenvalue b0. Positive
eigenvectors of a nonnegative matrix have the same eigenvalue, so
b0=b1=b. Initial B1 gives b>=f^2. From B2F=TB1,

    B2u=(b/f)Tu.

Since B2 commutes with T, B2^k u=(b/f)^k T^k u. Terminal weakness
gives B2^k beta<=T^k beta. Comparing beta to u above and below now
forces b/f<=1, contradicting b>=f^2 and f>1.

If T=x*y^T has rank one, let x>0,y>=0,t=y^T x>1. Commutation gives
B2x=b2x>0. The equalities B1T=TB0 and B1F=FB2 give positive
eigenvectors x,Fx of B1 with eigenvalues b1,b2, so b1=b2=b>0.
Terminal weakness and commutation imply b<=t. Also B0T=FB1 gives
B0x=(b/t)Fx. The two initial inequalities for B0 and B2, applied to x,
give

    (b/t)*alpha Fx >= t*alpha x,
    b*alpha x >= t*alpha Fx.

Hence b^2>=t^3, contradicting b<=t and t>1.

## Relation to other obstructions

The polynomial profile follows from the exact normal form; it is not
inferred from masked weak orientation. The irrational circle coordinate
is continuous, so a finite list of matrices is not being treated as a
finite additive control. The 3x-1 analogue excludes the corresponding
value class while allowing its bounded cycles. No assertion about
5x+1 divergence is used.

The universal common-core extension is false by [[theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/_index|L5332]]. A family of
moving images would require its own profile or another genuinely new
argument; none is supplied here.
