---
name: lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted
title: "Lichtman (2022): Primes in arithmetic progressions to large moduli and shifted primes without large prime factors"
desc: |
  Proves that for fixed nonzero a infinitely many primes p have p - a free of
  prime factors above p^0.2844, from a mean value theorem for primes in
  progressions to factored moduli up to x^(17/32). Context for the library's
  primitive-root sources: the orders of 2 and 3 modulo p divide p - 1.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T15:50:52Z
---

# Lichtman (2022): Primes in arithmetic progressions to large moduli and shifted primes without large prime factors

[[_index|..]]

[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_2|corollary_1_2]]: For all sufficiently large x there are at least x^0.3389 Carmichael numbers
up to x.

[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_3|corollary_1_3]]: The integers m for which phi(n) = m has at least m^0.7156 solutions form an
infinite sequence whose consecutive terms satisfy log m_(i+1)/log m_i -> 1.

[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|theorem_1_1]]: For fixed nonzero a and every beta > 15/(32 sqrt e) = 0.2843..., at least
x/(log x)^C primes p in (x, 2x] have every prime factor of p - a at most
x^beta.

[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_4|theorem_1_4]]: A mean value theorem for primes in arithmetic progressions to moduli qrst
with divisor-bounded weights in each variable, under QR < x^(1/2+eps),
QS^2 < x^(1/2-2eps) and S^2 < R < x^(1/32-eps), reaching moduli up to
x^(17/32-eps).

***

Jared Duker Lichtman, Primes in arithmetic progressions to large moduli and
shifted primes without large prime factors. arXiv:2211.09641 (2022). The copy
read for this card is arXiv:2211.09641v1 (14 November 2022; the print is
dated November 4, 2022), 27 pages. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2211.09641), every other right
reserved.

Lichtman proves ([[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|Theorem 1.1]], p. 1) that for fixed
nonzero $a$ and every $\beta>15/(32\sqrt e)=0.2843\ldots$ there is $C\ge1$
such that $\gg x/(\log x)^C$ primes $p\in(x,2x]$ have
$P^+(p-a)\le x^\beta$, where $P^+$ is the largest prime factor. This refines
the exponent $0.2961$ of Baker and Harman (1998); the table on p. 1 traces
the earlier exponents back to Erdős (1935), who showed that some $\delta>0$
has infinitely many primes with $P^+(p-1)\le p^{1-\delta}$. The paper
frames the result under Erdős's conjecture that $P^+(p-a)\le p^\varepsilon$
infinitely often for every $\varepsilon>0$.

The main technical input is [[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_4|Theorem 1.4]] (p. 2), a mean
value theorem for primes in arithmetic progressions to moduli of the product
form $qrst$: for fixed nonzero $a$, $\varepsilon>0$ and $Q,R,S$ with
$QR<x^{1/2+\varepsilon}$, $QS^2<x^{1/2-2\varepsilon}$ and
$S^2<R<x^{1/32-\varepsilon}$, and complex weights on $q\le Q$, $r\le R$,
$s\le S$, $t\le S$ bounded by $\tau(\cdot)^{B_0}$, the weighted sum over
$(qrst,a)=1$ of $\pi(x;qrst,a)-\pi(x)/\varphi(qrst)$ is
$\ll_{a,\varepsilon,A}x/(\log x)^A$ for every $A>0$. The paper notes that
this may handle moduli up to $x^{17/32-\varepsilon}$, beyond Maynard's
$x^{11/21-\varepsilon}$ and the $x^{29/56}$ of Bombieri, Friedlander and
Iwaniec (1986). Section 3 (pp. 4--6) deduces Theorem 1.1 from Theorem 1.4;
Sections 5 to 12 (pp. 7--26) prove Theorem 1.4 from four propositions
modelled on Maynard's.

Two consequences are recorded on p. 2: at least $x^{0.3389}$ Carmichael
numbers up to $x$ for large $x$ ([[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_2|Corollary 1.2]]),
from Theorem 1.1 and Harman's form of the Alford--Granville--Pomerance
bound, against $0.3333\ldots$ from Baker and Harman's exponent; and the
integers $m$ with at least $m^{0.7156}$ solutions of $\varphi(n)=m$ form an
infinite sequence with $\log m_{i+1}/\log m_i\to1$
([[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_3|Corollary 1.3]]), by the method of Erdős and
Pomerance.

Source: <https://arxiv.org/abs/2211.09641v1>.

**Read status.** Claims checked: Theorems 1.1 and 1.4, display (1.3) and
Corollaries 1.2 and 1.3 were read clause by clause on the page images of
pp. 1--2. The deduction of Theorem 1.1 in Section 3 (pp. 4--6) was read for
its structure only; the proof of Theorem 1.4 (pp. 7--26) was not checked.
Nothing here is independently reviewed.

Result pages:
[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|Theorem 1.1]] (p. 1),
[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_2|Corollary 1.2]] (p. 2),
[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/corollary_1_3|Corollary 1.3]] (p. 2) and
[[lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_4|Theorem 1.4]] (p. 2).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. The multiplicative orders of 2
and 3 modulo a prime p divide p - 1, so the factorization of p - 1 limits the
orders that can occur, and the library's primitive-root sources work through
it.
[[openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026)]]
finds primes with primitive root 2 among primes with p - 1 = crQ, Q a prime
above x^0.9 and the prime factors of r in a fixed range, by a sieve and
Bombieri–Vinogradov distribution, and
[[korec_znam_1987_note_3x1/_index|Korec–Znám (1987)]] proves that residue
classes modulo powers of an odd prime p are sufficient sets when 2 is a
primitive root modulo p^2. With a = 1, Theorem 1.1 here gives the opposite
regime, primes whose p - 1 has no prime factor above p^0.2844, and Theorem 1.4
gives a level of distribution beyond x^(1/2) for moduli of a factored form;
either is a possible technique for counting primes by the factorization of
p - 1, nothing more. The primitive-roots preprint reproves two lemmas of
[[openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|a companion preprint on smooth shifted primes]],
which claims, unverified, x^(1-o(1)) primes p with p - 1 free of prime
factors above x^delta for every fixed delta > 0, beyond Theorem 1.1 here.
The paper says nothing about multiplicative orders or primitive roots, and no
claim or lead cites it.
