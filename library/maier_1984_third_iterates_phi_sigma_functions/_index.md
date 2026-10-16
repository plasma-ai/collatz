---
name: maier_1984_third_iterates_phi_sigma_functions
title: "Maier (1984): On the third iterates of the phi- and sigma-functions"
desc: |
  Proves Schinzel's conjecture liminf sigma_3(n)/n < infinity for the third
  iterate of the sum-of-divisors function, by lower bounds x/log^2 x on the
  number of n <= x with sigma_3(n) < alpha n (alpha large), and the same for
  phi_3(n) > alpha n (alpha small). Weak background on iterating arithmetic
  functions for the divergence area.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Maier (1984): On the third iterates of the phi- and sigma-functions

[[_index|..]]

[[maier_1984_third_iterates_phi_sigma_functions/maier_1984_third_iterates_phi_sigma_functions.pdf|maier_1984_third_iterates_phi_sigma_functions.pdf]]: ...

***

H. Maier, On the third iterates of the phi- and sigma-functions. Colloquium
Mathematicum 49 (1984), 123-130.

Maier studies the counting functions N_sigma(k,alpha,x), the number of n <= x
with sigma_k(n) < alpha n, and N_phi(k,alpha,x), the number of n <= x with
phi_k(n) > alpha n, extending earlier upper bounds of Erdos to lower bounds for
k = 3. Theorem 1 shows N_sigma(3,alpha,x) > x/log^2 x for alpha > alpha_0 and x
large, which yields in particular liminf sigma_3(n)/n < infinity, an
unconditional proof of Schinzel's conjecture for k = 3 (previously known only
for k = 1, 2, and for general k only under Schinzel's Hypothesis H via
Makowski). Theorem 2 is the analogous lower bound N_phi(3,alpha,x) > x/log^2 x
for alpha < alpha_1, and the paper indicates the refinements (4) and (5) that
insert an extra factor (log log x)^t for arbitrarily large t. The method builds
a set of n whose prime factorization is engineered so that the sigma or phi
cascade stays controlled, using the auxiliary quantities rho(n) = sum_{p | n}
1/p and lambda(p) = sigma(p+1)/(p+1).

Source: [retained PDF](maier_1984_third_iterates_phi_sigma_functions.pdf). No
notice is printed in the file; the publisher's article record offers the PDF
"Free download under CC-BY license" ("Pobierz zgodnie z CC-BY" as the Polish
page prints it), no version named
(https://www.impan.pl/get/doi/10.4064/cm-49-1-123-130, read 2026-10-02): the
Creative Commons Attribution license with no version named.

**Results.**

- Theorem 1: For alpha > alpha_0 and x > x_0(alpha), N_sigma(3,alpha,x) >
  x/log^2 x; in particular liminf_{n} sigma_3(n)/n < infinity, proving
  Schinzel's conjecture for k = 3.
- Theorem 2: For alpha < alpha_1 and x > x_1(alpha), N_phi(3,alpha,x) > x/log^2
  x.
- Refinements (4) and (5): The bounds improve to N_sigma(3,alpha,x) > (x/log^2
  x)(log log x)^t and N_phi(3,alpha,x) > (x/log^2 x)(log log x)^t for
  arbitrarily large t.

## Bears on

**Bears on.** Weak background for
[[../wiki/theory/g2_divergence/_index|the divergence area]], whose question
is whether an orbit of the Collatz map can escape to infinity. Maier's
theorems concern the single iterate k = 3 of sigma and phi and how small
sigma_3(n)/n, or how large phi_3(n)/n, can be as n varies; they say nothing
about the growth of one orbit under repeated iteration, so they supply no
divergence argument. The source is context on iterating arithmetic
functions, and its construction of n whose prime factorization keeps the
cascade of iterates controlled is at most a possible technique; no corpus
page consumes it.
