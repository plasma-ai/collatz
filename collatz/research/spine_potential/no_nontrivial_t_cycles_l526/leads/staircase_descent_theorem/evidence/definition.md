---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/definition
title: 'Draft definition: defect-ledger cell rewrites and a uniform normal family'
desc: |
  The definition pair: D1 defect-ledger cell rewrite (exact invariant
  ev(M) + d*Delta = 0) and D2 cell-normal bounded family F_(K,A) with
  the explicit formula bound B(K,A). States the binary-witness price
  and the load-bearing limitation: membership still contains the
  original equation — no descent from D1 alone.
tags: []
sources: []
created: 2026-07-31T16:58:06Z
updated: 2026-07-31T16:58:06Z
---

# Draft definition: defect-ledger cell rewrites and a uniform normal family

***

Fix integers `1 <= K < A` with
`Delta = 2^A - 3^K != 0`. Let `M` be a finite signed multiset of pairs
`(a,b) in Z_{>=0}^2`; a pair denotes the integer monomial `2^a 3^b`, and
`c_M(a,b) in Z` is its signed multiplicity. Write

`ev(M) = sum_(a,b) c_M(a,b) 2^a 3^b`.

A **ledger state** is `(M,d)` with `d in Z` and invariant

`ev(M) + d Delta = 0`.                                                    (I)

## D1. Allowed cell-relation application

For `u,v >= 0` and `sigma in {+1,-1}`, suppose `M` contains an occurrence
of sign `sigma` at `(A+u,v)`. The oriented `2 -> 3` application removes that
occurrence, inserts an occurrence of the same sign at `(u,K+v)`, cancels
opposite occurrences coefficientwise, and replaces

`d` by `d + sigma 2^u 3^v`.                                               (R)

The inverse application reverses this operation and subtracts the same ledger
quantity. Multiplicity is occurrence-level: (R) is permitted only when the
source coefficient has sign `sigma` and nonzero magnitude. Since the change in
`ev(M)` is `-sigma Delta 2^u 3^v`, (I) is preserved exactly. Thus
`2^A <-> 3^K` is not falsely treated as a characteristic-zero equality; its
nonzero defect is carried by `d`.

For a closing staircase lift with quotient `x`, apply (R) at `(u,v)=(b,0)`
for each 1-bit `b` of `x`, taking `sigma=-sign(Delta)`. The high terms cancel
and the terminal state is

`M = sum_(i=1)^K [(q_i,K-i)]`,  `d=-sign(Delta)x`.                         (N)

## D2. Explicit cell-dependent bounded family

Let

`Q(K,A) = floor( 2^(A-K)(3^K-2^K) / abs(Delta) )`,

and let `bit_length(0)=0`. Define

`B(K,A) = max(A, K, bit_length(Q(K,A)))`.                                  (B)

The family `F_(K,A)` consists of ledger states satisfying (I) and (N) for some
strictly increasing `0 <= q_1 < ... < q_K < A`, with
`1 <= abs(d) <= Q(K,A)`. Define the state height

`h(M,d) = max(1+max a, 1+max b, sum |c_M(a,b)|, bit_length(abs(d)))`,

where the exponent maxima range over the support. Every member of `F_(K,A)`
has `h(M,d) <= B(K,A)`: its 2-exponents are below `A`, its 3-exponents are
below `K`, its l1 norm is `K`, and the quotient bound follows from the sharp
carry upper bound in L2 divided by `abs(Delta)`.

This family is uniform in `(K,A)`, the bound is a formula rather than a list,
and the same rewrite routes either sign. The `(7,11)` twin is therefore a
positive control, not an exception.

## Binary-witness price and limitation

The relation `3^k - sum_(b in bits(3^k)) 2^b = 0` is excluded from
`F_(K,A)` by a checkable staircase condition: it has mixed signed
multiplicities, one positive monomial of 3-exponent `k`, and no positive
`K`-term support with 3-exponents exactly `K-1,...,0`. This is precisely where
the definition consumes the staircase; it does not pretend the unrestricted
binary witnesses have bounded length.

The limitation is load-bearing. `F_(K,A)` is finite, but membership in it still
contains the original equation `ev(M)=x abs(Delta)` for every staircase word.
The canonical rewrite merely moves `x` into the ledger. Consequently this D2
meets the stated definitional contract but does **not** yet descend to bounded
order, determinant, or height independent of the original cell-sized search.
Any useful theorem must add a second move or invariant that shrinks this normal
family without evaluating its members one by one.
