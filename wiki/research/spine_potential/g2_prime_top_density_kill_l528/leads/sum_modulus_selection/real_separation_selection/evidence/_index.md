---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/evidence
title: Exact real-separation witnesses
desc: |
  Reconstructs primitive centered pairs, contact, normality, actual degree,
  height and real tail certificates; checks Taylor-value arithmetic and
  the full two-term exclusion on the multi-term repair.
tags: []
sources: []
created: 2026-10-21T22:59:15Z
updated: 2026-10-21T22:59:15Z
---

# Exact real-separation witnesses

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/evidence/main.py|main.py]]: ...

***

Author checks by Plasma AI. From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/evidence/main.py
```

The default invocation is the full check, normally completing within a
few seconds. It uses only integer and Python Fraction arithmetic, has
no discovery search, and writes no files. Its only code dependency is
the repository's tools package for the evidence protocol. It exits
nonzero on failure, including with Python optimization enabled. There
is no reduced range or success cache.

The exact input is `assets/witnesses.json`. Each entry retains its
binary word, r,s, the full original centered integer vector, the actual
integer Q,P coefficients and the expected actual degree and height
status. The checker reconstructs those coefficients from the word and
vector; the stored answers do not substitute for calculation. It
checks all required contact coefficients, primitive integer scaling,
the original centered factors and the actual-degree allowance.
Normality is certified by a nonzero Hankel determinant modulo one of
two primes, both verified by trial division. Since the rational
coefficients have only powers of three in their denominators, this is
an exact nonvanishing certificate over the rationals.

The retained cases are:

- Six rational-interpolation witnesses at r=3,4,8, each for the
  prescribed values tau_0=1 and tau_1. The rational solve imposes the
  contact equations and Q(x)=1,P(x)=tau_M before clearing all
  centered denominators and removing their integer gcd. Every displayed
  numerator has mixed signs. The two r=8 witnesses are expected to
  exceed the allowance; checking that failure is part of a passing run.
- Four members h=3,9,27,81 of the one fixed powers-of-three paired
  source. The checker reconstructs its formula, numerator, norm-one
  vector, exact first discrepancy, original lift and positive real
  denominator. It also certifies the normal determinant at all four
  indices, including s=165. The proof, not this finite list, supplies
  unbounded levels.
- Two vectors on the single r=31 paired control, one with mixed
  numerator signs and actual degree 62, and a second with nonnegative
  numerator and actual degree 61. Both have original centered norm
  one. Their contact columns are normalized exactly over the rationals
  and are all distinct, excluding every possible two-term denominator
  in that full degree/order space. The vectors were found by integer
  kernel reduction. The checker validates them directly and needs
  neither the reduction software nor its search history.

For a word of length B, the coefficients b_0,...,b_B are known.
Writing `f_B=sum_(j=0)^B b_j x^j`, every binary continuation obeys

~~~text
f_B+b_B x^(B+1)(2/3)/(1-(2/3)x)
 <= F_real(x)
 <= f_B+b_B x^(B+1)/(1-x).
~~~

Call the endpoints low and high. Every retained pair is required to
satisfy Q(x)!=0 and

~~~text
max(|Q(x)low-P(x)|, |Q(x)high-P(x)|) < low |Q(x)|.
~~~

Convexity of the absolute value and `F_real(x)>=low>0` prove
the desired strict real inequality for every continuation. There is
no floating-point sign test or assumption about the unknown tail.

For the Taylor-value family, the checker also verifies the exact
reduced three-power denominator, first omitted two-adic valuation,
simultaneous divisibilities and the derived lower bound on each retained
pair. It checks the unbounded proof's integer cutoff at r=512 and
the increasing ratio thereafter. The exact countable-union tail
`207603/2^63<1` is recomputed from its closed form and a finite
telescoping check. The all-pair Taylor obstruction, infinite source
construction and probabilistic two-term obstruction are proved in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/construction|the accompanying argument]].

These checks do not prove a uniform selection theorem from a finite
sample, produce a positive infinite literal realizer, or certify full
L528. No source PDF, private input, external service or cached result
is required to rerun them.
