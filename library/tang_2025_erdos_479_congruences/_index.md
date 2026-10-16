---
name: tang_2025_erdos_479_congruences
title: "Tang (2025): A note on Erdős Problem 479"
desc: |
  An unpublished note proving that for every i >= 1 infinitely many n satisfy
  2^n ≡ 2^i (mod n), with n = ip for primes p in a progression fixed by the
  orders of 2 modulo the odd prime powers dividing i. Context on the order
  of 2 modulo prime powers, beside Korec–Znám's primitive-root condition.
tags: []
sources: []
license: unstated
created: 2026-09-06T05:08:26Z
updated: 2026-10-08T14:32:49Z
---

# Tang (2025): A note on Erdős Problem 479

[[_index|..]]

[[tang_2025_erdos_479_congruences/theorem_3_1|theorem_3_1]]: Tang's explicit proof that, for every integer i at least 1, infinitely many
positive integers n satisfy 2^n ≡ 2^i (mod n), by taking n = ip for primes
p in a progression given by multiplicative orders.

***

Quanyu Tang's *A Note on Erdős Problem #479: Infinitude of the Sets
$A(2^i)$ and Related Results* (2 December 2025) is an unpublished author
manuscript. Its p. 1 explicitly disclaims novelty of the underlying
number-theoretic statements and describes the power-of-two argument as
expository and independent; it may or may not coincide with the unpublished
Graham–Lehmer–Lehmer proof. No accepted or published version was located.

Theorem 3.1, stated on p. 4 and proved on pp. 4–5, states that for every
integer $i\geq1$ there are infinitely many positive integers $n$ with
$2^n\equiv2^i\pmod n$. Section 2 (pp. 1–3) surveys the values of $k$ for
which $A(k)=\{n\ge1:2^n\equiv k\pmod n\}$ is known to be infinite,
and ends (p. 3) by saying that the
question remains open for every fixed $k$ other than
$k\in\{0,-1,-2,2^i:i\geq1\}$. The survey gives $k=0$ as immediate ($A(0)$
is the set of powers of $2$), $k=-1$ with Kalmynin and the OEIS, and $k=-2$
with Kin Y. Li et al. As the note reports on p. 1, Erdős and Graham (1980,
p. 96) attribute to Graham, Lehmer and Lehmer the infinitude for the values
$k=2^i$ and for $k=-1$; Theorem 3.1 covers the cases $k=2^i$ only.

Read status: claims checked for Theorem 3.1 (p. 4), read clause by clause
on the page images with its proof (pp. 4–5) read step by step; the p. 1
disclaimer and the Section 2 survey (pp. 1–3) were read on the page images.
Nothing is independently reviewed.

**Extracted result.** [[tang_2025_erdos_479_congruences/theorem_3_1|Theorem 3.1]]
(p. 4): for every integer $i\geq1$, infinitely many positive integers $n$
satisfy $2^n\equiv2^i\pmod n$.

**Edition read.** The copy read for this card is the unpublished author
manuscript dated 2 December 2025 on its p. 1, which prints no notice and no
arXiv stamp. The manuscript is posted as `A_note_on_Erdos_Problem_479.pdf` in
the author's GitHub repository
(https://github.com/QuanyuTang/Erdos-Problem-479-Note); read 2026-10-07, that
GitHub repository holds the PDF, its TeX source and a README whose citation line
gives the same date, and no license file. An arXiv query for the author and
title on 2026-10-02 found no arXiv record for the paper; the term is unstated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context on the arithmetic of powers of 2 modulo integers. The
proof of [[tang_2025_erdos_479_congruences/theorem_3_1|Theorem 3.1]] rests on
the order of a power of 2 modulo an odd prime power: with
$d=\operatorname{ord}_{q^e}(2)$, the power $2^i$ has order $d/\gcd(d,i)$
modulo $q^e$, so $q^e\mid2^{i(p-1)}-1$ exactly when
$p\equiv1\pmod{d/\gcd(d,i)}$. Part (v) of
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]] is the
same order formula applied to $2^n\equiv3^k\pmod p$, and
[[korec_znam_1987_note_3x1/_index|Korec–Znám (1987)]] reach their sufficient
residue classes modulo $p^n$ through 2 being a primitive root modulo $p^2$,
hence modulo $p^n$. The note concerns $n\mid2^n-2^i$, not Collatz orbits or
the cycle equation, and the source is context, not a consumed result. No lead
consumes it.
