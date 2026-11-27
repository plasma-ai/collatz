---
name: theory/g2_divergence/L11095_ordinary_repetition_complexity/_proof
title: "Ordinary binary paths force a complexity floor \u2014 argument"
desc: "Complete author argument, exact dependencies and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Ordinary binary paths force a complexity floor — argument

***

If the factors are equal, subtract their $m$ iterated recurrences:
$b^m(y_{j+m}-y_{i+m})=a^m(y_j-y_i)$. Coprimality gives divisibility
by $b^m$. Conversely, states congruent modulo $b^m$ have the same admitted
first digit, since $M$ is odd and $b\ge2$ makes the two choices distinct
modulo $b$. The successor states are congruent modulo $b^{m-1}$.
Induction proves the reverse implication.

All states are positive and $a>b$, so they strictly increase. The real
iterated formula gives $y_j\le\xi(a/b)^j$; subtracting the positive $y_i$
makes the upper inequality strict. Thus every pair of factors starting
at indices $0\le i<j$ with
$j<(m\log b-\log\xi)/\log(a/b)$ is distinct. Counting those starting
positions proves the displayed linear lower bound, with a constant
depending on the fixed source, not on $m$.

For Thue-Morse choose a substitution block length $L$ with
$m\le L<2m$. At each of the $L-m+1$ internal offsets there are at most
two possible factors. At each of the $m-1$ crossing offsets there are
at most four adjacent block pairs. Therefore

$$p(m)\le2(L-m+1)+4(m-1)=2L+2m-2<6m.$$

For all three stated pairs, $b^7>a^6$, equivalently
$\log b/\log(a/b)>6$. A complete Thue-Morse digit word would contradict
the floor for large $m$. The exact comparison uses integer powers of
the stated small parameters; no asymptotic experiment is used.
The unchanged finite source guards provide additional exact checks
of the factor/residue equivalence.

No upper complexity bound has been proved for the unknown ordinary word.
Computability, determinism and a small 2-adic dimension do not supply one.
The conclusion excludes this specified word, not any whole literal
language or complete Collatz map.


**Verification record.** Author-recorded complete argument with the finite checks specified on the shared evidence page. No external theorem, independent review or Lean proof is used beyond the dependencies explicitly named above.
