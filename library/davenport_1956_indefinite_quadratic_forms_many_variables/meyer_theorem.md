---
name: davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem
title: "Meyer's theorem, as reported (p. 81; applied on p. 90)"
desc: |
  Meyer's theorem as Davenport (1956) reports it, read in print: an
  indefinite quadratic form with rational coefficients in 5 or more
  variables represents 0, that is, has a zero in integers not all 0
  (p. 81, first paragraph; applied to a form with integral coefficients
  in 5 variables on p. 90). The paper says Meyer proved it in 1883,
  gives no reference and no proof, and states no bound for the zero.
tags: []
sources: []
created: 2026-10-27T08:16:14Z
updated: 2026-12-05T07:30:00Z
---

# Meyer's theorem, as reported (p. 81; applied on p. 90)

[[davenport_1956_indefinite_quadratic_forms_many_variables/_index|Source digest]]

***

## Statement

**Source.** H. Davenport, *Indefinite quadratic forms in many variables*,
Mathematika 3 (1956), 81–101, doi:10.1112/S0025579300001741. The statement
is the second sentence of the paper: lines 4–5 of the first paragraph of
Section 1, "Introduction", on p. 81. It is not a numbered result. The paper
applies it by name once, in the proof of Lemma 5 (p. 90, the paragraph that
begins "The form $F(T_1,\ldots,T_5)$ given by (45)"). Page numbers are the
printed ones; the edition read is identified on the
[[davenport_1956_indefinite_quadratic_forms_many_variables/_index|source card]].

**As printed** (p. 81). The paragraph opens with the conjecture "that any
indefinite quadratic form, with real coefficients, in 5 or more variables
assumes values arbitrarily near to 0 for suitable integral values of the
variables, not all 0", and continues: "The basis for this conjecture is the
fact, proved by Meyer in 1883, that any such form with rational coefficients
actually represents 0."

**In the corpus's words.** Let $Q(x_1,\ldots,x_n)$ be a quadratic form with
rational coefficients in $n\ge5$ variables, and let $Q$ be indefinite, that
is, take both positive and negative values at real points. Then there are
integers $x_1,\ldots,x_n$, not all 0, with $Q(x_1,\ldots,x_n)=0$.

**How the terms are read.**

- *"any such form".* The form of the sentence before it: an indefinite
  quadratic form in 5 or more variables, with "rational coefficients" in
  place of "real coefficients".
- *"represents 0".* The print does not define the phrase. The sentence
  before it speaks of values taken "for suitable integral values of the
  variables, not all 0", and on p. 90 the theorem is applied in the words
  "it represents zero properly", after which the proof takes "integers
  $T_1,\ldots,T_5$, not all zero" with $F(T_1,\ldots,T_5)=0$. So the
  conclusion is a zero in integers not all 0. Since $Q$ is homogeneous this
  is the same as a nonzero zero in $\mathbb{Q}^n$: a rational zero becomes an
  integral one on multiplying by a common denominator, and an integral zero
  is a rational one.
- *Rational or integral coefficients.* P. 81 says rational coefficients. On
  p. 90 the theorem is applied to a form that "has integral coefficients". A
  form with rational coefficients is a rational multiple of one with integral
  coefficients and has the same zeros, so the two are one statement.
- *Number of variables.* "5 or more" on p. 81; exactly 5 on p. 90.
- *Indefinite and singular.* The sentence on p. 81 says nothing of the
  determinant. The paper's own forms are sums of $r$ positive and $n-r$
  negative squares of real linear forms, $n$ squares in all (p. 81), hence
  non-singular. On p. 90 the form $F$ has $f_{11}>0$ and $f_{55}<0$, and the
  print says that it "is either indefinite or singular" before it applies
  the theorem; so there "indefinite" is said of a non-singular form, and the
  conclusion is drawn in both cases. A singular form with rational
  coefficients has a nonzero rational zero in its radical, so that case needs
  no theorem. A consumer that applies the statement to a non-singular
  indefinite form with rational coefficients in at least five variables is
  inside every reading of the sentence.

**Attribution.** "proved by Meyer in 1883" (p. 81). The print gives no
reference for it. The footnote mark in that paragraph stands on the word
"conjectured" and cites Oppenheim, Proc. Nat. Acad. Sci. U.S.A. 15 (1929),
724–727, for the conjecture. The paper has no reference list; its citations
are footnotes, and none of them names a paper of Meyer. On p. 90 the result
is "Meyer's theorem", again without a reference.

**What the statement does not give.** No bound for the size of the zero. The
paper takes its bound from Cassels and quotes it as Lemma 4 (p. 90): a
quadratic form in 5 variables with integral coefficients $f_{\mu\nu}$ that
has a zero in integers not all 0 has one with
$|T_\rho|<c(\max|f_{\mu\nu}|)^2$, where $c$ is an absolute constant. That is
a separate cited result (Cassels, Proc. Cambridge Philos. Soc. 51 (1955),
262–264, and 52 (1956), 604, by the footnote on p. 83), not carded and not
read.

**Read depth.** Claims checked: the first paragraph of p. 81 and the
paragraph of p. 90 that applies the theorem were read clause by clause on
the page images. No proof of Meyer's theorem was read, and this paper has
none.

## Against the corpus's premise

[[../wiki/theory/g1_tower/L3596_positive_gram_interval_image/_index|L3596]]
states its premise as "the published Meyer theorem for indefinite rational
quadratic forms in at least five variables", and its
[[../wiki/theory/g1_tower/L3596_positive_gram_interval_image/_proof|proof]]
uses it in the form: every indefinite rational form in at least five
variables has a nonzero rational zero. Read against the print:

- **Hypotheses.** The same three: a quadratic form, indefinite, with
  rational coefficients.
- **Number of variables.** "at least five" there, "5 or more" in the print.
- **Coefficients.** Rational in both. The print's one application is to a
  form with integral coefficients.
- **Conclusion.** The print's is a zero in integers not all 0; the claim's
  is a nonzero rational zero. They are equivalent for a form, by the
  one-line argument above, so the claim's wording is the print's statement
  in substance, not in its words.
- **Non-singular forms.** The claim applies the premise to the form
  $(F-r)\beta^tA^{-1}\beta-\beta_0^2$ in $d\ge5$ variables, which it shows to
  be non-singular of signature $(d-1,1)$. That is an indefinite form in the
  print's sense on either reading of "indefinite".
- **"Published".** The print publishes the statement and credits the proof
  to Meyer. It does not prove the theorem and does not say where Meyer's
  proof appeared.

## Proof pointer

None in this paper. The print's whole account of the proof is the phrase
"proved by Meyer in 1883". A reader who needs the proof must go to Meyer's
paper or to a later treatment; neither has a card here, and none was read
for this page.

## Dependencies

None stated in the print.

## Bears on

- [[../wiki/theory/g1_tower/L3596_positive_gram_interval_image/_index|L3596's rational Gram image]]
  takes this statement as its one outside premise: for each rational $r$
  with $0<r<F$ it needs a nonzero rational zero of a non-singular rational
  form of signature $(d-1,1)$, $d\ge5$, and reads the image
  $[0,F)\cap\mathbb{Q}$ off those zeros. The print supplies the existence of
  the zero,
  at the strength of a statement reported with its author and year. It
  supplies no bound for the zero, and the claim consumes none.
- [[../wiki/research/spine_potential/g1_tower_kill_l527/positive_source/quadratic_image|The quadratic image argument for L527's positive source]]
  uses the premise through L3596, for the same existence statement and with
  the same limit: the theorem gives a rational functional and no control of
  its height.

Cautions for a consumer. The statement is an existence statement for forms
with rational coefficients; the paper's own theorems, for forms with real
coefficients, need at least 37 squares of each sign and give values near 0,
not zeros. The proof of Meyer's theorem is outside this source.
