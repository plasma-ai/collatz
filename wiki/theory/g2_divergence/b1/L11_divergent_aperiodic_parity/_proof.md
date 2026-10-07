---
name: theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_proof
desc: |
  Proof of L11 (divergent orbits have aperiodic parity words): the
  affine composition along a parity block with the rho recursion;
  the contracting case by integer convergence to the affine fixed
  point; the expanding case by 2-adic valuation blowup; and the
  3n-1 cousin calibration on the cycle through 5.
tags: []
sources: []
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T20:13:35Z
---

# theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_proof

***

Conventions as in the claim: C is the charter map on Z_{>=1}, parity
words as in [[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]],
divergent orbits as in
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](c). The "if"
direction of claim (1) is immediate -- an eventually periodic orbit
repeats values, so it repeats parities -- and the substantive work is
"only if" together with the expanding sharpening (3).

## Affine composition along a block

Along a finite parity block s in {0,1}^p with a ones and e = p - a
zeros, the p-step action of C on any value whose parities along those
p steps equal s is the affine map

phi_s(x) = (3^a x + rho(s)) / 2^e,

where rho(s) is a nonnegative integer depending only on s. Induction
on the block length: the empty block is the identity (a = e = 0,
rho = 0). Appending an even step (letter 0) applies x -> x/2:
(3^a x + rho)/2^{e+1} -- rho unchanged, e -> e + 1. Appending an odd
step (letter 1) applies x -> 3x + 1:
3 (3^a x + rho)/2^e + 1 = (3^{a+1} x + 3 rho + 2^e)/2^e -- rho ->
3 rho + 2^e, a -> a + 1. And rho(s) >= 1 as soon as s contains a 1:
the first odd step sets rho to 2^e >= 1, and both recursion branches
preserve positivity.

## Setup for (1) "only if" and (3)

Suppose the orbit n_0, n_1, ... in Z_{>=1} has parity word w with
w_{k_0 + i + p} = w_{k_0 + i} for all i >= 0; let
s = w_{k_0} ... w_{k_0 + p - 1} be the repeating block. Since the
orbit's actual parities along each repetition equal s, the values at
spacing p iterate phi := phi_s:

n_{k_0 + m p} = phi^m(n_{k_0}) for all m >= 0.

The block contains a 1: otherwise the tail halves forever,
n_{k_0 + i} = n_{k_0}/2^i, which leaves Z_{>=1}. So a >= 1 and
rho := rho(s) >= 1. The block also contains a 0: an all-ones block
would put the factor 11 in w, contradicting admissibility (L10(a)).
So e >= 1.

Write lambda := 3^a / 2^e; lambda != 1 by unique factorization
(a >= 1). The unique fixed point of phi is
x* = rho / (2^e - 3^a), and iteration linearizes around it:

phi^m(x) = lambda^m (x - x*) + x*.

## Contracting case (2^e > 3^a): the orbit enters a cycle

Here lambda < 1 and x* > 0, and phi^m(n_{k_0}) -> x*. A sequence of
INTEGERS converging to a real number is eventually constant: from
some m_0 on, consecutive terms are each within 1/2 of x*, and two
integers within 1/2 of the same real coincide. Say the value is c
from m_0 on; applying the recurrence once more gives c = phi(c), so
c = x* (the fixed point is unique). The orbit thus returns to the
same value c at spacing p from index k_0 + m_0 p: it is eventually
periodic. (If x* is not a positive integer, the same convergence
argument is already a contradiction -- the case cannot persist --
consistent with the "iff" of claim (1).)

## Expanding case (3^a > 2^e): no realization at all -- claim (3)

Here d := 3^a - 2^e >= 1 is odd (3^a is odd, 2^e is even since
e >= 1), and x* = -rho/d < 0. Put u := rho >= 1 and
s_0 := d n_{k_0} + u >= 1, both integers. Substituting x* = -u/d
into the linearized form:

n_{k_0 + m p} = lambda^m (n_{k_0} + u/d) - u/d
= (3^{a m} s_0 - 2^{e m} u) / (2^{e m} d).

Integrality of n_{k_0 + m p} demands
v2(3^{a m} s_0 - 2^{e m} u) >= e m + v2(d) = e m (d odd) for every m.
But v2(3^{a m} s_0) = v2(s_0) is CONSTANT in m, while
v2(2^{e m} u) = e m + v2(u) -> infinity: for all m with
e m + v2(u) > v2(s_0), the difference has 2-adic valuation exactly
v2(s_0). (A zero numerator is impossible: it would make
n_{k_0 + m p} = 0, not a positive integer.) So for every m with
e m > v2(s_0) -- since e >= 1 and v2(u) >= 0, m = v2(s_0) + 1 already
qualifies on both counts -- the numerator's valuation is v2(s_0) < e m
and the value is not an integer.
Contradiction: no n_{k_0} in Z_{>=1} sustains an expanding repeating
block, so an eventually periodic word with an expanding block is
realized by no positive orbit whatsoever.

## Conclusion

An eventually periodic parity word forces its repeating block to be
contracting (the expanding case has no realization), and the
contracting case forces the orbit into a cycle: claim (1). A
divergent orbit has pairwise distinct values (L9(c)), so it is not
eventually periodic, and by (1) its word is not eventually periodic:
claim (2). QED

## Cousin calibration

Claims (1) and (2) are cousin-robust: the same proof runs for
3n - 1 and 5n + 1 with the rho recursion adjusted (for 3n - 1 the odd
step gives rho -> 3 rho - 2^e from 0, so rho <= -1 once a >= 1; for
5n + 1, 3 becomes 5) and, for 3n - 1, one split in the expanding
case: there u = rho <= -1, so s_0 = d n_{k_0} + u can vanish. If
s_0 = 0 then n_{k_0} = x* and n_{k_0 + m p} = x* for every m: the
orbit sits on the fixed point and is periodic. If s_0 != 0 the
valuation blowup runs verbatim (v2(s_0) is finite and constant in m),
and no positive orbit realizes the block. Constraint lemmas should be cousin-robust --
they assert no emptiness. Claim (3) is 3n+1-SPECIFIC and correctly
breaks on 3n - 1: there x* = -rho/d = |rho|/d > 0 is possible, i.e.
an expanding block CAN be realized -- by an orbit sitting exactly on
the fixed point. The 3n - 1 cycle (5, 14, 7, 20, 10) does exactly
that: block s = 10100, (a, e) = (2, 3), lambda = 9/8 > 1, rho = -5
(recursion: 0 -> -1 (odd, e = 0) -> -1 (even) -> -5 (odd, e = 1) ->
-5 -> -5 (evens)), d = 9 - 8 = 1, fixed point |rho|/d = 5. This
matches the pinning reversal of L10(d) (3n - 1 cycle densities sit
ABOVE the edge). The +1's sign is the whole mechanism: rho >= 1 and
3^a > 2^e force x* < 0 for 3n + 1, unreachable by positive orbits.

## Remarks

1. Claim (1) is the integer shadow of the 2-adic fact that rational
   2-adic integers have eventually periodic parity vectors, but the
   proof above is self-contained integer arithmetic: no 2-adic
   conjugacy, measure, or almost-everywhere statement is
   load-bearing. The only analytic step is "integers converging to a
   real are eventually constant".
2. The verification floor V is not used. L9 enters only through
   divergent-implies-distinct-values; L10 only through no-11
   admissibility (e >= 1 in the setup).
3. Together with L10(a), claim (3) supplies the systematic family of
   admissible-but-unrealized infinite words behind the properness of
   realized C-words in the no-11 subshift: every eventually periodic
   no-11 word with an expanding block -- (10)^infinity, with block
   10, a = e = 1, is the simplest -- is admissible and realized by no
   positive orbit.
