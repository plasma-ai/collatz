---
name: theory/models_computation/L7724_sparse_deletion_finite_fibres/_proof
title: "Sparse deletion preserves a sparse automatic finite-fibre cut: proof"
desc: "Author-recorded argument with its exact domain, guards and limitations."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Sparse deletion preserves a sparse automatic finite-fibre cut: proof

***

This is the author-recorded proof of [[theory/models_computation/L7724_sparse_deletion_finite_fibres/_index|L7724]].

Let R be an irreflexive transitive synchronous relation on canonical
least-significant-first positive binary numerals, with every halted
shortcut edge n R T(n), n>1. Let S be a regular subset of the positive
integers with |S intersect [1,X]| <= C X^alpha for some alpha<1. Set
B=N_positive minus S and

    F_B = {x in B : {y in B : x R y} is finite}.

Then F_B is regular and has a power saving of the same qualitative form
(with new constants and an exponent below one).

## Derivation

R_B=R restricted to B x B is synchronous, irreflexive and transitive.
Its finite-fibre set is regular: after the source track ends, an infinite
target fibre is exactly reachability of a productive cycle using only
(pad,bit) columns. Complement its source projection inside B. If the
domain-guarded DFA for R_B has s states, finite fibres satisfy

    x in F_B, x R_B y  =>  bitlen(y) <= bitlen(x)+s.       (1)

Indeed an accepted target tail longer than s repeats a state after the
source ends, giving infinitely many canonical targets for that one source.

Suppose a DFA for F_B has an accessible productive strongly connected
component C in which both digit transitions stay in C. Choose a word u
entering C. The affine parity-cylinder construction of L7600 supplies an
expanding periodic point rho with low binary prefix u, period length l,
and block map

    G(x)=rho+lambda*(x-rho),  lambda=3^a/2^l>1, rho<0.

This fragment needs no external theorem: the first |u| prescribed parities
give its binary residue; append enough odd steps to make 3^a>2^l. The
periodic point C_word/(2^l-3^a) lies in the prescribed cylinder because
the denominator is odd and the affine formula has its unique parity
residue. Repeat its finite parity block on positive representatives.

For large M, take the first M binary digits of rho. Their DFA state lies
in C. Fix an integer c with c(1-alpha)>2alpha and put L=ceil(c M).
For each of the 2^L freely chosen following bit strings, append a digit
one and then a path of length at most d to an accepting state in C,
where d is a fixed bound from the DFA size. Each resulting word is
canonical because the automaton recognizes canonical numerals. The forced
one ensures its integer x is at least 2^(M+L), even if the final path is
empty. Different length-L choices give distinct numbers. Thus there are
at least 2^L candidates in F_B, all satisfying

    x == rho (mod 2^M),  2^(M+L) <= x < X=2^(M+L+d+1).

Let t=floor(M/l) and K=tl<=M. Every candidate has the same first K
parities. Since T(n)>=n/2, each intermediate value is at least
2^(M+L-K)>=2^L>1, so the halt guard holds. On this common cylinder
each map x -> T^j(x), 0<=j<=K, is affine with nonzero slope and hence
injective. Also T(n)<=2n for positive n, so T^j(x)<=2^K X.
For each j the number of candidates whose j-th iterate is in S is
therefore at most C(2^K X)^alpha. The union of all these bad sets has
cardinality at most

    (K+1) C (2^K X)^alpha
       <= O(M) * 2^(alpha*(L+2M+d+1)) = o(2^L).

The final equality is precisely the choice of c. For large M one actual
positive candidate has every intermediate value outside S. Its whole
segment lies in B, and transitivity gives x R_B y with

    y=G^t(x)=lambda^t*x+(1-lambda^t)*rho > lambda^t*x.

Its binary length increase tends to infinity with M, contradicting (1).
Therefore no accessible productive component of the F_B automaton is
closed under both digits. In every productive component a fixed positive
fraction of words of bounded length leave that component. An accepted
length-H word visits only finitely many components; multiplying these
exit bounds and summing over its at most d component changes gives
poly(H)*2^H*(1-eta)^(H/d). This is O(r^H) for some r<2, and summing
lengths proves the required integer power saving.

The argument did not require S to be forward invariant. Its purpose was
to retain one fixed integer while avoiding all deleted values along a
long expanding block. Counting only at the endpoints would not suffice.

## Finite iteration: what is proved

Define S_0=empty and, successively,

    S_(j+1) = S_j union F_(N_positive minus S_j).

For each fixed finite j, S_j is regular and has a power saving. This
follows by the claim and finite unions; the constants and exponents may
depend on j. Each S_j is downward closed under R: a successor outside S_j
of a point with finite residual fibre has a residual fibre contained in
that finite fibre.

Thus a certificate cannot be built by finitely many regular strata that
are locally finite in the remaining relation. This extends L7707's first
cut, but does not exclude a general ordinal order.

If R is well founded, every point of finite ordinal rank is in S_1:
all mandatory Collatz paths below it have bounded length and end at one,
and there are finitely many predecessors of bounded depth. Every point
of rank omega lies in S_2, since all its strict successors are in S_1.
Inductively, every point of rank at most omega+j lies in S_(j+2).
Consequently no such R can have its element ranks bounded by omega+j
for a fixed natural j. Its global rank supremum is at least omega*2.
This conclusion is deliberately not stated as omega^2.

## Scope of the limit

The proof supplies new constants and a new exponent at each finite peel.
It supplies no estimate for their countable union. L7725 gives a direct
LSB automatic halving order whose peels all have exponent one half but
whose union is the whole domain. Thus a limit argument must use the odd
edges and additional uniform structure. Neither theorem excludes general
synchronous well-founded comparisons.

The literal signed and quinary cycles contradict the assumptions of an
all-edge strict transitive relation. The same-integer counting argument
does not supply a sign-specific termination theorem for those maps.
