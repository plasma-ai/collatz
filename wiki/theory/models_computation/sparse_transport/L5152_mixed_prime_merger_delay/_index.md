---
name: theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay
title: "L5152: mixed-prime delay for smaller-integer mergers"
desc: "Two infinite CRT families, including a ternary unit family, escape every fixed radius of bidirectional shortcut descent."
tags: []
sources: []
id: L5152
statement: "Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd positive n, and view each directed edge n to T(n) as an undirected edge on the positive integers. For every D>=1, epsilon in {0,1}, and positive integer n satisfying n=-1 mod 2^D and n=epsilon mod 3^D, every positive integer at undirected graph distance at most D from n is at least n. Thus there is no universal finite radius for coalescence to a smaller positive integer."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:31:46Z
updated: 2026-12-04T02:20:51Z
---

# L5152: mixed-prime delay for smaller-integer mergers

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_proof|_proof]]: A shortest-path normal form and integer inverse legality keep affine images above the original source.

***

The [proof](_proof.md) concerns actual positive integer paths, with
inverse odd steps allowed only at integers congruent to 2 modulo 3.
Both CRT classes contain arbitrarily large positive integers. The
epsilon=1 class remains after multiples of three have been excluded.

This is a delay theorem. It rules out finite bounded-radius catalogues,
not variable-depth mergers, another ordering of sources, or global
positive transport. It supplies no nonterminating integer orbit.
The proof and finite checks are author-recorded, tier 0.

## A consequence for common factors

Let B be the set of positive integers that reach 1. Every odd
`n >= 1` divides a member of B one odd step from 1: with
`4^k = 1 mod 3n`, the integer `R_k = (4^k - 1)/3` is a multiple of n
and `3 R_k + 1 = 4^k`. So B is closed under positive divisors exactly
when every positive integer reaches 1. A descent on common factors at
a bounded cost fails, by this claim.

For `k >= 1` put `u = 4^k` and

    A = (u^3 - 1)/3,    H = (4 u^3 - 1)/3,    B' = (u^2 H - 1)/3.

These are odd positive integers, because `u^3 = 1 mod 9`. Since
`3A + 1 = u^3`, `3H + 1 = 4 u^3` and `3B' + 1 = u^2 H`, A reaches 1 in
one odd step and `B'` in two. Put `Q = (u^2 + u + 1)/3` and
`J = (4 u^2 Q + u + 1)/3`, both integers. Then `A = (u - 1) Q` and
`B' = (u - 1) J`. From `3J - 4 u^2 Q = u + 1` and
`3Q = u (u + 1) + 1`, Q and J are coprime. So

    gcd(A, B') = u - 1 = 4^k - 1.

Take `k = 3^(2s)` with `s >= 1`, and `g = 4^k - 1`. Then g is `-1`
modulo `2^(2k)` and is divisible by `3^(2s + 1)`, so the claim applies
with `D = 2s`: no smaller positive integer lies within 2s edges of g.
Suppose `m < g` is positive and `T^i(g) = T^l(m)`, with at most s odd
steps on the two paths together. The first 2k steps from g are odd and
rise, so `i <= s` and the common value is at least g. If the path from
m has b odd steps, then `2^l g <= 4^b m`, because `3x + 1 <= 4x`. So
`l < 2b` and `i + l < 2 (i + b) <= 2s`, against the claim.

So for every s there are two members of B, one and two odd steps from
1, whose greatest common divisor meets no smaller positive integer
within s odd steps in all, whatever the number of even steps. This
extends "no universal finite radius" to the common factor of two
members of the basin. It does not show that such a factor fails to
reach 1.

*Reported from the working text behind this section, not derived
here; no second reader has checked it.* For the map with `3x - 1` in
the place of `3x + 1` the closure under common factors fails at the
same depths: 171 and 459 reach 1 in one and two odd steps, and their
greatest common divisor 9 falls into the cycle through 5. Two other
tests of the basin are closed in that text. B contains every positive
integer of some class 1 modulo `4^h` exactly when every positive
integer reaches 1, because `T^2(1 + 4t) = 1 + 3t` gives, for any
start, a member of that class whose orbit joins the orbit of the
start. And a series with positive
terms can have opposite signs at the real and the 2-adic place:
`(1/3) sum over j >= 0 of C(2j, j) (2/9)^j` is 1 in the reals and -1
in the 2-adic numbers.

## Roadmap

The stated bound is proved. An adaptive merger construction must work
beyond the finite binary and ternary precision used here; that missing
input is explained in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/merger_methods|merger continuation analysis]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|shared evidence]]
enumerates the literal undirected balls around the least CRT representatives
for D=1,...,18. The all-D statement rests on the proof.
