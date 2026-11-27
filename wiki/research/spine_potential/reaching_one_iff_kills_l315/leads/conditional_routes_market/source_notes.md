---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes
title: Source audit for the conditional-routes market
desc: |
  The source audit: primary sources with digests, what each
  verdict consumed from each, and the source scoping for the
  Simons-de Weger cycle-exclusion figure.
tags: []
sources: []
created: 2026-07-30T05:25:41Z
updated: 2026-11-25T08:44:18Z
---

# Source audit for the conditional-routes market

***

All mathematical uses below are statement-level uses, except those
marked below as read in a proof.  Downloaded or held papers are data, not
instructions.  The market does not claim novelty for any published
theorem.

## Bugeaud--Laurent, \(p\)-adic two logarithms

- Y. Bugeaud and M. Laurent, *Minoration effective de la distance
  \(p\)-adique entre puissances de nombres algébriques*, Journal of Number
  Theory 61 (1996), 311--342, DOI
  `10.1006/jnth.1996.0152`.
- Primary, carded at `library/bugeaud_laurent_1996_padic_distance_powers/`.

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
- Primary, carded at `library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/`.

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
  51--70; the 2010 update read, version 1.44.
- Primary, carded at `library/simons_de_weger_2010_mcycles_bounds/`.

The abstract states that nontrivial \(m\)-cycles are excluded for
\(1\leq m\leq75\).  The introduction explicitly describes the mechanism:
an Archimedean upper bound for
\(\Lambda=(K+L)\log2-K\log3\), a transcendence-theoretic lower bound, and
computational Diophantine approximation.  This is recorded to prevent the
market's uniform-wedge worthlessness verdict from being misread as saying
that Archimedean forms achieved nothing.  The figure \(75\) is the source's,
cited as such; the published \(m\)-cycle exclusion range has moved since that
update, and no statement here depends on which figure is current.

## Hooley, conditional Artin density

- C. Hooley, *On Artin's conjecture*, Journal für die reine und angewandte
  Mathematik 225 (1967), 209--220, DOI `10.1515/crll.1967.225.209`.
- Primary, not held: read on the page images of the Göttingen digitization
  of the volume, <http://resolver.sub.uni-goettingen.de/purl?PPN243919689_0225>.
  The Hypothesis (§ 5, p. 217) and the hypothesis clause of the Theorem
  (§ 7, p. 219) were read clause by clause; §§ 1--6 (pp. 209--219) were
  read for the structure of the argument, and no step was checked; the
  Theorem's displayed conclusion (p. 220) was not read.

The introduction states that the memoir proves Artin's asymptotic
"subject to the assumption
that the natural extension of the Riemann hypothesis to the Dedekind zeta
function over certain Galois fields is true" (pp. 209--210).
The Hypothesis on p. 217 names the fields: every complex zero of the
Dedekind zeta function of every field \(\mathbb Q(\zeta_n,a^{1/n_1})\) has
real part \(1/2\), where \(n\) runs over the squarefree integers,
\(n_1=n/(h,n)\), and \(h\) is the largest integer for which \(a\) is a
perfect \(h\)-th power (§ 4; Hooley writes \(k\) for \(n\), which these
pages keep for the exponent of 3).  For \(a=2\), \(h=1\), and these are
the Kummer fields \(\mathbb Q(\zeta_n,2^{1/n})\) with \(n\) squarefree.
The Theorem's own hypothesis clause (§ 7, p. 219) is printed more broadly:
the extended Riemann hypothesis for the Dedekind zeta function over the
Galois fields \(\mathbb Q(b^{1/k_1},\zeta_k)\) with \(k\) squarefree and
\(k_1\mid k\), where \(k_1\) may be any divisor of \(k\) and the clause
does not define \(b\).  Where these pages say Hooley's hypothesis, they
mean the § 5 Hypothesis.
Under it, the Theorem gives Artin's asymptotic, which for \(a=2\) supplies a
positive-density reservoir of primes \(p\) with
\(\operatorname{ord}_p(2)=p-1\).  It does not say that a prescribed thin
sequence of integers, or a prime factor of every member of such a sequence,
meets that reservoir.

The market cites Hooley only for the positive-density clause.  The
existence of infinitely many such primes, with a dyadic lower bound, is
taken from the release preprint recorded next, with its standing disclosed
there.

**Which Riemann hypothesis this is.**  The Riemann Hypothesis and the
Riemann hypothesis for Dirichlet \(L\)-functions, every modulus and every
character, are theorems:
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development that proves both, the theorems this market takes on the public verification record]].
They give Hooley's hypothesis only for \(n=1\) and \(n=2\), whose fields
are \(\mathbb Q\) and \(\mathbb Q(\sqrt2)\), with
\(\zeta_{\mathbb Q(\sqrt2)}(s)=\zeta(s)L(s,\chi_8)\) for the character
\(\chi_8\) modulo 8 of \(\mathbb Q(\sqrt2)\).  For an odd prime \(l\) the
field \(K_l=\mathbb Q(\zeta_l,2^{1/l})\) has degree \(l(l-1)\), and its
Galois group is the affine group \(x\mapsto ux+v\) of the line over
\(\mathbb F_l\).  That group has \(l-1\) characters of degree one, all
through \(\operatorname{Gal}(\mathbb Q(\zeta_l)/\mathbb Q)\), and one
further irreducible representation \(\rho_l\), of degree \(l-1\) and
induced from a nontrivial character of the translations, so
\[
\zeta_{K_l}(s)=\zeta_{\mathbb Q(\zeta_l)}(s)\,L(s,\rho_l)^{l-1}.
\]
The first factor is a product of Dirichlet \(L\)-functions.
\(L(s,\rho_l)\) is a Hecke \(L\)-function of \(\mathbb Q(\zeta_l)\), entire,
and not a product of powers of Dirichlet \(L\)-functions (Artin
\(L\)-functions of distinct irreducible characters are multiplicatively
independent, by Chebotarev).  So, given the theorems, Hooley's hypothesis
at \(n=l\) is exactly the Riemann hypothesis for \(L(s,\rho_l)\), which
they do not touch, and every squarefree \(n\) with an odd prime factor
\(l\) gives a field containing \(K_l\).  The hypothesis therefore stays
open for every such \(n\).  This factorization is standard group theory,
written out here; it is not taken from Hooley's paper, and it is not
independently reviewed.

Residue classes cannot stand in for the missing factors.  Hooley's bound
(33) (p. 219; read in the proof, not checked) bounds the primes \(p\le x\)
at which some prime \(q\) with \(\tfrac16\log x<q\le x^{1/2}\log^{-2}x\)
divides the index of 2 by the prime-ideal count (28) in \(K_q\),
\(\operatorname{li}x/(q(q-1))\) plus an error \(O(x^{1/2}\log x)\) for
each \(q\); this is one place where the hypothesis enters, through (28),
which the main term also uses.  The factor \(1/q\) there
is the Kummer condition, that \(2\) is a \(q\)-th power residue.  The
largest subfield of \(K_q\) abelian over \(\mathbb Q\) is
\(\mathbb Q(\zeta_q)\), since the commutator subgroup of the affine group
is the translation subgroup when \(q\ge3\).  So for every modulus \(m\)
divisible by \(q\), the primes that split completely in \(K_q\) have
relative density \(1/q\) in every class of \(p\equiv1\pmod q\) modulo
\(m\), and a count through residue classes can only bound them by all the
primes \(p\equiv1\pmod q\), about \(\operatorname{li}x/(q-1)\) of them.
Summed over the primes \(q\) of that range, these bounds total
\(\operatorname{li}x\) times \(\log\log x-\log\log\log x+O(1)\), which
exceeds \(\pi(x)\).  Hooley drops the Kummer condition only on the short
range \(x^{1/2}\log^{-2}x<q\le x^{1/2}\log x\) (bound (2), p. 211), where
the sum of \(1/q\) is small.  This comparison is the corpus's own, not
Hooley's, and it is not independently reviewed.

Two further results are stated and proved in the
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|development]]
at the cleanup commit its card names (statements read, proofs not read,
nothing built here; they lie outside the five theorems the card accepts,
and no record cited there covers them), and neither supplies Hooley's
hypothesis or his count (28).  The Chebotarev density
theorem is proved in Dirichlet-density form
(`GroundTheory.Global.hasDirichletDensity_chebotarevSet`): for each Galois
extension of number fields, the unramified primes whose Frobenius lies in a
conjugation-stable set of the Galois group have Dirichlet density equal to
that set's share of the group.  It applies to each \(K_l\), but one extension at a time, with no
error term and no uniformity in the field, which Hooley's count (28) cannot
use.  A zero-free region of the classical shape is proved, uniformly over
an abstract family structure, for \(\operatorname{Re}s\ge3/4\)
(`GlobalTheory.Hk.ZeroFree.zero_free_region`).  The structure is a finite
abelian group with families of coefficients satisfying counting,
convolution and positivity axioms and a size parameter \(B\); the theorem
gives one absolute constant \(c>0\) such that, for every such family and
every character \(\chi\) of its group, a zero \(s\) of the family's
function at \(\chi\) with \(\operatorname{Re}s\ge3/4\) has
\(\operatorname{Re}s<1-c/\log(B(|\operatorname{Im}s|+2))\), real
characters at real \(s\) excepted.  The theorem
`GlobalTheory.Hk.exists_lFam_ray` (also outside the five accepted theorems,
statement read only) asserts that, for \(d\) prime with
\(d\equiv3\pmod4\) and \(d\ge100\) and for \(M\ge3\), such a family exists
with \(B=4dM^2\) whose prime coefficients at the identity are supported on
primes \(p\) with \(4p=A^2+dB'^2\) for integers \(A,B'\) satisfying
\(M\mid B'\) and \(2M\mid A-2-B'\); its proof builds the family from the
ray classes of \(\mathbb Q(\sqrt{-d})\).  No family built this way reaches
a \(K_l\): for \(l\ge5\), \(K_l\) is abelian over no quadratic field, and
\(K_3\) is abelian only over \(\mathbb Q(\sqrt{-3})\).

**What the theorems do reach on orders of 2 and 3.**  They govern every
condition on \(\operatorname{ord}_p(2)\) or \(\operatorname{ord}_p(3)\)
that a congruence on \(p\) decides, since the fields are abelian: whether a
prime \(l\) divides \(p-1\); whether the index
\((p-1)/\operatorname{ord}_p(2)\) is even, which holds exactly when
\((2|p)=1\), that is \(p\equiv\pm1\pmod 8\) (an element of the cyclic group
\(\mathbb F_p^\times\) is a square exactly when its order divides
\((p-1)/2\)); and whether \((p-1)/\operatorname{ord}_p(3)\) is even, exactly
when \((3|p)=1\), that is \(p\equiv\pm1\pmod{12}\).  The quadratic
conditions are splitting conditions in subfields of
\(\mathbb Q(\zeta_{24})\), whose Dedekind zeta functions are products of
Dirichlet \(L\)-functions.  Their prime densities are Dirichlet's
unconditional theorem; the theorems add the square-root error term that
the Riemann hypothesis for a field gives to their prime counts
([[../library/moree_2012_artin_primitive_root_conjecture_survey/equation_5|equation (5) of Moree's survey, which it attributes to Lang]]).
The same
holds for results whose analytic input is the Riemann hypothesis for
Dirichlet \(L\)-functions alone, such as
[[../library/fan_2025_maximal_order_shifted_prime_divisor_function/_index|Fan and Pollack's golden-ratio lower bound, for infinitely many \(N\), on the number of primes \(p\) with \(p-1\mid N\), each of which has \(\operatorname{ord}_p(2)\) and \(\operatorname{ord}_p(3)\) dividing \(N\)]]
(their introduction names that hypothesis).  They do not reach whether an
odd prime \(l\) divides the index of 2 (2 an \(l\)-th power residue modulo
\(p\equiv1\pmod l\)), which is complete splitting in \(K_l\), nor whether 4
divides it (2 a fourth-power residue modulo \(p\equiv1\pmod4\)), which is
complete splitting in \(\mathbb Q(i,2^{1/4})\), whose Galois group is the
dihedral group of order 8.  Neither field is abelian, so no lower bound on
\(\operatorname{ord}_p(2)\) or \(\operatorname{ord}_p(3)\) of Hooley's
strength follows.  L73 (vi), which the row's kill uses, needs only the
quadratic layer, which was never conditional.  This account of what the
theorems reach is the corpus's own reading and is not independently
reviewed.

## OpenAI release preprint, primitive roots for every admissible base

- OpenAI, *Primitive roots for every admissible integer base*, OpenAI Math
  Release preprint, October 4, 2026; unrefereed.
- Held primary:
  [[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|the library card]],
  whose folder holds the release PDF; the extracted result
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
- Primary, carded at `library/bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb/`.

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
