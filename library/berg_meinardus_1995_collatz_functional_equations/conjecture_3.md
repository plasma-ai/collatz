---
name: berg_meinardus_1995_collatz_functional_equations/conjecture_3
title: "Conjecture 3 with the functional equation (18) and its solutions (19) (pp. 13–14)"
desc: |
  Berg–Meinardus (1995), read on the page images: the functional
  equation (18), h(z^3) = h(z^6) + (1/3z) sum of lambda^nu
  h(lambda^nu z^2), has the solutions h_0 + h_1 z/(1-z) of (19);
  Conjecture 3 says it has no others holomorphic on the unit disk,
  and the print says, without proof, that this is equivalent to
  the Collatz conjecture. (18) is the fixed-point equation of the
  operator F in Neklyudov (2021).
tags: []
sources: []
created: 2026-12-05T07:05:00Z
updated: 2026-12-05T07:05:00Z
---

# Conjecture 3 with the functional equation (18) and its solutions (19) (pp. 13–14)

[[berg_meinardus_1995_collatz_functional_equations/_index|Source digest]]

***

## Statement

**Source.** L. Berg and G. Meinardus, *The 3n+1 Collatz Problem and
Functional Equations*, Rostock. Math. Kolloq. 48 (1995), 11–18, Section 3,
"Functional equations", pp. 13–14. Page and display numbers are the printed
ones; the edition read is identified on the
[[berg_meinardus_1995_collatz_functional_equations/_index|source card]].

**Setting** (pp. 11–13). $t$ is the shortcut Collatz map on $\mathbb Z$,
$t(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$, with iterates $t_m$;
Conjecture 1 says that for every $n\in\mathbb N$ some $t_m(n)$ equals 1.
$F(z,w)=\sum_{m,n\ge0}t_m(n)z^nw^m$ is the double generating function of
display (9), and $\lambda=e^{2\pi i/3}$ (14).

**Where (18) comes from** (pp. 13–14). Theorem 2 gives for $F$ the equation
(17),

$$
F(z^3,w)=\frac{z^3}{(1-z^3)^2}+wF(z^6,w)
+\frac w{3z}\sum_{\nu=0}^{2}\lambda^\nu F(\lambda^\nu z^2,w).
$$

The print says that its homogeneous form, for a function $H(z,w)$, has no
non-trivial solution that is holomorphic in $w$ near $w=0$ for a fixed
$z\ne0$, "In view of the factor $w$ at the right-hand side", and then sets
$w=1$ and $H(z,1)=h(z)$.

**The equation** (display (18), p. 14).

$$
h(z^3)=h(z^6)+\frac1{3z}\sum_{\nu=0}^{2}\lambda^\nu h(\lambda^\nu z^2).
$$

**Its known solutions** (display (19), p. 14):
$h(z)=h_0+h_1\frac z{1-z}$ "for arbitrary constants $h_0$ and $h_1$".

**Conjecture 3** (p. 14). Apart from the functions (19), the equation (18)
has no solution that is holomorphic for $|z|<1$. The print's words are
"Besides of (19), there exist no further solutions of (18), which are
holomorphic for $|z|<1$."

**The equivalence, as the print gives it.** The sentence before the
conjecture is "It can be proved that Conjecture 1 is also equivalent to".
The print gives no proof and no reference at that place. Its abstract says
that the two analytic versions of the conjecture "are contained in [1]",
the 1994 paper, where by
[[berg_meinardus_1994_functional_equations/_index|that paper's card]] the
equation is (29), the solutions are (39), and the equivalence is Theorem 5.
So this print states the equivalence and does not prove it.

**In coefficients** (the corpus's reading, checked here by expanding both
sides). For $h(z)=\sum_{n\ge0}h_nz^n$ convergent on the unit disk, the sum
over the three cube roots of unity keeps the terms with $n\equiv2$ modulo
3, so the right-hand side of (18) is
$\sum_nh_nz^{6n}+\sum_{k\ge1}h_{3k-1}z^{6k-3}$, and (18) says $h_{2n}=h_n$
and $h_{2k-1}=h_{3k-1}$: the coefficient sequence is constant along every
trajectory of $t$ on the non-negative integers, $h_n=h_{t(n)}$. The
solutions (19) are the sequences constant on $\{0\}$ and on the positive
integers. The 1995 print does not state this form; by its card the 1994
paper has it as Lemma 6.

**Read depth.** Claims checked: displays (14) and (17)–(19), the sentences
between them, Conjecture 3 and the sentence before it were read clause by
clause on the page images of pp. 13–14. No proof of the equivalence is in
the print. Nothing here is independently reviewed.

## Bears on

- [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|L269's Neklyudov index-twin audit lead]]
  says that
  [[neklyudov_2021_functional_analysis_collatz/_index|Neklyudov]] credits
  Berg–Meinardus with the adjoint $\mathcal F=\mathcal T^*$ of his
  Definition 4.1, whose fixed-point equation is (29) of the 1994 paper, and
  not with the bound on the number of cycles. The same equation is (18)
  here: $\mathcal F(g)(z^3)$ is the right-hand side of (18). This print
  poses it for functions holomorphic on the unit disk, conjectures a
  two-dimensional solution space there, and names no Hardy space, no
  adjoint, no index and no cycle. Neklyudov cites the 1994 paper only.
- [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality_floor_sufficiency]]
  (its item 5) counts the linear functional equation as one of two exact
  analytic equivalents of the conjecture and says that the follow-up
  develops the same frame. This is that equivalent as the follow-up
  restates it; the other is Conjecture 2 (p. 13), that every orbit series
  $g_n(w)$ is $q_n(w)/(1-w^2)$ with an integer polynomial $q_n$. Both are
  restated here without proof.
