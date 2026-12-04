---
name: theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_proof
desc: "Actual-prefix spectral transfer, eventual algebraic monotonicity, and a rank-versus-degree native comparison."
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:40:00Z
---

# theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_proof

Put N=J-I and v=N^(d-1)c1!=0. Thus N^d=0, and the actual odd
iterate, from any state x, is

    G1^k(x)=sum_(i=0)^(d-1) binom(k,i) N^i x + sum_(i=0)^(d-1) binom(k,i+1) N^i c1.  (1)

Its degree is exactly d, with leading coefficient v/d!, independent
of x. Its nonconstant coefficient vectors span R^d. One way to see
the latter is to homogenize G1: its nilpotent increment has a chain
of length d+1 on (x,1), so the d nonconstant chain vectors are
independent and have last coordinate zero. Equivalently the coefficient
vectors in (1) form a triangular change of basis from that chain.
Restricting k to either parity preserves this affine span, since a
polynomial vanishing at all integers of one parity vanishes identically.

Assume W=L+Q(z) is weak on every native shortcut edge n>=2. Comparing
an initial long ones run with that run followed by zero gives

    Q(Av)>=Q(v)>0.                                              (2)

Hence A is not zero. Write r=rank(A)>=1.

## 1. Spectral transfer with a singular zero map

For odd block length t>=3 set B=2^t and D=B-1. For a mixed block of
value 0<a<D, let M_a be its linear digit product and let
a'=3a mod D, j=floor(3a/D). Then 3a+j=jB+a'. The clipped spectral
radius satisfies

    max(1,rho(M_a')) <= max(1,rho(M_a)).                         (3)

Here is the visibility and suffix argument, including the singularity.
There is nothing to prove if rho(M_a')<=1. Otherwise choose an
eigenvector e over C with eigenvalue of modulus rho(M_a'). If the
output block ends with h ones, then e lies in J^h im(A), because it
is a nonzero-eigenvalue vector of that block. If its initial ones run
has length s, then A J^s e!=0: annihilation there would make the
whole block annihilate e. Therefore the vector polynomial A J^k e
is not identically zero and vanishes at only finitely many real k.

Choose a fixed suffix of length b with input u and output w such that
3u+2=j 2^b+w. For j=0 take b even, u=(2^b-4)/3 and w=2^b-2. For
j=1 take b odd, u=(2^(b+1)-4)/3 and w=2^b-2. For j=2 use
u=w=2^b-1. In the first two cases the output suffix is 1^(b-1)0;
its linear part A J^(b-1) is nonzero on e for all but finitely many
allowed b. In the last case its linear part is invertible. Choose b
accordingly, and call this output linear part H.

For output prefix residue j=0 or 1, the actual states at 2^k-1 with
k respectively even or odd affinely span the whole space by (1).
For residue j=2 use prefixes formed by appending a zero and then h
ones to 2^k-1 with k odd. Their state differences span J^h im(A),
which contains e. In either case these directions contain a vector
on which H M_a'^k has exponential limsup rate rho(M_a'). Real and
imaginary parts may be used for the complex eigenvector.

Take a finite affine basis from the indicated actual prefix family.
Not all its affine output orbits can have a smaller rate: their
differences would then have a smaller rate in a direction containing
e, although H M_a'^k e is the eigenvalue's kth power times He!=0.
Thus some actual output prefix q=3p+j, p>=1, has the required rate
after the suffix. Initial members may be discarded to ensure p>=1;
the polynomial affine spans are unchanged.

Now let m_k have word p (block a)^k (suffix u). Its native odd edge
2m_k+1 -> 3m_k+2 has output word

    (3p+j) (block a')^k (suffix w).

The source affine rate is at most max(1,rho(M_a)), times a fixed
polynomial in k; the output has the larger rate if (3) fails.
Lengths are O(k), and positive definiteness of Q forbids that failure.
This proves (3). Multiplication by three permutes the nonzero residues
modulo D, so (3) is equality around every finite cycle. Neither
arbitrary prefix visibility nor arbitrary preservation by a singular
suffix has been assumed.

## 2. Adjacent spectral radii force a constant characteristic polynomial

For every positive even k, the t=k+1 bit transition
1^k0 -> 1^(k-1)00 has matrices A J^k and A^2 J^(k-1). Since A^2=A,
the cycle equality gives

    max(1,rho(A J^k))=max(1,rho(A J^(k-1))).                     (4)

We use an elementary algebraic-function fact: for a real polynomial
matrix M(x), the function max(1,rho(M(x))) is eventually either
constant or strictly monotone on the positive real axis. To justify
it, take the square-free part over C(x) of its characteristic
polynomial. Outside the finitely many zeros and poles of its
discriminant and coefficients, its distinct eigenvalue branches are
analytic algebraic functions. Their absolute values, including the
identically zero branches, are real algebraic analytic functions
after discarding any further finite zeros. Products with conjugate
branches and positive square roots justify this assertion for nonreal
eigenvalues.

A nonzero algebraic analytic function has only finitely many zeros
on such a ray: otherwise its irreducible polynomial P(x,y) would
have P(x,0) identically zero, forcing P to be a multiple of y and
the function to be zero. Thus the order of finitely many modulus
branches and the constant branch one eventually stops changing.
Their maximum eventually is one fixed branch. Its derivative is
also algebraic, by implicit differentiation. That derivative is
either identically zero or has finitely many zeros, and hence has
a fixed nonzero sign on a further ray. This proves the fact.

The real extension J^x=sum_i binom(x,i)N^i is polynomial. By (4)
the associated clipped radius cannot be eventually strictly monotone,
so it is eventually constant. In particular all eigenvalues of A J^x
are bounded on a real ray. Every characteristic coefficient is both
a polynomial in x and an elementary symmetric function of these
bounded eigenvalues; hence it is constant. At x=0, A is idempotent,
so the characteristic polynomial is

    z^(d-r) (z-1)^r

for every x. In particular rho(JA)=rho(AJ)=1.

## 3. Reset rank versus odd polynomial degree

Suppose r<d. The homogeneous affine matrix of G1 G0 has rank r+1,
because G1 is invertible and the homogeneous matrix of G0 has rank
r+1. Its nonzero eigenvalues are all one: its linear part JA has
characteristic polynomial from Section 2, and homogenization adds
one eigenvalue one. Its Jordan blocks at one have size at most
r+1; the zero blocks die after finitely many powers. Therefore its
kth power is O(k^r).

For j>=1 the native odd edge

    n_j=(20*4^j-5)/3  ->  y_j=10*4^j-2

has source word 11(01)^(j-1)001 and target word 100 1^(2j) 0.
The source state is a fixed prefix, j-1 iterates of G1 G0, and a
fixed suffix, so has norm O(j^r). The target is G0 G1^(2j) z(4).
By (1) and (2), its leading vector is 2^d j^d Av/d!, nonzero.
Thus its squared norm has order j^(2d), versus the source's
O(j^(2r)); the lengths have only order j. This contradicts weakness
when r<d.

## 4. The full-rank idempotent case

The remaining idempotent is A=I. Put

    u(m)=<v,N^(d-1) z(m)>_Q / Q(v).

Since N^d=0 and N^(d-1)c1=v, the odd digit adds one to u. The zero
digit adds the constant delta=<v,N^(d-1)c0>_Q/Q(v).

The actual odd edge with states G1^(k+1) z(m) and G1^k z(3m+2)
gives u(3m+2)<=u(m)+1. For d>=2 this follows from the coefficient
of k^(2d-1) in the norm difference in (1): the top binomial vector
is v, and the next one is N^(d-1)z plus a constant independent of z.
Appending one adds v to that next vector. The common lower terms
cancel in this coefficient. For d=1 the same statement is the
ordinary linear coefficient of a translated squared norm.

Consequently u equals its initial value plus the one count plus
delta times the zero count. The comparisons m=1 and m=4 respectively
give delta<=0 and delta>=1, a contradiction. All ranks are excluded.

## Scope and controls

The nonzero vector N^(d-1)c1 is essential to the argument as stated:
it gives full actual-prefix spans and odd degree d after every reset.
A smaller odd orbit does not justify ambient spectral transfer or
the rank-versus-degree contradiction. The zero map is linearly
idempotent; its affine translation need not make G0 itself idempotent.

Only finite numerals and native 3x+1 comparisons are used. Block
cycles are arithmetic cycles modulo 2^t-1, not native integer cycles.
The positive carry +2 and the multiplier-three transition cannot be
transported to 3x-1 or 5x+1 without rederivation. Bounded control cycles
admit constant weak values, and finite expanding segments establish no
divergence claim.
