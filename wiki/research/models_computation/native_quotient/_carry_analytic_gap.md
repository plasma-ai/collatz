---
name: research/models_computation/native_quotient/_carry_analytic_gap
desc: "Exact carry failures, a pole defect in rational approximation, and the extra arithmetic needed for ordinary-integer exhaustion."
tags: []
sources: []
created: 2026-10-28T22:03:39Z
updated: 2026-10-28T22:03:39Z
---

# research/models_computation/native_quotient/_carry_analytic_gap

The native quotient retains all bits, exponents and affine carries.
The open question is why one prescribed positive integer must leave an
unpaid language or meet a lower-rank original. The following constructions
locate failures of proposed progress rules at their actual scope.

## Least lifts and the finite-difference carry

For p=q+1 the stopped map is F_q(u)=ceil(pu/q) on u=0,-1 mod q.
Every length-k branch code has one residue modulo q^k. If(r,y) is a
cell with F_q^k(r)=y, its next lift for s in{0,q-1} is

    t=(s-y)*(p^k)^(-1) mod q,
    r'=r+q^k*t,
    y'=ceil(p*(y+p^k*t)/q).

The branches are distinct modulo q, giving exactly2^k cells. Cells0
and q^k-1 retain the q-adic fixed paths0 and-1; every finite code has
arbitrarily large positive lifts. This counts finite cylinders, not
ordinary infinite survivors.

Let H_k be the least positive representative among length-k cells at q=8.
Complete exact enumeration gives

    H_7=9664,
    H_11=H_12=H_13=H_14=5545023,
    H_15=H_16=891711488.

In particular H_14<H_7^2=93392896. The proposed scalar
supermultiplicative progress law is false. The original
x=2*5545023-5=11090041 reads fourteen native blocks, then exits.
Its continued coordinates are

    5545023,6238151,7017920,7895160,8882055,9992312,11241351,
    12646520,14227335,16005752,18006471,20257280,22789440,
    25638120,28842885.

Its carries d_n=8u_(n+1)-9u_n are
1,1,0,0,1,0,1,0,1,0,1,0,0,0. The q-adic identity for an infinite
continuation would be

    u_0=-sum_(n>=0)d_n*q^n/p^(n+1)
       =-sum_(m>=0)(Delta^m d)_0*q^m.

The second equality follows by expanding (1+q)^(-n-1); at each q-adic
order only finitely many terms contribute. It remains a congruence for
every finite native prefix. Keeping its integral carry gives

    b_0=u_0,     b_(m+1)=(b_m+(Delta^m d)_0)/q.

For the same unchanged integer its values are

    5545023,693128,86641,10830,1354,169,21,4,
    -4,11,-25,54,-113,232,-470.

Thus positivity and decreasing absolute size fail after the original's
eight base-8 digits have been consumed. The generic bound
|(Delta^m d)_0|<=2^m gives only

    |b_m|<=|u_0|/q^m+(2^m-q^(-m))/(2q-1),

which grows. Scaling by2^m gives a bounded real quantity, not a
well-founded integer measure. The missing input is a global restriction
on this same integer's carry, not the representation of the carry.

The closure evidence checks the complete cells through16 at q=8,16,32,
the literal fourteen-block word and every displayed division. No limit
of finite minima is inferred. In fact H_k->infinity is itself equivalent
to the positive-integer exclusion, by nestedness of the integer sets.

## The two-completion generating function

For an assumed nontrivial signed orbit of
[[theory/models_computation/source_elimination/L10061_uniform_signed_band/_index|the uniform signed map]],
put D(z)=sum d_n*z^n and G(z)=sum g_n*z^n. Its exact recurrence gives

    (q-pz)G(z)=q*g_0+zD(z).

At theta=q/p the real value is D(theta)=p*(eta-g_0), whereas in every
Q_l with l dividing q it is -p*g_0. Rational D would have the same
rational evaluation in both completions and would force eta=0, a
contradiction. A finite-alphabet rational series has an eventual linear
recurrence; finitely many state tuples then make its coefficients
eventually periodic. No such recurrence is supplied here.

Infinitely many d_n are units, so D's Taylor radius is1 at infinity
and every finite prime. The real Taylor radius of G is theta; the
identity extends it meromorphically to the open unit disc with a pole
at theta. At each finite prime G has Taylor radius1: radius greater
than1 would make all sufficiently late g_n divisible by that prime,
forcing all late d_n=0. This contradicts the nontrivial signed orbit.

These Taylor statements do not bound maximal meromorphic continuation.
The series1/(1-z) has unit coefficients and Taylor radius1 but is
meromorphic farther. A Borel--Dwork-type strict product gain is not
supplied by the displayed identities. As a precise comparison,
[Kedlaya, Weil cohomology in practice, Theorem11.1.4](https://kskedlaya.org/weil-cohom/chapter-11.html)
gives a sufficient product-of-radii rationality criterion. It is not
invoked here to deduce a GE exclusion; no required overconvergence has
been constructed.

For p=q+1 the Euler transform is

    C(z)=sum_(m>=0)(Delta^m d)_0*z^m=D(z/(1+z))/(1+z).

The substitution w/(1-w) maps the unit disc onto Re(z)>-1/2 with
derivative1 at zero. Its inverse z/(1+z), followed by Schwarz's lemma,
shows that any map from the disc into that half-plane fixing zero has
derivative modulus at most1. The unbounded half-plane therefore gives
no automatic strict conformal gain.

## Rational approximation and its two failed repairs

[[theory/models_computation/source_elimination/L10063_native_carry_pole_defect/_index|L10063 constructs exact integral approximants]]
matching the negative q-adic value at theta. They acquire genuine poles
a<theta. Their residues vanish, but their residue-to-distance ratios
tend to p*eta>0. Removing their principal parts restores uniform real
convergence while changing the arithmetic value by exactly that defect.
Thus finding rational interpolants is not enough; local control at the
evaluation point is the unsupplied step.

The fixed source107 has actual carries0,1,1,0 and boundaries
107,121,137,155,175. Its carry matrix has rows (0,1) and (1,1);
its shifted coordinate matrix has rows (63,71) and (71,80).
Both determinants are -1. These matrices
cannot have the proposed positive-moment structure on nonnegative
reals: the associated quadratic forms would integrate respectively
a square and t times a square. Mere positivity of entries does not
control the approximants' poles.

[[theory/models_computation/source_elimination/L10064_unit_native_hankel_minors/_index|L10064 gives odd Hankel determinants at arbitrary sizes]]
for finite positive native carry words in all three languages. This
refutes growing 2-adic determinant divisibility from finite native
integrality alone. Its initial integer varies with matrix size; it does
not refute a possible eventual estimate with a threshold depending
on one fixed original under an infinite-survival hypothesis.

The exact remaining analytic input is ratio-specific control of the
pole defect, overconvergence, or an eventual determinant/complexity
estimate for that fixed ordinary source. These are prospective tools,
not established implications from the decoder. The full-domain p=3,q=2
positive orbit supplies a countermodel to any ratio-independent theorem
using only bounded carries, positivity and two-completion cancellation.
The three specified ratios and the full Collatz target remain open.
