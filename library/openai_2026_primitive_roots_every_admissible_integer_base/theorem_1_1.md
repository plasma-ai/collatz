---
name: openai_2026_primitive_roots_every_admissible_integer_base/theorem_1_1
title: "Theorem 1.1: primes with a prescribed primitive root in every large dyadic interval"
desc: |
  For every integer a other than -1 and the squares there are c_a > 0 and
  x_a >= 2 such that, for every real x >= x_a, at least c_a x/(log x)^2
  primes p in the open interval (x, 2x), p not dividing a, have a as a
  primitive root; for a = 2 the paper states that the constants are
  absolute but displays no value. No Riemann hypothesis is assumed; the
  prime construction takes an input from a companion release preprint.
  Claims checked; proof not verified; no density is claimed.
tags: []
sources: []
created: 2026-10-07T00:43:40Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 1.1: primes with a prescribed primitive root in every large dyadic interval

[[openai_2026_primitive_roots_every_admissible_integer_base/_index|Source digest]]

***

## Conventions and statement

For an integer a and a prime p not dividing a, ord_p(a) is the least
positive integer k with a^k = 1 (mod p), and a is a primitive root modulo p
when ord_p(a) = p - 1. An integer a is admissible when a is neither -1 nor
the square of an integer. log is the natural logarithm.

For every admissible integer a there are constants c_a > 0 and x_a >= 2
such that, for every real x >= x_a,

    #{p prime : x < p < 2x, p does not divide a, ord_p(a) = p - 1}
        >= c_a x / (log x)^2.

The interval is open at both ends. The constants c_a and x_a may depend on
a, and the paper displays no value for either. The bound is one logarithm
below the x/log x scale of Artin's conjectured asymptotic: the theorem
asserts infinitude with this lower bound and claims no density among the
primes.

The base 2. The paper states (page 8) that for a = 2 the constants are
absolute: the construction can take (M, c, u) = (8, 4, 5) in
Proposition 2.1, so the counted primes are p = 5 (mod 8) with p - 1 = 4rQ,
Q > x^{0.9} prime and every prime divisor of r in
(exp((log x)^{0.1}), exp((log x)^{0.3})), and the residue class gives
(2|p) = -1 directly; Proposition 2.2 for a = 2 (page 6) allows every prime
q >= 5 with absolute constants and an absolute threshold for x. "Absolute"
means independent of every parameter, not that a number is written down:
the corpus has no numerical c_2 or x_2 from this source.

## Proof and role

**Read status: claims checked; proof not verified.** Theorem 1.1 was read
clause by clause in the converter's reading copy (where it is numbered
Theorem 1, lines 15-16) and on the page image of page 2 of the held PDF;
the base-2 remark was read on page 8 (reading copy line 137), and
Propositions 2.1 and 2.2 and Lemmas 2.3 and 2.4 on pages 5-6 (reading copy
lines 62-85 and 88-135). The proof on page 7 was read, not verified.

Proof pointer. Section 2 (pages 5-8) reduces the theorem to two inputs.
Proposition 2.1 supplies >> x/(log x)^2 primes p in (x, 2x) in a prescribed
class u (mod M) with p - 1 = crQ, Q > x^{0.9} prime and the prime divisors
of r in (exp((log x)^{0.1}), exp((log x)^{0.3})); Lemma 2.4 chooses the
class so that (a|p) = -1, which by Euler's criterion makes the index
(p - 1)/ord_p(a) odd. A remaining index divisor is either Q, in which case
p divides the product of |a^j - 1| over j <= 2x^{0.1} and at most
O_a(x^{0.2}/log x) primes are lost, or a prime divisor q of r, in which
case p splits completely in Q(mu_q, a^{1/q}) (Lemma 2.3) and
Proposition 2.2, the uniform splitting bound
<<_a x/(q(q - 1) log x) + x^{1 - 10^-6}, summed over q loses
o(x/(log x)^2). Proposition 2.2 descends from Theorem 1.2, the common
zero-free width 10^-6 for finite-order Hecke L-functions of cyclotomic
fields containing the 12th roots of unity (Sections 3-9); Proposition 2.1
is argued in Sections 10-12 from a marked Type II estimate that the paper
takes from a companion release preprint (*The Poisson-Dirichlet law for
the prime factors of p - 1*, Theorem 3.1). None of these steps is verified
here.

Role. The corpus consumes this theorem at a = 2 only, as the reservoir A_2
of primes with primitive root 2 in the GRH-ARTIN row of
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|the conditional-routes market under L315]]:
the row's reservoir premise, which Hooley's theorem supplied only under the
Riemann hypothesis for the Kummer fields' Dedekind zeta functions, is a
thin supply the preprint claims unconditionally (at least c x/(log x)^2
primes per dyadic interval, no positive density; claims checked, proof not
verified), as the row's
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations|bridge obligations]]
record. The theorem counts primes in dyadic intervals and says nothing
about the prime divisors of a prescribed sequence such as 2^E - 3^k, about
the order of 2 modulo a composite modulus, or about the position of
discrete logarithms; the row's three bridges no longer serve L568's
every-rung target, for which the market killed the A_2 route, and
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73's clause (vi)]]
shows that no rung with E odd and k even has a prime divisor in A_2.
Consumers disclose the claims-checked, unrefereed standing of this source
where they use it.
