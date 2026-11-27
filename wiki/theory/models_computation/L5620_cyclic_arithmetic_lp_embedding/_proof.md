---
name: theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_proof
desc: "Explicit cyclic LP pattern."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_proof

***

Work first over Z[m] with algebraically independent X_0,...,X_(n-1).
Indices are cyclic. An LP seed has irreducible exchange polynomials F_i
independent of X_i and with no variable factor. Its exchange Laurent
polynomial is F_i divided by precisely the powers of other seed variables
which cancel exchange-polynomial factors on substitution. Mutating X_i
replaces it by hat(F_i)/X_i. To update another polynomial F_j involving
X_i, set X_j=0 in hat(F_i), substitute that result divided by the new
X_i into F_j, remove common factors with the substituted numerator, and
remove variable monomial factors. These rules, up to coefficient units,
are the definition used here.

Start from F_i=m X_(i-1)+1. Define

    Y_i=(m X_(i-1)+1)/X_i,
    D=product_i Y_i-m^n,
    C_k=sum_(r=0)^(n-1) m^(n-1-r) product_(s=1)^r Y_(k+s).

Composing the n literal equations gives D X_k=C_k. This is an identity
of rational functions, including the closing equation.

For a proper subset A of the cyclic index set, put Y_i in slot i when
i is in A and X_i otherwise. Write I for the inactive complement. For
a slot i other than the sole inactive slot, let j be the previous
inactive index in cyclic order, and let r be its positive distance to i.
The polynomial in that slot is

    N_(j,i)=m^r X_j
      +sum_(t=0)^(r-1) m^(r-1-t) product_(s=1)^t Y_(j+s).

Its exchange Laurent polynomial divides N_(j,i) by the product of the
intervening Y's. If I={k}, the exchange polynomial in the X_k slot is
C_k, without a Laurent denominator. Add n terminal clusters T_k:
D together with all Y_i except Y_k. In T_k the D polynomial is C_k;
each Y polynomial is D+m^n and its Laurent denominator is the product
of all the other present Y's.

These formulas can be checked uniformly from

    N_(j,i+1)=m N_(j,i)+Y_(j+1)...Y_i.

Substitution at an intervening Y_h introduces the factor N_(j,h)
exactly once. This gives precisely the stated Laurent denominator.
An inactive endpoint introduces no extra polynomial factor. The same
recurrence, with substitution and removal of the common numerator
factor, gives the displayed polynomial with that index activated or
deactivated. At the last inactive index cyclic composition removes the
self term m^n X_k and leaves C_k. At T_k equal polynomials D+m^n
normalize against every other present Y. Thus a Y_i mutation replaces
Y_i by the missing Y_k, while a D mutation recovers X_k. Substitution
in C_k rotates its starting index in the first case and recovers the
N-polynomials in the second.

All displayed polynomials are irreducible over Z[m]. For N this follows
from its primitive linear dependence on X_j: its leading coefficient
is m^r, while its constant part is coprime to m. For C_k use its last
Y: the leading coefficient is a product of preceding Y's and is coprime
to the constant part, which includes m^(n-1). Gauss's lemma and degree
one over the fraction field apply. The polynomial D+m^n is linear in D.

Every displayed mixed set is reached by toggling its active indices.
Every T_k is reached from the mixed set whose sole inactive index is k.
The update calculation proves closure under every mutation, so there
are exactly 2^n+n-1 unordered clusters and exactly 2n+1 variables. The
functions are distinct before specialization. Specialization may identify
numerical values; it does not add new rational functions.

For a positive odd integer literal mx+1 cycle, specialize X_i=x_i.
Then Y_i is its actual incoming power of two, and

    product_i Y_i = product_i (m+1/x_i)>m^n.

Consequently D is a positive integer. The complete variable list now
proves positivity and integrality of every cluster value. The same X_i
occurs in its preceding and succeeding literal equations. No rational
rescaling or independently chosen words enter this embedding.

The evidence implements normalization and polynomial updates directly,
then compares the entire predicted pattern in ranks 2,3,4: respectively
5,10,19 unordered clusters and 10,30,76 directed mutations. This finite
replay is a check of the formulas, not the proof of their general scope.

**Verification record.** The general argument is author-recorded. The
exchange rules are stated explicitly; no weighted-graph classification,
general Laurent theorem, or frieze-unitarity theorem is a premise.
The case n=1 is deliberately excluded because a self-dependent exchange
polynomial is not a seed of this definition. The positive integer 3x+1
fixed point is handled directly by 3x+1=2^a x, which forces x=1.
