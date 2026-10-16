---
name: erdos_1949_strong_law_large_numbers
title: "Erdős (1949): On the strong law of large numbers"
desc: |
  Erdős (1949): a 1-periodic f with mean zero and unit mean square and a
  lacunary n_k whose averages of f(n_k x) are unbounded almost everywhere,
  and the strong law along every lacunary sequence under a mean-square
  Fourier tail O((log log n)^{-2-eps}). Metric context for the fractional
  parts of x (3/2)^n in Mahler's 3/2 problem; it decides no given x.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:16:06Z
---

# Erdős (1949): On the strong law of large numbers

[[_index|..]]

[[erdos_1949_strong_law_large_numbers/remark_p52|remark_p52]]: Erdős's statements, given without proof, that some f and lacunary n_k have
sums of f(n_k x) exceeding N (log log N)^{1/2-eps} by an unbounded factor
almost everywhere, while every such sum is o(N (log N)^{1/2+eps}) almost
everywhere.

[[erdos_1949_strong_law_large_numbers/theorem_1|theorem_1]]: Erdős's construction of a 1-periodic f with mean zero and unit mean square
and a lacunary sequence n_k for which the averages of f(n_k x) have limit
superior infinity for almost all x, with the variant (5) whose mean-square
Fourier tail is below 1/(log log log n)^eps.

[[erdos_1949_strong_law_large_numbers/theorem_2|theorem_2]]: Erdős's sharpening of Kac, Salem and Zygmund: if the mean-square Fourier tail
of f is O(1/(log log n)^{2+eps}) for some eps > 0, then the averages of
f(n_k x) along every lacunary sequence tend to 0 for almost all x.

***

P. Erdős: On the strong law of large numbers, Trans. Amer. Math. Soc. 67 (1949),
51--56 MR 11,375c; Zentralblatt 34,72.

For a 1-periodic $f$ with $\int_0^1f=0$ and $\int_0^1f^2=1$, and a sequence
with $n_{k+1}/n_k>c>1$, Theorem 1 exhibits an $f$ and an $n_k$ such that for
almost all $x$ the averages $\frac1N\sum_{k\le N}f(n_kx)$ have limit superior
$\infty$ (p. 51, display (3)), answering no to the question whether the strong
law of large numbers proved by Kac, Salem and Zygmund under a Fourier tail
condition holds for every such $f$. Theorem 2 sharpens Kac, Salem and Zygmund:
the mean-square tail condition
$\int_0^1(f-\phi_n(f))^2=O(1/(\log\log n)^{2+\epsilon})$ for some
$\epsilon>0$ already forces the averages to tend to $0$ almost everywhere
(p. 51, display (4)). Erdős also states, without proof, that a slight
modification of the construction of Theorem 1 gives an $f$ and $n_k$ for which
the divergence persists although
$\int_0^1(f-\phi_n(f))^2<1/(\log\log\log n)^{\epsilon}$, with $\epsilon$
unspecified (pp. 51--52, display (5)), and notes a gap between (4) and
(5). He further states, again without proof, that some $f$ and $n_k$ have
$\limsup_N N^{-1}(\log\log N)^{-1/2+\epsilon}\sum_{k\le N}f(n_kx)=\infty$
almost everywhere (display (6)), whereas normalizing by
$N(\log N)^{1/2+\epsilon}$ always gives limit $0$ (display (7)), and remarks
that the constructed $f$ is unbounded, so the bounded case stays open (p. 52).
The construction of Theorem 1 sums Rademacher functions $r_m(x)$ over blocks
with weights $(A_k(v_k-u_k))^{-1/2}$ and takes for $n_k$ the integers $2^m$
whose exponents $m$ lie in carefully spaced intervals (pp. 52--55); the proof
of Theorem 2 is a sketch by correlation bounds and a dyadic covering
(pp. 55--56).

Source: <https://users.renyi.hu/~p_erdos/1949-09.pdf>. No notice is printed on
pp. 51--52 or 55--56; the hosting archive's site footer speaks for the site, not
the paper (https://users.renyi.hu/~p_erdos/, read 2026-10-02); the publisher's
issue page could not be read on 2026-10-02
(https://www.ams.org/journals/tran/1949-067-01/ redirected to a page holding
only site navigation), and the publisher's copyright policy page
(https://www.ams.org/publications/authors/ctp, read 2026-10-02) states that the
"AMS permits the noncommercial use of its copyrighted works for educational
purposes only, such as to quote brief passages or to copy small portions of
content for personal use in teaching or research" and names Creative Commons
licenses only for its open-access series, every other right reserved.

Read status: claims checked for the setting, Theorems 1 and 2 and displays
(3) to (7), read clause by clause on the page images of the print; the proof
of Theorem 1 and the sketch of Theorem 2 followed for structure. Displays (5),
(6) and (7) are stated in the paper without proof. A second reader checked
the result pages' statements, hypotheses, labels and pages against the
print; the proofs were not independently reviewed. Result pages:
[[erdos_1949_strong_law_large_numbers/theorem_1|theorem_1]],
[[erdos_1949_strong_law_large_numbers/theorem_2|theorem_2]] and
[[erdos_1949_strong_law_large_numbers/remark_p52|remark_p52]].

**Results.**

- [[erdos_1949_strong_law_large_numbers/theorem_1|Theorem 1]] (p. 51) and the variant (5) (pp. 51--52): some
  normalized $f$ and lacunary $n_k$ have averages of $f(n_kx)$ with limit
  superior $\infty$ almost everywhere.
- [[erdos_1949_strong_law_large_numbers/theorem_2|Theorem 2]] (p. 51): the tail condition (4) gives the strong
  law (2) along every lacunary sequence.
- [[erdos_1949_strong_law_large_numbers/remark_p52|Remarks (6) and (7)]] (p. 52): growth bounds for the sums,
  stated without proof.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Indirect: metric context for
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem]], which asks whether some $x>0$ keeps the fractional part of
$x(3/2)^n$ in $[0,1/2)$ for every $n\ge0$, so that the frequency of such $n$
among the first $N$ is $1$ for every $N$. The paper studies averages of a
periodic $f$ along a lacunary sequence for almost every $x$:
[[erdos_1949_strong_law_large_numbers/theorem_2|Theorem 2]] gives the strong
law under the tail condition (4), and
[[erdos_1949_strong_law_large_numbers/theorem_1|Theorem 1]] shows that some
normalized $f$ and $n_k$ fail it. These are almost-everywhere statements: they
decide no given $x$ and are silent on every null set of $x$, and the Z-numbers
form one, by [[mahler_1968_powers_three_halves/_index|Mahler's]] bound (24) on
their number. The setting asks only $n_{k+1}/n_k>c>1$, and whether the sketch
of Theorem 2 covers a non-integer sequence such as $(3/2)^n$ was not checked
here; the discrepancy theorem for real lacunary sequences that covers
$(3/2)^n$ is carded at
[[erdos_1949_uniform_distribution_modulo_1_lacunary_sequences/_index|Erdős–Koksma
(1949)]], and the exceptional multipliers are constructed at
[[peres_schlag_2010_lacunary_sequences/_index|Peres–Schlag (2010)]] and
[[dubickas_2006_fractional_parts_lacunary/_index|Dubickas (2006)]]. The source
is context, not a consumed result. No lead consumes it.
