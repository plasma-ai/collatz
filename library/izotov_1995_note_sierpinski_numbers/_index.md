---
name: izotov_1995_note_sierpinski_numbers
title: "Izotov (1995): A note on Sierpiński numbers"
desc: |
  Izotov (1995): infinitely many Sierpinski numbers k = t^4, k 2^n + 1
  composite by a covering set of primes for n not of the form 4m + 2 and by
  Sophie Germain's factorization for n = 4m + 2. Context for the
  order-of-2 and primitive-divisor arguments on the cycle side.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T16:39:21Z
---

# Izotov (1995): A note on Sierpiński numbers

[[_index|..]]

[[izotov_1995_note_sierpinski_numbers/theorem_1|theorem_1]]: Izotov's theorem that k = t^4 is a Sierpinski number for every positive
integer t in an explicit system of congruences modulo the primes 2, 3, 5,
17, 257, 65537, 6700417 and 641, with k 2^n + 1 for n = 4m + 2 composite by
an algebraic factorization rather than by a covering prime.

***

Izotov, Anatoly S., A note on Sierpiński numbers. Fibonacci Quart. 33 (1995),
no. 3, 206--207. No notice is printed on the two scanned pages; the journal's
issue page that links the PDF carries "Copyright © 2010 The Fibonacci
Association. All rights reserved." (https://www.fq.math.ca/33-3.html, read
2026-10-02), every other right reserved.

Sierpinski proved there are infinitely many odd k with k*2^n + 1 composite for
all n >= 0, using the covering set {3,5,17,257,641,65537,6700417}. Izotov's
Theorem 1 shows that if t satisfies an explicit system of congruences modulo 2,
3, 5, 17, 257, 641, 65537 and 6700417, then k = t^4 is a Sierpinski number. The
proof splits n into two cases: for n not of the form 4m+2 some prime of the
reduced covering set {3,17,257,641,65537,6700417} divides k*2^n + 1, while for
n = 4m+2 the value equals 4(t*2^m)^4 + 1, which factors algebraically as
(t^2 2^{2m+1} + t 2^{m+1} + 1)(t^2 2^{2m+1} - t 2^{m+1} + 1) with both factors
exceeding 1. Izotov notes k*2^{4m+2} + 1 is congruent to 1 mod 5, so
Sierpinski's full covering set is not a covering set for these k; the author
asks whether there are other Sierpinski numbers analogous to Theorem 1 and
suggests that the least Sierpinski number k_0 may have no covering set.
The paper gives explicit families whose compositeness is partly algebraic, but
it shows only that Sierpinski's set is not a covering set for these k, not that
they have no finite covering set.

Source: <https://www.fq.math.ca/33-3.html>.

**Read status.** Claims checked: Theorem 1 (p. 206), the remark after its
proof and the closing question (p. 207) were read clause by clause on the
printed pages, and the proof (pp. 206-207) was followed step by step.

**Results.**
[[izotov_1995_note_sierpinski_numbers/theorem_1|Theorem 1]]
(p. 206, with the remark, question and suggestion on p. 207).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Indirect: context for the order-of-2 arguments on the cycle
side. Izotov's covering argument is bookkeeping by the multiplicative order of
$2$ modulo each covering prime: in the
[[izotov_1995_note_sierpinski_numbers/theorem_1|proof sketch]], $2$ has order
$2$, $8$, $16$, $32$, $64$ and $64$ modulo $3$, $17$, $257$, $65537$,
$6700417$ and $641$, and each of these primes divides $k\cdot2^n+1$ on one
residue class of $n$ modulo that order. Multiplicative orders modulo a prime
also carry the cycle side: $\mathrm{ord}_p2$ enters
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73's divisor
lattice]] of the numbers $2^n-3^k$, whose index is
$\mathrm{lcm}(\mathrm{ord}_p2,\mathrm{ord}_p3)$, and
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75's ray-primitive
primes]] are those at which $2^{\hat n}3^{-\hat k}$ has exact order $g$. The
paper's second mechanism, compositeness of $k\cdot2^{4m+2}+1$ from Sophie
Germain's identity rather than from a fixed prime, is specific to the fourth
powers $k=t^4$. The paper treats one base, the numbers $k\cdot2^n+1$, and says
nothing about differences of powers of $2$ and $3$; no statement transfers.
The source is context, not a consumed result. No lead consumes it.
