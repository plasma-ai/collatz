---
name: theory/g0_cycles/unit_support/L10153_local_pell_screening/_proof
desc: |
  Exact recurrence, matrix-period and irrational-rotation arguments delimit local junction screens.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10153_local_pell_screening/_proof

***

## Fixed finite congruences


Let U_-1=0, U_0=1, U_(h+1)(X)=2X U_h(X)-U_(h-1)(X), and for odd j=2h+1
put W_j=U_h+U_(h-1), V_j=U_h-U_(h-1). The elementary identities are

    (X-1) W_j(X)^2 = T_j(X)-1,
    (X+1) V_j(X)^2 = T_j(X)+1.

They follow from the exponential expressions or the recurrences. Consequently
each odd lift of an ordinary base u->v, exponent a, has the literal row

    n=u W_j(6u+1)^2 -> v V_j(6u+1)^2,
    3n+1=2^a v V_j(6u+1)^2.

For odd j, both factors are odd, so the displayed exponent is the actual
valuation. If the base input and j are prime to 3, the lifted input remains
prime to 3.

Use the two fundamental ordinary rows 7->11 and 11->17, both exponent 1.
A putative matched junction needs

    W_j(67)=V_J(43),
    n_out=11 W_j(67)^2 = n_in=11 V_J(43)^2.                (B)

The bases are fundamental: 43^2-462*2^2=1 and
67^2-1122*2^2=1, and y=1 gives neither an integer square.

Fix any modulus M. The matrices

    A_X = [[2X,-1],[1,0]]

are invertible modulo M. Choose a common period L, enlarged to a multiple
of 6 and 11. An explicit sufficient period is the lcm of 6,11 and
p^e(p^2-1) for all p^e dividing M: SL_2(F_p) has p(p^2-1) elements, and
successive binomial lifting of I+pB supplies the p^(e-1) factor.
For J=1+2L and j=1+4L, the recurrence gives

    W_j(67)=V_J(43)=1 mod M,
    j=J=1 mod 6,  v_11(j)=v_11(J)=0.

The matched retained-prime law and endpoint congruence are satisfied, yet
W_j(67)>V_J(43) because both its index and argument are larger. Both
unmatched lifted rows are actual positive ordinary unit-3 equations.

The first tests use M=66, 55440 and 1902700800. This is an all-M construction
of congruent nonmatches, not a search for an actual source cycle.

**False repair:** a fixed finite collection of residue tests, uniformly over
unbounded indices, excludes all these local matched candidates. Index- or
height-dependent moduli, full support equality, cyclic compatibility and
exponentially fine separation are outside this statement.

## A prime primitive at both full indices

A primitive common prime can occur at both full odd indices, even with the
retained-prime law and endpoint congruence satisfied.

Take

    g=7, s=3, r=1, j=13, J=91, incoming exponent a'=4,
    outgoing base 343->515, incoming base 37->7,
    W=W_13(2059), V=V_91(223).

Both bases are fundamental, checked by the least solutions for radicands
21630 and 777. Both indices are odd and prime to 3. The exact endpoint
condition would be

    7W=V.                                                (C)

The retained-prime law holds:

    (r-s)v_7(g)=-2=2(v_7(j)-v_7(J)),
    v_7(W)=0, v_7(V)=1.

The endpoint congruence also holds:
7j = (-1)^((J-1)/2) J mod 14. Prime 181 divides W and V exactly once.
Direct recurrences show their first positive odd zero indices modulo 181
are respectively 13 and 91. Thus it is primitive in each specified odd
factor sequence at the **full** index, and is a lost prime on each side.

Nevertheless 7W=9 mod 11 and V=7 mod 11. Therefore (C) is false.
The evidence retains the exact factors, including

    W=4877793103398047769481,

and the complete integers of both lifted ordinary rows, verifying their
actual exponents 1 and 4. Their proposed shared states are distinct. This
single witness makes no claim to classify all primitive-prime overlaps.

**False repair:** primitive-factor existence, even at both full indices,
forces disjoint loss supports or supplies the required junction. This witness
satisfies the stated local conditions. It does not
satisfy the full equality, coefficient return or source-cycle hypotheses,
and so does not refute simultaneous mixed-index incompatibility.

## Fixed relative-height precision

The large height mismatch in the congruence construction above suggests requiring close heights as
well as the congruences. At any fixed relative precision this also fails.
Put

    alpha=67+sqrt(4488), beta=43+sqrt(1848).

Then

    W_j(67)=(alpha^(j/2)-alpha^(-j/2))/sqrt(132),
    V_J(43)=(beta^(J/2)+beta^(-J/2))/sqrt(88),

and hence

    log(W_j/V_J)
      = [j log alpha-J log beta-log(3/2)]/2
        +log(1-alpha^(-j))-log(1+beta^(-J)).               (D)

The ratio log alpha/log beta is irrational. Otherwise positive powers of
alpha and beta would agree. Their two distinct quadratic fields have
intersection Q, so this common positive norm-one rational would be 1,
which is impossible.

For an arbitrary prescribed M, first replace it by lcm(M,66). For this enlarged modulus, start with the unequal congruent pair in the congruence construction above.
Choose an additional prime p not dividing its nonzero factor difference;
such a prime exists and cannot divide M. Preserve both index residues modulo
twice a common matrix period for Mp, with that period also a multiple of 6
and 11. This preserves the half-index recurrence, the residues modulo 6 and
11, and the sign in the endpoint congruence. Along the two index progressions,
irrational rotation makes
j log alpha-J log beta-log(3/2) arbitrarily small, with j,J positive and
arbitrarily large. The elementary density statement follows from the
pigeonhole principle: an irrational rotation has arbitrarily small nonzero
returns, whose successive translates give an arbitrarily fine circle net;
the same is true after any initial index. The exponentially small final
terms in (D) then tend to zero. The fixed mismatch modulo p prevents exact
equality throughout the construction.

Thus congruence agreement modulo M, the matched retained-prime conditions,
and an arbitrarily small *fixed* relative height error can all coexist with
an actual mismatch. This does not cover a precision shrinking with height.

The exact first witness is

    M=66, j=59585329, J=65519125,
    W_j(67)=V_J(43)=1 mod 66,
    W_j(67)=1 mod 13, V_J(43)=4 mod 13.

A rational interval certificate proves

    abs(log(W_j(67)/V_J(43))) < 1/100,

with an exact enclosing interval strictly inside (19/10000,1/500). The square-root endpoints
use denominator 2^160. Logarithms use 70 terms of

    log q = 2 sum_(h>=0) z^(2h+1)/(2h+1), z=(q-1)/(q+1),

after scaling q into [1,2], with the positive geometric tail bound. The
remaining two terms in (D) total less than 2^-99 in absolute value. All
inequalities are verified with rational arithmetic. No enormous lifted
integer is approximated and then treated as equal.

**False repair:** fixed congruence tests plus fixed relative closeness force
or exclude the exact junction. The surviving requirement is exact equality,
or an effective height-dependent separation strong enough to decide it,
and then all simultaneous cyclic conditions. No such bound is proved here.



## Verification and scope

The shared evidence rebuilds the modular examples, verifies the full-index
prime-181 witness and both literal lifted equations, and certifies the displayed
near-height witness using exact rational bounds. Its fixed indices are inputs;
no floating-point search is replayed or used as a certificate. The recurrence
identities follow by induction, while L7884 gives the full-index interpretation.
For the bases 43 and 67 the squarefree radicands are 462 and 1122, and the
least positive norm-one coefficients are 2; coefficient 1 gives no square.
Thus the displayed indices really are full indices.

The all-modulus and all-precision conclusions use the argument above, not a
finite computation. A fixed relative tolerance is distinct from a tolerance
shrinking with the height. The controls remain ordinary rows with different
joining states, not a periodic source or an accepted support-count supplier.
