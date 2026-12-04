---
name: theory/models_computation/L9586_positive_height_transport/_proof
title: "Proof of L9586"
desc: "The height algebra turns word ordering into KC>=2C and native labels into (K-mI)U=sC; positive commuting operators preserve the first inequality and average the labels."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# Proof of L9586

The proof is author-recorded. All cycles mentioned as native consist of
ordinary positive integers. Rational fixed points are used only for the
explicit integrality test.

## Complete word and full modulus

For a word of length p with k odd letters at positions t_j, composition
has the form (m^k z+sS)/2^p, where

    S=sum_(j=0..k-1) m^(k-1-j) 2^t_j,
    D=2^p-m^k.

Here D is odd and coprime to m. Its sign need not be positive when s is
negative. Rotating the word to a least odd height makes
h_j=k0 t_j-p0 j nonnegative with h_0=0. Record also
r_j=u t_j+v j modulo g. In the group ring with y^g=1 put
H=sum_j x^h_j y^r_j. Indices are recovered by

    j=-u h_j+k0 r_j mod k,
    t_j=(h_j+p0 j)/k0.

Thus k unit monomials with distinct recovered indices decode exactly
when their recovered times are integral, have the required torsion
labels, and satisfy 0=t_0<...<t_(k-1)<p.

Modulo |D|>1 put theta=2^v m^u and tau=2^p0 m^(-k0).
All inverses exist. Direct exponent substitution gives

    tau^g=1, theta^k0=2 tau^(-u), theta^p0=m tau^v,
    S=theta^(p0(k-1)) tau^(-v(k-1)) H(theta,tau) mod D.

The prefactor is a unit. These are full-D identities, including g>1;
replacing D by 2^p0-m^k0 would lose information. The case |D|=1 is
tautological. In particular D divides sS exactly when D divides
sH(theta,tau).

This also gives a conditional formal-factor repair. If H=FR in the
group ring, F(theta,tau) is a unit modulo D, and GR decodes to a word of
the same type, source integrality transfers to that word. Its complete
cap must be checked unless the induced transport is positive as below.
This implication does not force such a factorization to exist.

## Rational height algebra and native identity

In A impose x^k0=2y^(-u) as well. The k monomials e_j in the statement
form a basis: multiplication by x^d y^b sends e_j to

    2^floor((hbar_j+d)/k0) e_J,
    J=j-u d+k0 b mod k.

This follows by reducing the x exponent; the torsion change is -u times
the number of reductions. Every Laurent monomial is consequently a
positive, power-of-two weighted permutation. For the source,
C_j=2^a_j, where h_j=hbar_j+k0 a_j, and C_0=1.

K sends coordinate j+1 to coordinate j. Put

    q_j=(hbar_(j+1)+p0-hbar_j)/k0,
    ell_j=q_j+a_(j+1)-a_j,

with indices cyclic. The ell_j are exactly the gaps from one odd letter
to the next. The last gap uses t_k=p. Hence all ell_j>=1, sum ell_j=p,
and KC>=2C. Conversely, any positive dyadic vector C' satisfying
KC'>=2C' gives integral gaps ell'_j>=1 summing to p, so gives one
complete binary word of type (p,k). Choosing a least height and its
odd phase supplies the common monomial normalization in the statement.

For ordinary source odd phases the exact recurrence is
2^ell_j n_(j+1)=m n_j+s. Multiplication by C_j gives

    2^q_j U_(j+1)=m U_j+s C_j,
    (K-mI)U=sC.

Also K^k=2^p I and det(K-mI)=(-1)^(k-1)D, so K-mI is invertible over Q.
These identities concern the ordinary labels of the same source word.

## Positivity and word ordering

P commutes with K and has nonnegative matrix entries. Thus

    KC'=PKC >= 2PC=2C'.

If C' is dyadic, the preceding gap decoder applies. Set U'=PU.
Commutation gives (K-mI)U'=sC', which is precisely the decoded word's
odd recurrence. Invertibility makes U'/C' its unique fixed phase list.

In coordinate j, the ratio U'_j/C'_j is a weighted average of source
odd phases. Distinct phase permutations use distinct odd indices in
every coordinate. Primitivity ensures the corresponding source labels
are distinct: repetition of a label would repeat the deterministic
orbit. Therefore at least two different labels have positive weight in
each average. With N=max n_j,

    0 < U'_j/C'_j < N.

The complete maximum of a positive cycle is (mN+s)/2. Indeed a maximum
cannot have arrived by halving a smaller phase, so it is the image of an
odd phase; m>0 makes the image of the largest odd phase largest. For
the target, every even chain decreases from its first image
(m n'_j+s)/2. Consequently its entire maximum is strictly below the
source maximum, not just its largest odd label.

## Exact ordinary integrality

For any decoded word, all fixed phases have odd denominators dividing D.
If one is an integer, forward composition shows that any other phase
also has denominator dividing a power of two. The two restrictions make
every phase integral. At an odd phase the word numerator S is odd, since
t_0=0 and all other t_j>0; with s and D odd, the integer value is odd.
The odd-to-odd gap recurrence then forces exactly ell_j factors of two
in m n_j+s. Thus the complete itinerary has its prescribed native
parities. This proves the one-phase criterion without independent
residue assumptions.

For P=F/q as in the statement, U'=FU/q. Nativity implies U' is integral
because C' is an integral power vector. Conversely, if q divides every
component of FU, each odd phase U'_j/C'_j has power-of-two denominator;
the odd-D denominator argument makes it integral. When q is odd, one
component suffices: reduce

    (K-mI)FU=q sC'

modulo q and propagate zero around the cyclic rows. Each weight of K is
a power of two and is invertible modulo q. This proof does not require
gcd(q,D)=1. That coprimality is merely a sufficient shortcut, obtained
by inverting K-mI modulo q.

For arbitrary rational P one can instead check a single phase ratio
directly. A common dyadic rescaling of C' and U' changes no ratio.

## Unit nonterminality and signed alternatives

For a nonterminal positive unit 3x+1 cycle, each odd phase exceeds 1.
Multiplying its odd recurrences gives
2^p=product_j(3+1/n_j)<4^k, hence 2k-p>0. A terminal word or its
repetition has 2k-p=0. Every accepted native same-type output is thus
nonterminal. Repeating its word can increase displayed length without
changing its least period or maximum.

For a signed integral F and positive q, positivity of the operator is
unavailable. Nevertheless, if FC=qC' with C' an integral power vector
that decodes, the exact sufficient conditions are

    q divides (FU)_j for every j,
    0 < (FU)_j < q C'_j N for every j.

The same odd-denominator proof gives native phases and the same complete
cap follows. These are actual source-phase inequalities, not automatic
consequences of signed coefficient cancellation.

The construction is valid for the native 3x-1 and 5x+1 controls too.
Only the still-open supplier could distinguish a hypothetical unit
3x+1 source; the transport identities alone do not exclude cycles.
