---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/merger_methods
title: "Merger suppliers and their exact failure scopes"
desc: "Unequal-time affine certificates, finite-radius and synchronous barriers, a stronger source-rank supplier, and open bitlength rigidity."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# Merger suppliers and their exact failure scopes

***

These author-recorded alternatives concern the open estimate in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|positive source sketch]].
The obstructions below have specific hypotheses; none is a barrier to
arbitrary global symbolic transport.

## Exact affine mergers

Write a legal shortcut word as F_w(n)=(3^q n+B_w)/2^t. A second word
of length u and odd count q' gives the same endpoint exactly when

\[
m=2^{u-t}3^{q-q'}n+
\frac{2^uB_w-2^tB_{w'}}{2^t3^{q'}}.
\tag{1}
\]

This formula must be restricted by integrality and by the actual parity
domains of both words. With those conditions it is a complete affine
certificate, including unequal times. For every odd m>=1, n=4m+1
satisfies T^3(n)=T(m). For every n=13 mod 18,

\[
m=(8n-5)/9<n,\qquad T^3(m)=n.
\tag{2}
\]

The latter rule sends 31 to the smaller partner 27. If every n>1 had
some finite bidirectional certificate to a smaller positive integer,
strong induction would prove convergence. Constructing certificates
uniformly for all integers is still open.

[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_index|L5152]]
shows that no fixed-radius catalogue can suffice: the positive CRT
families n=-1 mod 2^D and n=0 or 1 mod 3^D have no smaller integer
within radius D. The unit family prevents repairing the method merely
by excluding multiples of three. The auxiliary corner (-1,0) or
(-1,1) describes finite congruence constraints, not an infinite bad
positive orbit. An adaptive continuation must exploit information after
those finite congruence reserves have been consumed.

At H=2^r v-1, M=(3^r v-1)/2 odd,
[[theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier/_index|L5153]]
proves that a smaller positive predecessor of M needs more than r
odd letters. The actual seven-odd-letter path 27 to 121 passes that
barrier at r=5. Thus a longer inverse construction is allowed, but no
all-source construction is furnished by the bound.

## What same-family identities force

For f(r)=(3^r-1)/2,

\[
F_w(f(r))=\frac{3^{r+q}+2B_w-3^q}{2^{t+1}}.
\tag{3}
\]

Fix words w,w' and a positive shift Delta. Equality to
F_(w')(f(r-Delta)) on an infinite set of legal exponents forces and
is algebraically equivalent to

\[
t=u,\qquad q'=q+\Delta,\qquad
2B_w-3^q=2B_{w'}-3^{q'}.
\tag{4}
\]

Compare the coefficient of 3^r and the constant in (3); equality of
the powers of two and three gives the first two conditions. Legality
of both words is still required. This forbids unequal-time fixed-word
identities only for these two fixed shifted families, not for (1).

No finite bounded-depth catalogue of these same-family identities
covers every odd exponent. For any L>=2, the infinite class
r=-1 mod 2^(L-1) has first L shortcut parities 10...0, as follows
by reducing f(r)=-1/3 modulo 2^L. In the affine constant calculation
the shadow -1/2 has numerator -1 after that word. The only length-L
words with that shadow numerator are 0...0 and 10...0: the first
letter sends -1/2 to -1/4 in either case, but an odd letter at any
later position makes the shadow positive permanently. Their odd
counts are 0 and 1. A smaller odd exponent requires Delta>=2 and
q'>=3 in (4), impossible. The same argument applies at every shorter
word length in a bounded catalogue.

More broadly,
[[theory/models_computation/sparse_transport/L5154_synchronous_finite_base_barrier/_index|L5154]]
rules out any finite-base induction consisting solely of equal-time
preabsorption mergers, even with unbounded word lengths and different
intermediate families. First hitting time is preserved, whereas the
required hitting times of an unbounded set cannot be bounded. Meetings
after absorption do not have that property; for example f(3) and f(5)
both equal 1 at time 61, but first reach it at times 7 and 61.

## A stronger rank-distance supplier

For the burst source rank beta(j,v)=2^j v^2,

\[
\#\{(j,v):\beta(j,v)\le B\}
\le(\sqrt2+1)\sqrt B.
\tag{5}
\]

This follows by summing sqrt(B/2^j) for j>=1. Suppose every
nonabsorbing state had an undirected Q path of length at most a fixed
d to a smaller-beta state. Strong induction on beta would prove
termination, and each certificate changes the remaining hitting time
by at most d. Consequently

\[
\tau(j,v)\le d(\sqrt2+1)2^{j/2}v.
\tag{6}
\]

Minkowski would then give a bounded full occupation norm, because
sum a(j,v)sqrt(tau(j,v)) is bounded by a constant times
sum_j 2^(-3j/4) sum_v v^(-3/2)<infinity. This is a quantitative
sufficient supplier. No implication from qualitative convergence to
a fixed d is established.

The exact finite search enumerates every state beta<=2^26 in rank
order and every Q prefix through length 80. A shortest undirected
path is forward then inverse, so comparison with every smaller-rank
prefix is complete within that distance cap. Among these 6593 states,
(23,1) has minimum smaller-rank distance 44, attained by its forward
endpoint (4,695) of rank 7728400. Hence every universal d<=43 is
false. Every source in this panel has a certificate within 44; no
larger universal bound is proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|retained checker]]
reconstructs the entire panel, including the lower-distance exclusion.

A fixed bound on ||w_N(a)||_2^2 would itself imply
tau(j,v)<=K 4^j v^4 via the atom diagonal. That stronger conclusion
is optional; sublinear energy need not provide such a polynomial
burst-time bound.

## Variable bitlength blocks

Let ell(n) be its binary bitlength and define R(n)=T^ell(n)(n).
If the block has q odd letters and carry B, exact arithmetic gives

\[
2^{\ell(n)}R(n)=3^q n+B,\quad
R(n)\equiv B2^{-\ell(n)}\pmod{3^q},\quad
0<R(n)<3^q+(3/2)^q.
\tag{7}
\]

Termination under T is equivalent to eventually reaching the fixed
point 2 under R, since R(1)=R(2)=2. A proposed fixed-k proportional
loss in ell(R^k(n)) remains unproved. Even a proved multiplicative
factor above one would not give convergence; a factor below one would
still require resolving the finite exceptional region.

The pure source n=2^ell-1 maps to 3^ell-1 in its first block. The
next block has at least one even letter, giving only a bounded
additive loss, not a fixed proportional one. Finite checks do not
bridge that difference: the actual source 27 has bitlength 5 and
bitlength 10 after four R blocks. The identities in (7) permit a
new compatibility approach, but no uniform restriction on consecutive
near-maximal words is proved. A dimension or density estimate that
leaves one positive integer is insufficient for the source criterion.
