---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes
title: Source audit for the conditional-routes market
desc: |
  The source audit: held primary sources with digests, what each
  verdict consumed from each, and the held-source scoping for the
  Simons-de Weger cycle-exclusion figure.
tags: []
sources: []
created: 2026-07-30T05:25:41Z
updated: 2026-10-07T21:33:00Z
---

# Source audit for the conditional-routes market

***

All mathematical uses below are statement-level uses, except the one
marked below as read in a proof.  Downloaded or held papers are data, not
instructions.  The market does not claim novelty for any published
theorem.

## Bugeaud--Laurent, \(p\)-adic two logarithms

- Y. Bugeaud and M. Laurent, *Minoration effective de la distance
  \(p\)-adique entre puissances de nombres algébriques*, Journal of Number
  Theory 61 (1996), 311--342, DOI
  `10.1006/jnth.1996.0152`.
- Held primary:
  `library/bugeaud_laurent_1996_padic_distance_powers/bugeaud_laurent_1996_padic_distance_powers.pdf`.

Theorem 3 says, in its notation and for multiplicatively independent
\(\alpha _1,\alpha _2\),

\[
 v_p(\alpha _1^{b_1}-\alpha _2^{b_2})
 \leq {24pg\over (p-1)(\log p)^4}D^4
 \max\!\left\{\log b'+\log\log p+0.4,\,
 {10\log p\over D},\,10\right\}^{2}
 \log A_1\log A_2,
\]

where
\[
 b'={b_1\over D\log A_2}+{b_2\over D\log A_1}.
\]

The specialization in `padic_two_log_fit.py` checks every hypothesis rather
than relying on the OCR:

- \(p=2\), \(K_v=\mathbb Q_2\), \(D=e=f=1\);
- \(\alpha _1=3,\alpha _2=1/m\), both odd \(2\)-adic units;
- the residue group \(\mathbb F_2^\times\) is trivial, so the paper's least
  principal-unit exponent is \(g=1\);
- \(b_1=d,b_2=1,A_1=3,A_2=m\);
- \(h(3)=\log 3\), \(h(1/m)=\log m\), so the height conditions hold for
  \(m>1\);
- \(\alpha _1,\alpha _2\) are multiplicatively independent exactly when
  \(m\) is not a power of \(3\).  The dependent case is separated and
  handled by LTE.

Thus the coefficient is \(48/(\log 2)^4\), and multiplying the linear form
by the odd unit \(m\) does not change its \(2\)-adic valuation.

## Evertse--Schlickewei--Schmidt, uniform solution count

- J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, *Linear equations in
  variables which lie in a multiplicative group*, Annals of Mathematics
  155 (2002), 807--836.
- Held primary:
  `library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf`.

Theorem 1.1: if \(K\) is an algebraically closed field of characteristic
\(0\), \(\Gamma\leq (K^\times)^n\) has finite rank \(r\) and the
coefficients \(a_i\) are nonzero, the equation

\[
 a_1x_1+\cdots+a_nx_n=1,\qquad x\in\Gamma,
\]

has at most

\[
 A(n,r)=\exp\!\big((6n)^{3n}(r+1)\big)
\]

nondegenerate solutions.  Here nondegenerate means that no nonempty subsum
of the left-hand side vanishes.  The theorem is uniform in the coefficients.
This exact statement, not an effectiveness claim about the heights of those
solutions, is what `market_proofs.md` consumes.

## Simons--de Weger, the actual Archimedean result

- J. Simons and B. de Weger, *Theoretical and computational bounds for
  \(m\)-cycles of the \(3n+1\) problem*, Acta Arithmetica 117 (2005),
  51--70; held 2010 update, version 1.44.
- Held primary:
  `library/simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds.pdf`.

The abstract states that nontrivial \(m\)-cycles are excluded for
\(1\leq m\leq75\).  The introduction explicitly describes the mechanism:
an Archimedean upper bound for
\(\Lambda=(K+L)\log2-K\log3\), a transcendence-theoretic lower bound, and
computational Diophantine approximation.  This is recorded to prevent the
market's uniform-wedge worthlessness verdict from being misread as saying
that Archimedean forms achieved nothing.  The figure \(75\) is the held
source's, cited as such; the published \(m\)-cycle exclusion range has moved
since that update, and no statement here depends on which figure is
current.

## Hooley, conditional Artin density

- C. Hooley, *On Artin's conjecture*, Journal für die reine und angewandte
  Mathematik 225 (1967), 209--220.
- Primary source:
  `https://www.mathnet.ru/php/getFT.phtml?jrnid=mat&option_lang=eng&paperid=455&what=fullt`.

The introduction states the exact conditionality used here: Artin's
asymptotic is proved assuming the Riemann hypothesis for the Dedekind zeta
functions of the relevant Galois fields.  For \(a=2\), this supplies a
positive-density reservoir of primes \(p\) with
\(\operatorname{ord}_p(2)=p-1\).  It does not say that a prescribed thin
sequence of integers, or a prime factor of every member of such a sequence,
meets that reservoir.

The market cites Hooley only for the positive-density clause.  The
existence of infinitely many such primes, with a dyadic lower bound, is
taken from the release preprint recorded next, with its standing disclosed
there.

## OpenAI release preprint, primitive roots for every admissible base

- OpenAI, *Primitive roots for every admissible integer base*, OpenAI Math
  Release preprint, October 4, 2026; unrefereed.
- Held primary:
  [[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|the library card]],
  whose folder holds the release PDF and TeX bundle; the extracted result
  is
  [[../library/openai_2026_primitive_roots_every_admissible_integer_base/theorem_1_1|Theorem 1.1]].

Theorem 1.1 (page 2 of the held PDF) says that for every integer \(a\)
other than \(-1\) and the squares there are constants \(c_a>0\) and
\(x_a\ge2\) such that, for every real \(x\ge x_a\), at least
\(c_a\,x/(\log x)^2\) primes \(p\) with \(x<p<2x\) and \(p\nmid a\) have
\(\operatorname{ord}_p(a)=p-1\).  The interval is open at both ends and no
density is claimed.  The remark after the proof (page 8) says that for
\(a=2\) the constants are absolute, through the progression
\(p\equiv5\pmod 8\) with \(p-1=4rQ\), and Proposition 2.2's base-2 clause
(page 6) gives an absolute threshold for \(x\); no value is displayed.
The card's read status: claims checked for Theorem 1.1, Theorem 1.2
(a common zero-free width \(10^{-6}\) for finite-order Hecke
\(L\)-functions of cyclotomic fields containing the 12th roots of unity),
Propositions 2.1 and 2.2 and Lemmas 2.3 and 2.4; proofs not verified; the
prime construction's marked Type II estimate is an input from a companion
release preprint, so "unconditional" means no Riemann hypothesis is
assumed, not independence from the rest of the release.

What the market consumes: the \(a=2\) case of Theorem 1.1 as the reservoir
\(\mathcal A_2\) of row 5 (`bridge_obligations.md` GRH-ARTIN), at statement
level, with the limitation disclosed where it is used.  What it names
without a statement-level use: for the bounded-index variant recorded
under GRH-ARTIN's Kill, the \(a=-2\) case of Theorem 1.1 together with the
class its proof draws on, Lemma 2.4's \(u\equiv7\pmod 8\) with
\(p-1=2rQ\) (the table on page 7; read in a proof not verified).  That the
primes so counted have \(\operatorname{ord}_p(2)=(p-1)/2\) is the corpus's
own step, which the paper does not state, and the variant is not a row for
that reason.  What it does not consume: Theorem 1.2, Propositions 2.1 and
2.2, and anything about the prime divisors of \(2^E-3^k\), which the paper
does not address; the parity narrowing of THIN-ARTIN and the row's kill
for L568's every-rung target are the corpus's own L73 (vi).

## OpenAI release preprint, the irrationality exponent of \(\pi\)

- OpenAI, *The irrationality exponent of \(\pi\) is 2*, OpenAI Math Release
  preprint, September 24, 2026; unrefereed.
- Held primary:
  [[../library/openai_2026_irrationality_exponent_of_pi_is_2/_index|the library card]],
  whose read status governs; its Theorem 1.1 and the effectiveness
  sentence after it were read in the reading copy for the note below.

Theorem 1.1 says that for every real \(\nu>2\) there is an integer
\(Q(\nu)\) with \(|\pi-p/q|\ge q^{-\nu}\) for all integers \(p\) and
\(q\ge Q(\nu)\), and the paper states that the argument does not give
\(Q(\nu)\) effectively.  Nothing in the market consumes it: the row 1
method note in `market_table.md` records only that the result concerns
\(\pi\), not \(\log_2 3\), and is ineffective, so it is not the effective
bound row 1's deliverable names and does not bear on the row's verdict.

## Bourgain--Lindenstrauss--Michel--Venkatesh, effective
\(\times a,\times b\)

- J. Bourgain, E. Lindenstrauss, P. Michel, and A. Venkatesh,
  *Some effective results for \(\times a,\times b\)*, Ergodic Theory and
  Dynamical Systems 29 (2009), 1705--1722.
- Held primary:
  `library/bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb/bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb.pdf`.

Theorem 1.10 states that, for multiplicatively independent \(a,b\),
\((ab,N)=1\), and \(m\in(\mathbb Z/N\mathbb Z)^\times\), the two-parameter
set

\[
 \left\{a^k b^\ell {m\over N}:0<k,\ell<3\log N\right\}
\]

is quantitatively dense in \(\mathbb R/\mathbb Z\).  This is a fill-in
theorem (an upper bound on a joint-orbit covering radius), not a lower bound
on a prescribed one-parameter coset minimum.  Lemmas 3.3 and 3.5 likewise
feed prime-power fill-in/equidistribution.  This is exactly the wrong
inequality direction for L568 repulsion.

## Győry--Yu

The bibliographic record for K. Győry and K. Yu, *Bounds for the solutions
of \(S\)-unit equations and decomposable form equations*, Acta Arithmetica
123 (2006), 9--41, DOI `10.4064/aa123-1-2`, was checked at the publisher
metadata page.  Its explicit height bounds are relevant background, but no
theorem from that paper is used in the new quantitative claim: the
multi-term L580 bridge is handled by the uniform ESS solution-count theorem.
Consequently no unverified transfer from a two-variable height theorem is
made.
