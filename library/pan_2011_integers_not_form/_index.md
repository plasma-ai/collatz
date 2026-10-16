---
name: pan_2011_integers_not_form
title: "Pan (2011): On the integers not of the form p + 2^a + 2^b"
desc: |
  Proves unconditionally that the odd integers up to x not of the form
  p+2^a+2^b number at least x^(1-epsilon) for every epsilon, by a sieve over
  a modulus built from primes dividing 2^p - 1 and Fermat numbers. Context
  for the order-of-2 periodicity behind the cycle area's divisor lattice.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:53:40Z
---

# Pan (2011): On the integers not of the form p + 2^a + 2^b

[[_index|..]]

[[pan_2011_integers_not_form/pan_2011_integers_not_form.pdf|pan_2011_integers_not_form.pdf]]: ...

***

Hao Pan, On the integers not of the form p + 2^a + 2^b. Acta Arith. 148
(2011), no. 1, 55-61.

Let N be the set of odd integers not of the form p + 2^a + 2^b and N* the
analog with p replaced by a prime power p^alpha. Crocker had shown N is
infinite, and Erdos asked whether |N ∩ [1,x]| >> x^epsilon for some
epsilon > 0; Granville and Soundararajan noted this follows from unproven
assumptions about composite Fermat numbers, and Chen, Feng and Templier
obtained conditional lower bounds.
Theorem 1.1 proves unconditionally that |N* ∩ [1,x]| >> x exp(-C log x log
log log log x / log log log x) for an absolute C > 0, which in particular gives
|N* ∩ [1,x]| >> x^{1-epsilon} for every epsilon > 0. The same lower bound
holds for N because N* is a subset of N. In the proof, Pan establishes the
bound for N and subtracts the O(sqrt(x) log x) integers represented using
higher prime powers to obtain the bound for N*. The proof follows Tao's sieve
approach: a Brun-Titchmarsh
input (Lemma 2.1) bounds the count of n <= x with Wn + beta prime, and a
well-chosen modulus W built from many small primes forces most candidate
representations to fail.

Source: [published PDF](pan_2011_integers_not_form.pdf), Acta Arithmetica
148.1 (2011), pp. 55–61, <https://doi.org/10.4064/aa148-1-4>. The publisher's
record (https://www.impan.pl/get/doi/10.4064/aa148-1-4, read 2026-10-02) labels
the download "Free download under CC-BY license", a Creative Commons Attribution
license with no version named; the file prints "© Instytut Matematyczny PAN,
2011" on its first page.

**Statement check.** Theorem 1.1 on printed p. 56 (physical page 2) has the
factor `log x` in its exponential, not `sqrt(log x)`. The remark on printed
p. 60 (physical page 6), stated there without proof, with its parameter K = 1
explicitly includes nonnegative exponents a,b >= 0. Thus that convention is
covered by the source; this check does not reconstruct the full proof. The
nonrepresentation sets are defined on printed p. 55.

**Results.**

- Theorem 1.1: |N* ∩ [1,x]| >> x exp(-C log x * log log log log x / log
  log log x) for an absolute constant C > 0, hence >> x^{1-epsilon} for all
  epsilon > 0.
- Lemma 2.1: Brun-Titchmarsh bound: for coprime W, beta the count of n <= x with
  Wn + beta prime is at most C_1 x/log x times prod_{p|W}(1-1/p)^{-1}.

## Bears on

**Bears on.** Context for the order-of-2 arithmetic of
[[../wiki/theory/g0_cycles/_index|the cycle area]], not a consumed result: no
claim or research page uses the paper. The modulus W of Section 2 is built
from two kinds of primes: for odd primes p, the largest prime factor q of
2^p - 1, so that 2^p ≡ 1 (mod q); and the least prime factor of each Fermat
number 2^(2^k) + 1, which divides 2^a + 2^b whenever b - a is 2^k times an odd
number (Crocker's observation). Whether such a prime divides n - 2^a - 2^b
then depends only on residues of the exponents, and the sieve runs over those
residues. The same periodicity in the exponent, for the two-base family
2^n - 3^k, is
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]: a prime
p divides 2^a - 3^b exactly when (a, -b) lies in a lattice of index
lcm(ord_p 2, ord_p 3). The paper's Lemma 2.3, quoted from Ford, Luca and
Shparlinski, is a largest-prime-factor statement for 2^n - 1 alone, beside
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]]'s greatest prime
factor growth for 2^n - 3^k along rays. The paper concerns powers of 2 against
primes and says nothing about 2^n - 3^k or the cycle equation.
