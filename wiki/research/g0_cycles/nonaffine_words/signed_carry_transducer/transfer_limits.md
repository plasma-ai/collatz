---
name: research/g0_cycles/nonaffine_words/signed_carry_transducer/transfer_limits
desc: "Exact transfer lemmas, their false extensions, carry decoding and the remaining source-selection gap."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/signed_carry_transducer/transfer_limits

***

For a positive word W use C(W), D(W)=2^A-3^K and q(W)=D/gcd(D,C).
A certificate

    nu C(T)-lambda C(S)=k D(T),
    gcd(nu,D(T))=1,   D(T) divides lambda D(S)

implies q(T)|q(S). Multiply by q(S): the right side and lambda q(S)C(S)
are divisible by D(T); cancel the unit nu. Equality needs an inverse
certificate. This is a full-divisibility statement, not merely a radical test.

It does not force the target counts to be proportional. For example
S=(1,2,2,2,2,2,2) has (K,A,D,C)=(7,13,6005,7463), and T=(1,2,2) has
(3,5,5,23). Here C(T)-C(S)=-1488D(T) and D(T)|D(S). The source counts
are coprime. At forcing 6005 the literal source phases are
(7463,14197,12149,10613,9461,8597,7949), and the target phases are
(27623,44437,34829). Period-first rank decreases despite the larger target
maximum. Numerical divisibility at 2 need not come from polynomial
factorization in an indeterminate.

The affine module (1/q)Z is closed under integer affine combinations and
exact removal of two-powers when q is odd. Multiplication can square the
denominator. Defining a native word to have no lower partner in its own or
proportional count classes obstructs exactly those partner constructions.
It does not classify changed-count or polynomial operations, nor rule out
an ordinary-specific hypothesis furnishing a forcing-equivariant consumer.

Likewise q=1 modulo N implies qx=x modulo N for N-integral rational x.
This finite-digit identity does not make a native source ordinary or
transport every source-dependent premise. A nonhomogeneous edge may reduce
to d(PC/D+Q)+R=0. It pins C/D only if P is nonzero. The constant target
Y=1 of word (2) instead gives 1-d=0, with P=0: it pins d and no source
value. This target is trivial, so it refutes that algebraic inference
without providing the required descent.

## Exact nonlocal carry decoding

For fixed K,A, a positive-word carry c has at most one word. For K>1,
require c-3^(K-1) positive and even and set

    e_0=v2(c-3^(K-1)),   c_next=(c-3^(K-1))/2^e_0.

Repeat on K-1 letters with remaining clock A-e_0, requiring enough positive
clock at every step. At the final letter require carry 1 and positive
remaining clock. Substitution into the carry recurrence proves sufficiency;
its odd remaining carry proves necessity and uniqueness.

For h=v2(C(S)+D), decode c'=(C(S)+D)/2^h at the same counts. If successful,
2^h C(T)=C(S)+D, so q(T)=q(S), the literal anchor is Y=(X+d)/2^h and
the inverse is X=2^hY-d. Every complete target phase is positive and
integral at an admitting forcing. Maximum decrease does not follow:

    S=(1,2,1,2,1,4,1,1,2), T=(1,1,1,1,1,1,2,2,5),
    (K,A,q,h)=(9,15,13085,2),
    X_0=68207, Y_0=20323,
    max X=162097 < 367453=max Y.

Both normalized minima exceed 1. The eight-state language supplies an
explicit maximum guard on a subclass of successful decodings.

## Rank and archimedean boundaries

A formal coefficient-closed affine intertwiner between whole word maps
forces their slopes equal. For multiplier 3 this gives
3^(K_S-K_T)=2^(A_S-A_T), hence equality of both counts. This concerns
formal coefficient closure only, not identities at the actual fixed point
or targets of smaller actual primitive period.

For distinct positive odd integer phases with x_min>1 the valid spacing
bound is

    Lambda < sum_i 1/(3x_i)
           <= (1/6) log((x_min+2K-1)/(x_min-1)).

Sort the phases, use x_i>=x_min+2i, and integrate the convex function 1/x
on [x_min+2i-1,x_min+2i+1]. The alternative upper bound
(1/6)log(1+2K/x_min) for the harmonic sum is false already at K=1,x_min=3.
The balanced conductor-13 control passes weak rational size and spacing
tests; it fails full ordinary admission and the retained ordinary floors.

For an admitted two-clock lag interpolation the target exponent is 1
exactly when both paired source exponents are 1. Therefore the number of
non-one letters in the full K-position target is at least that of the
source. Only taking a proper actual period can reduce this number; that
already pays the original period rank. In the five-block offset rule,
a final base exponent at least 2 leaves the run count unchanged. A final
base exponent 1 makes target offsets (0,0,2,1,1) add three non-one letters
against the source offsets (0,0,0,0,4)'s one. This rules out a new run-count
induction from these consumers alone, not every run-count descent.
