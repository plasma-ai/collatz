---
name: burr_1996_complete_sequences_sets_integer_powers
title: "Burr–Erdős–Graham–Li (1996): Complete sequences of sets of integer powers"
desc: |
  Proves that a set of integers greater than 1 with positive upper density
  and gcd 1 has a finite subset whose powers a^k, k >= s, form a complete
  sequence, and conjectures completeness exactly when the sum of 1/(a-1) is
  at least 1; context for the cycle equation's sums of numbers 2^a 3^b.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:53:39Z
---

# Burr–Erdős–Graham–Li (1996): Complete sequences of sets of integer powers

[[_index|..]]

[[burr_1996_complete_sequences_sets_integer_powers/burr_1996_complete_sequences_sets_integer_powers.pdf|burr_1996_complete_sequences_sets_integer_powers.pdf]]: ...

***

Burr, S. A. and Erdős, P. and Graham, R. L. and Li, W. Wen-Ching, Complete
sequences of sets of integer powers. Acta Arith. 77 (1996), 133-138.

For a sequence A of integers greater than 1, Pow(A;s) is the sequence of all
powers a^k with a in A and k at least s, and a sequence is complete if its
subset sums contain every large integer. The authors conjecture that Pow(A;s) is
complete exactly when the sum of 1/(a-1) over A is at least 1 and gcd A = 1, and
prove Theorem 1: if A has positive upper density (lim sup A(n)/n > 0) and gcd A
= 1, then for every s some finite subset A' already gives a complete
Pow(A';s). The proof combines a gap-control argument for subset sums of the
powers of a finite subsequence with Szemeredi's theorem to produce long
arithmetic progressions inside A. Theorem 2 gives the sharp interval form: for n
large and N > (e+eps)n, Pow({n,...,N};1) is complete, and Theorem 3 gives a
function f(s) = o(2^{s^3/2+eps}) with N > f(s)n^s sufficing for
Pow({n,...,N};s). Concluding remarks use the Mignotte-Waldschmidt lower bound
on |3^p - 4^q| to show that 581 is the largest integer missing from the subset
sums of Pow({3,4,7};1), report the largest missing integers 111 for
{3,5,7,13}, 16 for {3,6,7,13,21} and 78 for {3,4,5}, ask whether
sum 1/log a_i > 1/log 2 forces the subset sums of Pow({a_1,...,a_k};s) to have
positive (upper) density, for example for {3,4}, and relate the work to the
Erdos-Lewin conjecture on d-complete sequences.

Source: <https://eudml.org/doc/206913>. The file, the publisher's typesetting,
prints no copyright or license line; IMPAN's article record offers the PDF under
the link "Pobierz zgodnie z CC-BY" (which the English site renders "Free
download under CC-BY license"), no version named
(https://www.impan.pl/get/doi/10.4064/aa-77-2-133-138, read 2026-10-02), so the
term is the Creative Commons Attribution license without a version; the site
footer "Copyright © 2026 by IMPAN. All rights reserved." is the website's, not
the article's.

**Results.**

- Theorem 1: If A consists of integers > 1 with lim sup A(n)/n > 0 and gcd A =
  1, then for every s there is a finite A' = A'_s subset of A with Pow(A';s)
  complete.
- Theorem 2: For every eps > 0 there is n_0(eps) such that n > n_0 and N >
  (e+eps)n imply Pow({n,n+1,...,N};1) is complete, in fact contains all integers
  >= n.
- Theorem 3: There is f: Z+ -> Z+ with f(s) = o(2^{s^3/2+eps}) for every eps >
  0 such that, for every s >= 1, N > f(s)n^s makes Pow({n,...,N};s) complete.
- Conjecture (Section 1): Pow(A;s) is complete iff sum_{a in A} 1/(a-1) >= 1 and
  gcd{a in A} = 1; necessity of the gcd condition is immediate and, as Carl
  Pomerance pointed out, failure of the sum condition gives the subset sums of
  Pow(A;s) upper density < 1.
- Computations (Section 3): Largest integer not representable: 581 for
  Pow({3,4,7};1), 111 for {3,5,7,13}, 16 for {3,6,7,13,21}, 78 for {3,4,5}.

## Bears on

**Bears on.** Context, not a consumed result. In
[[../wiki/theory/g0_cycles/_index|the cycle chapter (G0)]],
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2, the cycle equation]]
writes a T-cycle with $k$ odd steps among $n$ as $x_0(2^n-3^k)=\rho_n$, where
$\rho_n=\sum_{i=1}^{k}3^{k-i}2^{q_i}$ with $0\le q_1<\cdots<q_k\le n-1$ is a
sum of $k$ distinct numbers $2^a3^b$, none dividing another, since the
exponents of $3$ fall as those of $2$ rise (an observation of this card). The
paper's theorems concern sums of pure powers $a^k$: its conjecture predicts
that the powers of $2$ and $3$ with exponents at least $s$ form a complete
sequence for every $s$ (the sum of $1/(a-1)$ is $3/2$), which Theorem 1,
needing positive upper density, does not cover. Its introduction and closing
remarks recall nearer facts, cited and not proved here: Birch's theorem that
for coprime $a,b$ the products $a^sb^t$ with $s\ge s_0$ and
$t_0\le t\le f(s_0,t_0)$ form a complete sequence, and the Erdős–Lewin
conjecture, proved for $\{2,3\}$ by Selfridge and Lewin independently, that
every large integer is a sum of numbers $2^r3^s$ with $r,s\ge1$, none
dividing another. These representations may use any number of terms; they say
nothing about whether a multiple of $2^n-3^k$ has the form $\rho_n$, with
exactly $k$ terms whose exponents of $3$ are $k-1,\ldots,0$. No claim or lead
cites the source.
