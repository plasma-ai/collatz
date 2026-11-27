---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/logical_scope
desc: |
  Dirichlet containment, source-induced anisotropy, derivative and degree losses, and ordinary integrality.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/logical_scope

***

### Dirichlet containment: proved, with limited scope

For rho in Z_2 let

    D_V(rho) = {(a,b) in Z^2 : a+b rho = 0 modulo 2^V}.

It has determinant 2^V. Any integral affine image J whose forms all
have precision V is a sublattice, so its successive minima in a fixed
norm are no smaller.

If rho=a/b is rational in lowest terms, b is odd. For a vector
(u,v) not on the exact-root line, the integer

    b u+a v

is nonzero and divisible by 2^V. Therefore

    ||(u,v)||_1 >= 2^V / max(|a|,|b|).

Any two independent vectors include one off the root line. Consequently
a bound lambda_2(J_n) <= 2^(V_n-omega_n) with omega_n unbounded proves
irrationality of this fixed rho. This is a direct determinant/value
argument; no claim of equivalence is needed.

This implication applies when the cofinal bound is proved for the
fixed formal bank without relying on its being a positive integer.
It does not show that every possible arithmetic repair in this frame
must prove irrationality. A construction using additional consequences
of an actual positive integer orbit need not extend to rational banks.
Neither implication between the full L527 statement and this fixed-bank
irrationality statement has been established here. This is not a proof
of either nonimplication.

### Image anisotropy need not come from bank approximation: false as stated

The assertion that an image is thin exactly when its bank has an
anomalously good rational approximation is false for images with an
uncontrolled odd index.

Take V=2m and rho congruent to 2^m modulo 2^(2m); the remaining digits
can be any irrational tail. The Dirichlet lattice has 1-norm successive
minima 2^m and 2^m+1. For odd K>2^(2m), set

    J = Z(2^(2m),0) + Z(-K 2^m,K).

Then J is a primitive-content sublattice of D_V of odd index K.
Its first minimum is 2^(2m), and its second is at least K, since
any vector with nonzero second coordinate has that coordinate of
absolute value at least K. The bank's Dirichlet lattice is balanced;
the source restriction made J thin.

The exact test m=4,K=65537 gives

    minima(D_V) = (16,17),
    minima(J)   = (256,65553).

Thus source-induced anisotropy and bank-induced small rational
approximation remain separate. DD does not prohibit proving a bound
from an explicit source construction. It only says that finite
congruence exclusions could also be obtained from the bank digits.

### Polynomial version: degree and the first-jet loss are necessary

For D>=1, D independent polynomials of degree at most D may all vanish at a
given rational point; they cannot all have a double zero there.
Therefore one obtains a nonzero value or first derivative, not
necessarily a nonzero value.

For rho=a/b in lowest terms, b odd, degree at most D, and
h=max(1,|a|,|b|),

    b^D Q(a/b) and b^(D-1) Q'(a/b)

are integers. A nonzero value with precision V has size at most
||Q||_1 h^D; a nonzero derivative with precision V-ell has size
at most D ||Q||_1 h^(D-1). A correct sufficient irrationality
criterion for these jet certificates is

    (V-ell-log2(D max ||Q||_1))/max(1,D) -> infinity,

with an escaping family at those indices. A full spanning family of
D+1 polynomials gives a value and does not need the derivative loss,
but it still needs the degree-normalized rate. These corrections
leave L3001 and the actual closing inequalities intact.

### A real-place shortcut also needs actual source arithmetic

A polynomial of very small integer coefficient height can have an
exponentially small nonzero value at 2/3. For every D there is
B_D with coefficients in {-1,0,1}, constant coefficient ±1, and

    B_D(2/3)=3^(-D).

Construct backwards from a_D=1. For i=D,...,1 choose b_i in {-1,0,1}
with b_i 2^i congruent to a_i modulo 3 and put
a_(i-1)=(a_i-b_i 2^i)/3; set b_0=a_0. Induction gives
|a_i|<=2^(i+1), hence |a_0|<=2. The final numerator identity is odd,
so b_0=±1. The identity proves the displayed value. For example
1-z-z^3 has value 1/27.

This defeats the inference that a subexponential coefficient norm
alone prevents a tiny denominator value in a real Padé approximation.
It is not a counterexample inside the actual reset kernel. Orders
1 through 128 were checked exactly as a control.


## Bilateral and three-place identities

Here q=3/2, phi_h and H are defined in [the transport argument](transport.md),
and Hbi(w)=sum_(j in Z) q^(-phi_h(j))w^j.

### Bilateral completion

**Proved identity, not an escape theorem.** The reflection
phi_h(-h-l)=phi_h(l) and shift phi_h(l+h)=phi_h(l)+l+h give

    H(w)=Hbi(w)-sum_(m=1)^(h-1) w^(-m)-w^(-h)H(1/w).

Both tails converge in Q_2 at every nonzero rational w, because their
quadratic valuations dominate the linear power of w. For
w_0=2q^(-d), the reflected point cannot be on its q-orbit: that
would make 4 a power of 3/2, impossible by its 3-valuation and then
its 2-valuation. The same check excludes another bank point 2q^(-d').
Thus the exact failure point is a missing arithmetic relation to the
second partial-theta value, or a separately effective simultaneous
construction. That relation is unproved here, not proved nonexistent.
The identity follows by reindexing the two convergent tails.

### Three places and ordinary integrality

**Recurrence proved; the unrestricted ordinary-integer equivalence for arbitrary 2-adic banks is false.** Let d_j be any positive unit-gap tape,
P_N=sum_(j<N)d_j, and

    sigma_N=sum_(m<N)2^m q^(-P_m),
    u_N=3^P_N 2^(-P_N-N)(u_0+sigma_N).

If u_0=-sigma_infinity in Q_2, then

    u_N=-sum_(r>=0)2^r q^(-(P_(N+r)-P_N)),

which is an odd 2-adic integer, with v2(u_N+1)=d_N+1. This
does not by itself make u_N an ordinary integer. For the constant
tape d_j=3, sigma_infinity=1/(1-16/27)=27/11 in Q_2, and
u_N=-27/11 at every N. Every u_N is odd in Z_2, but none is in Z.

The correct ordinary-integer implication adds u_0 in Z. The finite
recurrence then expresses each u_N with a power-of-two denominator;
2-adic integrality removes that denominator and gives u_N in Z.
Positivity and the correct initial-state chart are further hypotheses
for an actual positive orbit. This is where the ordinary-integer hypothesis enters.

The 3-adic congruence obtained from the displayed recurrence is an exact consequence of the
recurrence for every u_0 in Z_3, because its u_0 term is divisible
by 3^P_N. It gives no new exclusion inequality here. Likewise the
real shifted-tail identity is exact and retains a small fractional
part, but obtaining a sufficiently small **integer** difference needs
all multipliers and affine terms paid. The statement that these
identities alone give no new smallness is justified; a universal
prohibition on combining places would not be justified.
