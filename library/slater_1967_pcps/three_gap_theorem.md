---
name: slater_1967_pcps/three_gap_theorem
title: "Three gap theorem (displays (17), (18) and (35)–(37), pp. 1118–1121)"
desc: |
  Slater's three gap (return-time) theorem, read in print: the gaps
  between successive r >= 0 with {r theta} < phi are a, b or a + b,
  where a and b are the least positive integers with {a theta} < phi
  and {b theta} > 1 - phi (display (17)); for irrational theta the
  densities (18) and the continued-fraction values and frequencies
  (35)-(37). Stated for the interval [0, phi) only, any phi in (0, 1);
  the interval at any position is reported as Florek's statement.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-12-05T02:46:31Z
---

# Three gap theorem (displays (17), (18) and (35)–(37), pp. 1118–1121)

[[slater_1967_pcps/_index|Source digest]]

***

## Statement

**Source.** Noel B. Slater, *Gaps and steps for the sequence nθ mod 1*, Proc.
Cambridge Philos. Soc. 63 (1967), 1115–1123, doi:10.1017/S0305004100042195.
The paper numbers its displays and has no numbered theorem. The result is
displays (12)–(18) of Section 3, "Simple results for gaps" (pp. 1117–1118),
and displays (35)–(37) with the sentence after them, under "Gap results
(irrational θ)" in Section 4 (pp. 1120–1121). Page and display numbers are
the printed ones; the edition read is identified on the
[[slater_1967_pcps/_index|source card]].

**Setting** (p. 1115). $\theta$ is real with $0<\theta<1$, $r$ runs over
$0,1,2,3,\ldots$, and $\{x\}$ is the fractional part. For $\phi$ with
$0<\phi<1$ the gap problem asks for the differences between successive $r$
with

$$
\{r\theta\}<\phi
$$

(display (1)): the return times of the orbit $\{r\theta\}$, $r\ge0$, to the
interval $[0,\phi)$. Greek letters are real numbers between 0 and 1 and
italic letters are non-negative integers (Section 2, p. 1115).

**The three gaps** (displays (12)–(17), pp. 1117–1118). Let $a$ and $b$ be the
least positive integers with

$$
\{a\theta\}<\phi,\qquad \{b\theta\}>1-\phi
$$

(display (12)), and put $\alpha=\{a\theta\}$ and $\beta=1-\{b\theta\}$
(display (3) for these $a$, $b$). Then
$\max(\alpha,\beta)<\phi\le\alpha+\beta$ (displays (14) and (15)). If $r$
satisfies (1), the next integer that satisfies it is $r+d_r$, where
(display (17))

- $d_r=a$ when $0\le\{r\theta\}<\phi-\alpha$;
- $d_r=a+b$ when $\phi-\alpha\le\{r\theta\}<\beta$;
- $d_r=b$ when $\beta\le\{r\theta\}<\phi$.

So the gaps take at most three values, one the sum of the other two, and the
gap $a+b$ occurs only when $\phi<\alpha+\beta$ (p. 1118: "the sum gap $a+b$
occurring when there is *inequality* in (15)"). The gaps $a$, $a+b$, $b$ found
for one $\phi$ are the gaps for every $\phi'$ with
$\max(\alpha,\beta)<\phi'\le\alpha+\beta$ (note (I), p. 1118).

**Hypotheses, as printed.** On $\theta$: Section 3 assumes $\theta$ irrational
"at first" (p. 1117) and then says that for rational $\theta$ "the results
(17) still hold" (p. 1118), so (17) is stated for every $\theta$ in $(0,1)$.
On $\phi$: the problem is posed for every $\phi$ in $(0,1)$, and the one
sentence on its size is "it will usually be assumed that $\phi\le\frac12$, so
that $a\ne b$" (p. 1117). That is a convention with a weak inequality, not a
hypothesis of (17), and no later display is restricted to
$\phi\le\frac12$.

**Densities** (display (18), p. 1118; $\theta$ irrational). Let $S$, $T$, $U$
count the $r$ in $0\le r\le R$ that are followed by a gap $a$, $a+b$, $b$.
As $R\to\infty$,

$$
S\sim R(\phi-\alpha),\qquad T\sim R(\alpha+\beta-\phi),\qquad
U\sim R(\phi-\beta),
$$

the lengths of the three ranges of $\{r\theta\}$ in (17). (The print has
$a+\beta-\phi$ in the middle term, a misprint for $\alpha+\beta-\phi$.) The
three densities add to $\phi$: the number of gaps in $0\le r\le R$ is
asymptotic to $R\phi$, the average gap is $1/\phi$, and
$\min(a,b)<1/\phi<a+b$ (note (II) and display (22), p. 1119).

**Continued fraction form** (displays (23)–(26), p. 1119; (35)–(37),
pp. 1120–1121; $\theta$ irrational). Write $\theta=[0,x_1,x_2,\ldots]$ with
convergents $p_m/q_m=[0,x_1,\ldots,x_m]$, and

$$
\eta_m=(-1)^m(q_m\theta-p_m)>0,\qquad q_{-1}=0,\ q_0=1,\ p_{-1}=1,\ p_0=0,\
\eta_{-1}=1,
$$

so that $\eta_{m-1}=x_{m+1}\eta_m+\eta_{m+1}$. The print says (p. 1120) that
"Any $\phi$ in $[0,1]$ can be expressed uniquely" as

$$
\phi=(n+1)\eta_l+\eta_{l+1}+\psi,\qquad 0<\psi\le\eta_l,
$$

(display (37)) with $l\ge1$ and $0\le n\le x_{l+1}-1$, and, when $x_1>1$,
also $l=0$ with $0\le n\le x_1-2$ (display (36)). For that $l$, $n$, $\psi$
the pair $a$, $b$ is $q_l$ and $q_{l+1}-(n+1)q_l$, with $\alpha$, $\beta$
equal to $\eta_l$ and $(n+1)\eta_l+\eta_{l+1}$, in this order for even $l$ and
interchanged for odd $l$ (display (35)). The gaps and their asymptotic
relative frequencies are then:

| Gap | Frequency |
| --- | --- |
| $q_l$ | $n\eta_l+\eta_{l+1}+\psi$ |
| $q_{l+1}-nq_l$ | $\eta_l-\psi$ |
| $q_{l+1}-(n+1)q_l$ | $\psi$ |

The print gives the three frequencies in the order of "the corresponding $a$,
$a+b$, $b$ of (35)" (pp. 1120–1121), which is the order of the table for even
$l$. The table matches each frequency to its gap by value; substituting (35)
and (37) in (18) gives the same matching for both parities of $l$. The
frequencies are the densities of (18), so they add to $\phi$, not to 1. By
(15) and (17) the gap $q_{l+1}-nq_l$, the sum of the other two, is absent
exactly when $\psi=\eta_l$. For exact gap counts with $r$ up to any $q_u$,
$u>l$, the print refers to Slater's 1950 paper (p. 1121).

**An interval at another position.** The paper treats the interval
$[0,\phi)$ only. Its one sentence on a moved interval follows (17) (p. 1118):
"Florek (1) stated this result (presumably on the basis of the present type
of argument) for irrational $\theta$, with (1) generalized to the form
$\mu\le\{r\theta\}<\mu+\phi$." The paper does not prove that form, does not
say whether $\mu+\phi$ may exceed 1, and derives the continued fraction
formulas for (1) alone. Florek's note is its reference (1), K. Florek, *Une
remarque sur la répartition des nombres nξ (mod 1)*, Colloq. Math. 2 (1951),
323–324, which has no card here and was not read. Since $\{r\theta+\gamma\}$
lies in $[0,\phi)$ exactly when $\{r\theta\}$ lies in the arc of the circle
of length $\phi$ that starts at $\{-\gamma\}$, a statement about return times
of $\{r\theta+\gamma\}$ is a statement of Florek's form, not of this paper's.

**Rational $\theta$.** For $\theta=p/q$ in lowest terms the print takes
$\phi=(f+1)/q$, so that (1) reads $\{r\theta\}\le f/q$, and gives the exact
numbers of gaps over a period (displays (19)–(21), p. 1118, and (38)–(41),
p. 1121). These are listed on the source card and have no page here.

**Read depth.** Claims checked: displays (1), (3), (12)–(18), (22)–(26),
(35)–(37) and the sentences around them were read clause by clause on the
page images of pp. 1115 and 1117–1121. The arguments were read for structure
and not verified; the one check made here is the substitution named under
the table. Nothing here is independently reviewed.

## Against the survey's form

[[alessandri_berthe_1998_three_distance_theorems/_index|Alessandri–Berthé (1998)]]
quotes the three gap theorem in its Section 4 (author-copy pp. 13–14) and
says that the formulation is Slater's, in the notation of this paper. Read
against the print:

- **Notation.** The survey writes $\alpha$ for Slater's $\theta$, $\beta$ for
  $\phi$, $c_k$ for $x_k$, $k$ for $l$ and $m$ for $n+1$. In the print
  $\alpha$ and $\beta$ are the two numbers $\{a\theta\}$ and
  $1-\{b\theta\}$. With that dictionary the unique expansion, its index
  ranges and the three gap values agree.
- **Length of the interval.** The survey states the theorem for
  $\beta\in{]0,\frac12[}$. The print has no such hypothesis: it poses the
  problem for $0<\phi<1$, says only that $\phi\le\frac12$ "will usually be
  assumed", and gives the expansion (37) for "Any $\phi$ in $[0,1]$".
- **The number $\theta$.** The survey takes $\alpha$ irrational. The print
  states (17) for rational $\theta$ too, and (18), (35)–(37) for irrational
  $\theta$.
- **Frequencies.** The three numbers are the same. The survey defines the
  frequency of a gap as its frequency in the sequence of successive gaps;
  the print's numbers are counts per unit of $r$ (display (18)) and add to
  the interval length, so a frequency in the sequence of gaps is the printed
  number divided by $\phi$.
- **Position.** The survey remarks that, by density, the theorem holds for
  any interval of the circle of length $\beta$. The print states the theorem
  for $[0,\phi)$ and reports the moved interval as Florek's statement.
- **Agreements.** The survey's remark that the two gaps that always occur
  are the least positive $l_1$, $l_2$ with $\{l_1\alpha\}<\beta$ and
  $\{l_2\alpha\}>1-\beta$ is display (12), and its remark that the largest
  gap has frequency zero when $\eta_k=\psi$ is the print's condition
  $\phi=\alpha+\beta$.
- **Rational case.** The survey credits this paper with the equivalence of
  the three distance and three gap theorems "in the case of an open
  interval". Section 5 of the print (display (44), p. 1121) says that for
  $\theta=p/q$ the gaps for $\{r'\theta'\}\le N/q$, where $\theta'=p'/q$ and
  $pp'\equiv1\bmod q$, are $q$ times the steps of
  $\{1\theta\},\ldots,\{N\theta\}$, with equal numbers; the condition is a
  weak inequality, the same as $\{r'\theta'\}<(N+1)/q$.

## Proof pointer

Pp. 1117–1118. Display (13) places $\{a\theta\}$ and $\{b\theta\}$ as the
extremes of $\{r\theta\}$ for $0<r<a+b$; (14) restates (12), and (15) is said
to follow by examining $\{|a-b|\theta\}$. Display (16) bounds the difference
of two solutions of (1) below by $a$ or $b$ according to the order of their
fractional parts, and (17) "follows from (16)", with the middle case left to
the reader as "similar to the argument after (7)", the corresponding case of
the step theorem (p. 1116). Display (18) uses the uniform distribution of
$\{r\theta\}$ for irrational $\theta$. For the continued fraction form,
Section 4 (pp. 1119–1120) takes the pairs $a$, $b$ that solve the basic
formula $b\alpha+a\beta=1$ (display (8)) from the principal and intermediate
convergents (display (30), "seen from (24) and (25)"), rearranges them as
(35), and reads the admissible $\phi$ off (14) and (15).

## Dependencies

Within the paper: display (3) and the basic formula (8)–(10) of Section 2;
the continued fraction identities (23)–(26) and the solution set (30)–(31).
Outside it: the uniform distribution of $\{r\theta\}$ for irrational
$\theta$, used for (18) without a citation. The print credits the elementary
argument for the three gaps to a remark of Florek and the first continued
fraction treatment to Slater's 1950 paper (Proc. Cambridge Philos. Soc. 46,
525–534); neither is carded.

## Bears on

- [[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/leads/slater_return_times/_index|L441's Slater return-time lead]]
  names this theorem as the timing instrument for the door's absolute-F0
  clause, which asks for one defect constant over every intercept. The print
  supplies three return times to $[0,\phi)$, fixed by the continued fraction
  of $\theta$ and by $\phi$ through (37). It does not supply the interval at
  any position, which is the clause the lead needs for every intercept: that
  is Florek's statement by this paper's report. Tier-0 literature context,
  consumed by nothing.
- [[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/leads/stratum_closure_chain/_index|L441's stratum-closure chain]]
  composes the same theorem with L381's SEP as its third link, at the same
  strength and with the same limit on position.
- [[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
  cites the theorem as classical context for its self-contained Lemma GS: at
  most three values, two at a special length. In the print the two-value
  case is $\phi=\alpha+\beta$, that is $\psi=\eta_l$. The lemma package uses
  the shape only; L346's proof page also lists the degenerate structure among
  its classical imports and records that the two pages disagree on this.
- [[../wiki/research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|L428's quantized-record-improvement lead]]
  names "Florek–Slater's exact three-letter renewal law" among published
  spacing instruments. The print supports the pairing to this extent: it
  credits Florek with the elementary argument and with the moved interval,
  and gives the exact values itself.

Cautions for a consumer. The gap values depend on $\phi$ through the
expansion (37), so "set by the continued fraction and the interval length"
means through that expansion. The frequencies are asymptotic densities in
$r$, not counts that are uniform in position. The interval is anchored at 0.
