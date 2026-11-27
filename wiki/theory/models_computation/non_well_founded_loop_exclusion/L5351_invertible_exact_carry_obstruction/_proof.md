---
name: theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/_proof
desc: "Arithmetic normal form and a compact-phase averaging obstruction for invertible exact carries."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:01:43Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/_proof

All products in this proof use ordinary matrix arithmetic. The leftmost
digit of a numeral is applied first. Thus the six exact carry identities
are

    AF=FA, BF=TA, CF=FB, AT=TB, BT=FC, CT=TC.                 (1)

The scalar function g reads the binary digits below the leading 1, starting
at a and ending with r^T. We assume only

    g(2n)>=g(n) for n>=1,
    g(n)>=g((3n+1)/2) for odd n>=3.                         (2)

No convergence assertion about integer orbits is used.

## 1. Algebraic reduction of all six carries

Put U=T F^{-1} and V=F U F^{-1}. Invertibility and (1) give

    B=U A, C=V A, A U=U V A.

The identity BT=FC, after substituting these expressions and cancelling
the commuting invertible factors A and F, gives

    F V F^{-1}=U^2 V.

The identity CT=TC then gives V U V=U^3 V. Cancel V and U to obtain
V=U^2. Therefore

    F U F^{-1}=U^2, A U A^{-1}=U^3, AF=FA,
    T=UF, B=UA, C=U^2 A.                                  (3)

Conversely (3) implies each identity in (1), by substitution. All
cancellations are justified by the stated invertibility hypotheses.

Let Lambda be the finite multiset of complex eigenvalues of U. The first
two conjugacy relations in (3) imply that both lambda -> lambda^2 and
lambda -> lambda^3 permute its underlying finite set. None is zero.
Iteration of the first permutation makes every eigenvalue a root of
unity of odd order. Iteration of the second shows that its order is also
coprime to 3. Let m be a common multiple of these orders, with gcd(m,6)=1.
Then U^m is unipotent.

Write k=floor(log2 n), D=2^k. Induction on the binary digits, using
F U^j=U^{2j}F, gives the exact formula

    x(n)=U^{n-D} F^k a.                                   (4)

The case n=1 has exponent zero and k=0. Appending digit b sends the
right side to U^{2(n-D)+b}F^{k+1}a, as required.

## 2. A finite asymptotic form, with all residue factors retained

For every integer j>=0 the entries of U^j are polynomial in j on each
residue class modulo m. Indeed, U^m=I+N with N nilpotent, so for
j=m ell+s the finite binomial formula for (I+N)^ell proves the assertion.
For each nonzero complex eigenvalue lambda of F, its Jordan blocks give
terms lambda^k times polynomials in k in F^k. Consequently (4) gives a
finite exact sum of terms

    lambda^k k^q P(lambda,q,s,n-2^k),                      (5)

where q is a nonnegative integer, P is polynomial in its last variable,
and s=(n-2^k) mod m. Complex terms combine to give real g.

Here is a convenient bounded form of (5). Put theta=log2(n)-k in [0,1).
Choose a compact subgroup G of a finite product of circles and finite
cyclic groups, with a dense cyclic generator gamma, recording all phases
lambda/|lambda| and k modulo the multiplicative order of 2 modulo m.
Specifically G is the closure of the powers of this tuple gamma. Write
u=gamma^k and t=n mod m. Expanding a polynomial monomial gives

    lambda^k (n-2^k)^j
      = n^alpha (lambda/|lambda|)^k
        2^{-alpha theta}(2^theta-1)^j,
    alpha=log2|lambda|+j.

Thus there are finitely many real exponents alpha and nonnegative
integers q such that, exactly on all positive integers,

    g(n)=sum_(alpha,q) n^alpha k^q H_(alpha,q)(theta,u,t).  (6)

Each H is bounded and continuous on [0,1] times G times Z/mZ when the
two endpoints of the theta interval are kept separate. It is a finite
linear combination of continuous mantissa factors and characters of G,
with finite residue coefficients. It need not match across the circle
cut. The recorded finite component of u determines 2^k mod m, so the
residue s in (5) has not been lost.

The real-valuedness of H on this parameter space follows either by pairing
conjugate terms or by density. For any theta in (0,1), any u in G, any
t mod m, and either prescribed parity, choose arbitrarily large k with
gamma^k approaching u and an integer n within a bounded distance of
2^{k+theta} with the prescribed residue and parity. This is possible
because m is odd. These n realize a dense set of parameters, independently
of the prescribed parity. The same observation will pass (2) to limits.

Delete any coefficient H identically zero on this parameter space. Order
the remaining pairs (alpha,q) lexicographically, first by alpha and then
by q. The leading term dominates all later terms along these sequences.

## 3. The limiting transformations preserve a finite measure

Let beta=log2(3/2), which lies in (0,1) and is irrational: a rational
value would imply 3^v=2^(u+v) for positive integers u,v. On

    X=([0,1) as a circle) times G times Z/mZ

use the product probability measure mu: Lebesgue measure, normalized
Haar measure on G, and uniform measure on the residues. Haar measure here
can be obtained by averaging powers of gamma; it has full support and
is invariant under translation by every element of G.

Define, with h(theta)=floor(theta+beta),

    E(theta,u,t)=(theta,gamma*u,2t),
    O(theta,u,t)=(theta+beta-h, gamma^h*u, (3t+1)/2).        (7)

Residue division by 2 is modulo m. Both maps are invertible and preserve
mu: multiplication by 2 and by 3 permutes the residues, theta is either
fixed or rotated, and the translation in G preserves Haar measure on
each theta fiber. Also

    integral h(theta) dmu = beta.                         (8)

E describes n -> 2n exactly. For odd n tending to infinity away from the
theta cut and its preimage, O describes n -> (3n+1)/2 in the limit. Its
ratio of sizes tends to 3/2, and its binary length changes by h. The +1
perturbation changes theta by O(1/n), while the finite residue change in
(7) is exact. No residue is discarded in taking this limit.

## 4. Nonzero power growth is impossible

Let (alpha,q) be the leading pair and H its coefficient. Divide the even
and odd inequalities in (2) by the positive quantity n^alpha k^q and
use the dense sequences above. Almost everywhere on X this gives

    2^alpha H(Ez)>=H(z),
    H(z)>=(3/2)^alpha H(Oz).                              (9)

If alpha>0, iterate the first inequality backwards. Boundedness yields

    H(z)>=2^{-j alpha} H(E^{-j}z) -> 0,

so H>=0. Its nonzero continuity gives integral H dmu>0. Integrating the
second inequality in (9) contradicts (3/2)^alpha>1.

If alpha<0, iterate the first inequality forwards to get H<=0. Nonzero
continuity now gives integral H dmu<0. The integrated odd inequality
contradicts (3/2)^alpha<1. Thus a nonzero leading coefficient must have
alpha=0.

## 5. The zero-power leading coefficient is constant

With alpha=0, integration in (9) forces equality in both inequalities.
Thus H is invariant, almost everywhere, under E and O and their inverses.
Their actions on theta and u commute. Their commutator E O E^{-1} O^{-1}
acts on the residue as

    t -> t+1/2 mod m.

Since 1/2 generates the additive cyclic residue group, H is independent
of t almost everywhere. Invariance under E then removes u: translation
by gamma has dense powers in G. Equivalently, in the finite character
expansion of H, any character chi with chi(gamma)!=1 has zero coefficient,
and density makes every other character trivial on G.

Invariance under O is now invariance of a bounded theta function under
the irrational rotation by beta. For its Fourier coefficient at integer
j, invariance multiplies that coefficient by exp(2 pi i j beta). All
nonconstant coefficients vanish. Hence H is a real constant C almost
everywhere. Its separate continuity on the interval and continuity on G,
together with full support of mu, make it that same constant everywhere,
including the one-sided values at theta=0 and theta=1.

## 6. Positive powers of the binary length are impossible

Suppose q>=1. The leading contribution in (6) is exactly C k^q, with
C nonzero. Let J be the coefficient at (0,q-1), or zero if absent.
After the leading term, lower powers with alpha=0 and all terms with
alpha<0 are o(k^{q-1}). Divide the two differences in (2) by k^{q-1}.
The next limiting inequalities are

    q C + J(Ez)-J(z) >= 0,
    J(z)-J(Oz)-q C h(theta) >= 0.                         (10)

There is no derivative term from the leading coefficient, since it is
the exact constant C. The +1 perturbation again disappears in the limit.
Integrate (10), use measure preservation and (8), and obtain

    q C>=0, -q C beta>=0.

Since beta>0 and q>=1, C=0, a contradiction. Therefore q=0.

The leading contribution is now an exact constant. Subtract it from g;
the inequalities (2) are unchanged. If any nonzero coefficient remains
in (6), its exponent is negative, which section 4 has already excluded.
Thus (6) is constant on every positive integer, including n=1. This
proves the claim.

## 7. Nonnegative weak carries with irreducible aggregate

Suppose instead that all five matrices are nonnegative and invertible,
and each equality in (1) is a weak entrywise comparison from left to
right. Put S=F+T, V=A+B+C, P=VS and Q=SV. Summing the six comparisons
gives P>=Q entrywise. For every positive integer ell,

    trace(P^ell)=trace(Q^ell),

by cyclic invariance of trace. Any strict entry P_ij>Q_ij lying on a
positive closed walk in the support graph of P would make that walk's
product strictly larger for P than for Q. Every other closed-walk
product for P is weakly larger, since both matrices are nonnegative.
This contradicts the trace identity for the walk's length.

If P is irreducible, every positive entry lies on such a closed walk;
zero entries already agree because 0<=Q<=P. Thus P=Q. The sum of the six
entrywise nonnegative carry slacks is zero, so each slack is zero.
Sections 1--6 now apply. More generally, without irreducibility this
argument forces all six slacks to vanish inside each support strongly
connected component of P. It imposes no equality on entries between
distinct components.

Another sufficient condition for exactness is irreducibility of S itself,
without any invertibility assumption. Let ell and v be positive left and
right Perron vectors of S, with the same eigenvalue lambda. Then

    ell^T(VS-SV)v=lambda ell^T Vv-lambda ell^T Vv=0.

Every entry of VS-SV is nonnegative, and every coefficient in this scalar
sum is positive. Thus VS=SV, and all six individual carry slacks vanish.
This applies separately to an invariant diagonal block. It leaves slack
between blocks, and it supplies no invertibility for a singular block.

## Scope and counterexample tests

The algebraic reduction uses all six exact carries and invertibility.
It applies to homogenized affine interpretations only when those matrices
are invertible. It does not replace a weak carry by equality without a
separate argument, and it assumes a scalar linear output.

Finite residue effects are essential in the proof. For example, the maps
x -> 2x+b and x -> 3x+d on residues modulo 5 give invertible permutation
matrices satisfying all carries. The associated U has order 5, so an
argument treating U as unipotent would omit genuine examples. The compact
phase and residue terms in (6) include them.

Dropping invertibility makes the conclusion false. On residues modulo 3,
the same arithmetic maps have singular ternary matrices. Starting from
residue 1 and outputting the indicator of residue 0 gives g(n)=1_(3|n).
Even steps preserve this value; every odd image has residue 2 modulo 3,
so odd steps weakly decrease it. This nonconstant example satisfies all
six exact carries. The failed proof step would be treating multiplication
by 3 as a residue permutation.

For the 3x-1 control, replacing 3t+1 by 3t-1 in (7) gives a commutator
translation by -1/2, and the same obstruction holds. This is a rejection
of a certificate class, not a proof of cycle exclusion for that control.
The target still needs a finite certificate outside the class excluded
here. Neither rational fixed words nor 2-adic itineraries replace the
positive integer sequences used to obtain the limiting inequalities.
