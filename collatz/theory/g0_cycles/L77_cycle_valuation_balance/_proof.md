---
name: theory/g0_cycles/L77_cycle_valuation_balance/_proof
desc: |
  Proof of L77 (cycle valuation balance): the product identity from
  L3's clause (i) with an independent telescoping derivation, the
  valuation split with v_p extended to negatives, support closure,
  and the p = 3 corollary (no cycle element is divisible by 3).
tags: []
sources: []
created: 2026-07-23T16:35:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L77_cycle_valuation_balance/_proof

[[theory/g0_cycles/L77_cycle_valuation_balance/_index|..]]

***

Throughout, T is the shortcut map T(x) = x/2 (x even),
(3x + 1)/2 (x odd) on Z \ {0}; x_0, ..., x_n = x_0 is a T-cycle
traversal of period n (not necessarily minimal), k >= 1 is its
number of odd steps, and y_1, ..., y_k are its odd elements with
multiplicity in traversal order. The p-adic valuation v_p is
extended to negative integers by v_p(-m) = v_p(m); it is additive on
products of nonzero integers.

## Clause (i): product identity

L3, the cycle product identity, clause (i), gives around one
traversal

2^n / 3^k = Pi_{i=1..k} (1 + 1/(3 y_i)) = Pi (3 y_i + 1) / (3^k Pi y_i).

Multiplying both sides by 3^k Pi y_i (nonzero, since every cycle
element is a nonzero integer) yields

Pi_{i=1..k} (3 y_i + 1) = 2^n * Pi_{i=1..k} y_i. QED (i)

**Remark (self-contained derivation).** The identity also follows by
one telescoping pass, independent of the L3 route: around one
traversal, Pi_{i=0..n-1} T(x_i)/x_i = x_n/x_0 = 1. An odd step
contributes (3y + 1)/(2y); an even step contributes 1/2. Hence
Pi_{i=1..k} (3 y_i + 1)/y_i * 2^{-n} = 1, which is (i). The
derivation is valid over any field containing the orbit -- it never
uses minimality, positivity, or integrality; "with multiplicity" is
exactly what a non-minimal traversal needs. The canonical route
above consumes L3(i) load-bearingly, which is why L3 is a listed
dependency; this remark keeps the page self-contained without
removing that citation.

## Clause (ii): valuation balance

Both sides of (i) are equal as signed integers, so their absolute
values are equal, and v_p applies additively to both products. For
an odd prime p, v_p(2^n) = 0, so

Sigma_{i=1..k} v_p(3 y_i + 1) = Sigma_{i=1..k} v_p(y_i).

For p = 2: every y_i is odd, so v_2 of the right side is
n + Sigma v_2(y_i) = n, hence Sigma_{i=1..k} v_2(3 y_i + 1) = n.
QED (ii)

## Clause (iii): support closure

Fix an odd prime p. If p divides some 3 y_i + 1, the left sum in
(ii) is >= 1, so the right sum is >= 1, so p divides some y_j. The
converse is symmetric. Dynamically this closure is the qualitative
shadow of the exact odd-to-odd recurrence: writing
3 y_i + 1 = 2^{e_i} y', the odd part y' of 3 y_i + 1 IS the next odd
element of the cycle, and (ii) at p = 2 recovers
Sigma e_i = n for the Syracuse exponents. QED (iii)

## Corollary: no cycle element is divisible by 3

v_3(3y + 1) = 0 for every integer y, so at p = 3 the left sum in
(ii) is 0, forcing Sigma v_3(y_i) = 0: no odd element -- hence,
halving steps preserving odd parts, no element at all -- of any
T-cycle on Z \ {0} is divisible by 3. This is consistent with (and
recovers) the classical predecessor argument: a multiple of 3 has
only multiples of 3 as T-preimages, so it cannot lie on a cycle
containing a non-multiple of 3.

## Scope notes

- The statement quantifies over ALL T-cycles on Z \ {0}, hypothetical
  positive ones included; nothing presupposes termination, and the
  identities exclude nothing by themselves.
- Sign-freeness is exact, not asymptotic: the negative cousin cycles (through
  -1, -5, and -17) satisfy (i)-(iii) verbatim, machine-checked over their
  complete prime supports in `evidence/main.py`. Any imbalance input to be
  consumed against (ii) must therefore be sign-explicit (see the
  [[research/g0_cycles/cycle_valuation_balance_l77/doors/imbalance_input/_index|imbalance_input]]
  door).
- The balance carries integrality -- valuations of actual integers --
  so consuming inputs against it is not barred by L5, the real
  relaxation barrier: the barrier's real witnesses have no
  valuations.
