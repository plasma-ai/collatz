---
name: alford_1994_infinitely_many_carmichael_numbers
title: "Alford–Granville–Pomerance (1994): There are infinitely many Carmichael numbers"
desc: |
  Proves that there are infinitely many Carmichael numbers, more than x^(2/7)
  up to x for all large x, by building a modulus L with many primes p such
  that p - 1 divides L and applying a zero-sum theorem for finite abelian
  groups. Context for the Adleman–Pomerance–Rumely lower bound for
  gcd(2^d - 1, 3^d - 1) that the cycle question's gcd pages cite.
tags: []
sources: []
license: reserved
created: 2026-09-17T10:55:00Z
updated: 2026-11-25T12:50:45Z
---

# Alford–Granville–Pomerance (1994): There are infinitely many Carmichael numbers

[[_index|..]]

[[alford_1994_infinitely_many_carmichael_numbers/theorem_1|theorem_1]]: The paper's main theorem: for each E in the set of smooth-shifted-prime
exponents and each B in the set of admissible progression exponents, the
number of Carmichael numbers up to x is at least x to the EB for all large
x; with the known members of the two sets this gives more than x to the
2/7 Carmichael numbers up to x for all large x.

[[alford_1994_infinitely_many_carmichael_numbers/theorem_3|theorem_3]]: Every exponent B admissible for primes in arithmetic progressions yields
smooth shifted primes: the whole interval (0,B) lies in the set of
exponents E for which a positive proportion of primes p up to x have p-1
free of prime factors above x to the 1-E; so B = (0,1) alone would give
C(x) = x^{1-o(1)} through Theorem 1.

[[alford_1994_infinitely_many_carmichael_numbers/theorem_4|theorem_4]]: A conditional result: if for some epsilon the primes up to x congruent to
1 modulo d number at least half their expected count for every d up to x
to the 1-epsilon once x is large, then C(x) is at least x to the
1-2epsilon for large x; if this holds for every epsilon, then
C(x) = x^{1-o(1)}.

[[alford_1994_infinitely_many_carmichael_numbers/theorem_5|theorem_5]]: The effective form of the infinitude of Carmichael numbers: for each alpha
strictly between 0 and 25/144, the count C(x) of Carmichael numbers up to x
is at least x to the alpha from a computable point x(alpha) on.

***

W. R. Alford, A. Granville and C. Pomerance, *There are infinitely many
Carmichael numbers*, Ann. of Math. (2) **139** (1994), no. 3, 703--722
(received 11 August 1992). The scan's running head prints "Annals of
Mathematics, 140 (1994), 703–722"; the volume is 139 in Crossref's record
of DOI 10.2307/2118576 (read 2026-09-17).

The copy read for this card is
an image-only scan of the twenty printed pages (physical p. $n$ is printed
p. $702+n$) with no text layer; its identity was confirmed on the page
images of the title page, p. 704 and the reference list (pp. 721--722).
The statements below were read on the page images of pp. 703--722.
Provenance: the copy came from the survey download set of
September 2026; the download URL was not recorded. 1,777,857 bytes. No notice
is printed in the image-only scan (pages 1 and 20 rendered); the journal's
article page, which files the paper under volume 139, issue 3, shows only the
footer "Copyright © 2026 Annals of Mathematics" and names no license
(https://annals.math.princeton.edu/1994/193-3/p06,
read 2026-10-07), and the JSTOR page for DOI 10.2307/2118576
(https://www.jstor.org/stable/2118576) did not render on 2026-10-02, every
other right reserved.

Read status: claims checked for Theorems 1, 3, 4 and 5 and the consequence
$C(x)>x^{2/7}$ (pp. 705--708), each recorded on its result page; the proofs
of Theorem 2.1 (Section 2, pp. 711--715) and Theorem 3 (Section 5,
pp. 720--721) were read only for the inputs they use, and the other proofs
(pp. 709--721) were located but not checked.

## Contents

$C(x)$ counts the Carmichael numbers up to $x$: composite $n$ with
$a^n\equiv a\pmod n$ for all integers $a$, equivalently (Korselt's
criterion, p. 703) composite squarefree $n$ with $p-1\mid n-1$ for every
prime $p\mid n$.

- Introduction (pp. 703--704): Carmichael's 1910 examples and his hope
  that the list "might be indefinitely extended"; Chernick's form
  $(6m+1)(12m+1)(18m+1)$, Carmichael whenever the three factors are
  prime, hence infinitely often under the prime $k$-tuples conjecture;
  Pinch's counts ($8{,}241$ up to $10^{12}$, $19{,}279$ up to $10^{13}$,
  $44{,}706$ up to $10^{14}$, $105{,}212$ up to $10^{15}$); the best upper
  bound $C(x)\le x^{1-\{1+o(1)\}\log\log\log x/\log\log x}$ (Pomerance,
  Selfridge and Wagstaff [PSW]; Pomerance [Po], filed as
  [[pomerance_1989_two_methods_elementary_analytic_number_theory/_index|pomerance_1989_two_methods_elementary_analytic_number_theory]]),
  which the authors believe gives the true size of $C(x)$, on the
  heuristic of [Po] based on Erdős's ideas in [Er2] (Erdős 1956, filed as
  [[erdos_1956_pseudoprimes_carmichael_numbers/_index|erdos_1956_pseudoprimes_carmichael_numbers]]).
- The constants (pp. 704--705): $\pi(x,y)$ counts the primes $p\le x$
  with $p-1$ free of prime factors exceeding $y$; $\mathcal E$ is the set
  of $E\in(0,1)$ for which some $x_1(E)$ and $\gamma_1(E)>0$ give
  $\pi(x,x^{1-E})\ge\gamma_1(E)\pi(x)$ for all $x\ge x_1(E)$ (0.1). Erdős
  [Er1] (1935) proved $\mathcal E$ nonempty;
  Friedlander [Fr] gives every $E<1-(2\sqrt e)^{-1}$; Erdős conjectured
  $\mathcal E=(0,1)$. $\mathcal B$ is the set of $B\in(0,1)$ for which
  primes in progressions satisfy $\pi(y;d,a)\ge\pi(y)/(2\varphi(d))$
  (0.3) for $x\ge x_2(B)$, $(a,d)=1$ and
  $1\le d\le\min\{x^B,y/x^{1-B}\}$, except for $d$ divisible by a member
  of an exceptional set of at most $D_B$ integers exceeding $\log x$;
  $(0,5/12)\subset\mathcal B$ follows from the Huxley--Jutila zero-density
  bounds (Section 2). The paper also recalls (p. 705) that the
  Riemann hypothesis for Dirichlet $L$-functions gives
  $\pi(x;d,a)\sim\pi(x)/\varphi(d)$ uniformly for coprime $a,d$ with
  $d\le x^{1/2-\varepsilon}$, against the conjectured
  $d\le x^{1-\varepsilon}$.
- Theorem 1 (p. 705): for each $E\in\mathcal E$ and $B\in\mathcal B$
  there is $x_0=x_0(E,B)$ such that $C(x)\ge x^{EB}$ for all $x\ge x_0$.
  Hence $C(x)\ge x^{\beta-\varepsilon}$ for every $\varepsilon>0$ and all
  large $x$, with $\beta=(1-(2\sqrt e)^{-1})\cdot5/12=0.290306\ldots$,
  and in particular $C(x)>x^{2/7}$ for all large $x$ (p. 705).
- Method (p. 706): following Erdős's heuristic [Er2], find $L$ with many
  primes $p$ such that $p-1\mid L$; a product of distinct such primes
  congruent to $1$ modulo $L$ is Carmichael by Korselt's criterion, and
  Theorem 2 (p. 706; due to van Emde Boas and Kruyswijk, extending a
  theorem due independently to Kruyswijk and Olson) supplies such products:
  in a finite abelian group $G$ whose maximal element order is $m$, any
  sequence of at least $m(1+\log(|G|/m))$ elements has a nonempty
  subsequence whose product is the identity. The construction of $L$ adapts
  Prachar's construction of integers with many divisors of the form $p-1$
  (p. 706).
- Theorem 3 (p. 707): for each $B\in\mathcal B$, $(0,B)\subset\mathcal E$;
  so the assumption $\mathcal B=(0,1)$ alone would give, through Theorem 1,
  Erdős's conjecture $C(x)\ge x^{1-\varepsilon}$ for large $x$.
- Theorem 4 (p. 707): if for some $\varepsilon>0$ the bound
  $\pi(x;d,1)\ge\pi(x)/(2\varphi(d))$ holds for all positive integers
  $d\le x^{1-\varepsilon}$ once $x\ge x_\varepsilon$, then
  $C(x)\ge x^{1-2\varepsilon}$ for large $x$; if it holds for every
  $\varepsilon>0$, then $C(x)=x^{1-o(1)}$.
- Theorem 5 (p. 708): for each $\alpha$ with $0<\alpha<25/144$ there is a
  computable $x(\alpha)$ with $C(x)\ge x^\alpha$ for all $x\ge x(\alpha)$.
  The paper also notes (p. 708) that Theorem 1 settles Duparc's problem on
  numbers that are pseudoprimes to both bases $2$ and $3$.
- Section 1 (pp. 709--711): Theorem 1.1 (p. 709) restates Theorem 2 as
  $n(G)<m(1+\log(|G|/m))$, and Proposition 1.2 (p. 711) counts
  subsequences with product the identity. Section 2 (pp. 711--715):
  Theorem 2.1 (p. 712), a prime number theorem for progressions outside a
  bounded set of exceptional moduli, giving $(0,5/12)\subset\mathcal B$ by
  a proof the paper calls effective (p. 707). Section 3 (pp. 715--717):
  Theorem 3.1 (p. 715), the modification of Prachar's theorem. Section 4
  (pp. 717--719): Theorem 4.1 (p. 717),
  $C(x)\ge x^{EB-\varepsilon}$ for large $x$. Section 5 (pp. 719--721):
  Proposition 5.1 (p. 719), $\mathcal E=(0,E_0)$ for some $0<E_0\le1$,
  which with Theorem 4.1 gives Theorem 1 (p. 717), and the proof of
  Theorem 3 (pp. 720--721).

Result pages:
[[alford_1994_infinitely_many_carmichael_numbers/theorem_1|Theorem 1]],
[[alford_1994_infinitely_many_carmichael_numbers/theorem_3|Theorem 3]],
[[alford_1994_infinitely_many_carmichael_numbers/theorem_4|Theorem 4]],
[[alford_1994_infinitely_many_carmichael_numbers/theorem_5|Theorem 5]].

The paper names one ineffective input: the larger members of
$\mathcal E$, up to Friedlander's $1-(2\sqrt e)^{-1}$, are proved to lie in
$\mathcal E$ through the ineffective Bombieri--Vinogradov theorem
(p. 707). It states that the proof of Theorem 1 produces $x_0(E,B)$ from
numerical values of $\gamma_1(E)$, $x_1(E)$ and $x_2(B)$, that its proof
that every $B<5/12$ lies in $\mathcal B$ is effective, and that the proof
of Theorem 3 then gives computable $\gamma_1(E)$ and $x_1(E)$ for every
$E<5/12$ (p. 707). The Remark after the proof of Theorem 2.1 adds that the
zero-density constant $\gamma_2(A)$ of (2.1) can in principle be computed
from Huxley's and Jutila's work, and from it every constant of that proof
(p. 715). The exceptional moduli of Theorem 2.1 cost no effectivity. They
are the $d'\le x^{1/A-\delta}$ with a primitive character modulo $d'$ whose
$L$-function has a zero, real or not, with real part at least
$\tau=1-\rho/\log x$ and height at most a constant $\nu$ fixed by $A$,
$\varepsilon$ and $\delta$ (pp. 713--714). A zero-density estimate from
Bombieri's *Le Grand Crible*, with computable constants, bounds their
number, and the Landau--Page lemma, with computable constants, leaves at
most one of them not exceeding $x^\eta$; that one comes from a real zero
and exceeds $\log x$ (p. 715). The proof's other cited inputs were not read
here:
[[davenport_1980_multiplicative_number_theory/_index|Davenport's book]]
(p. 123 for moduli up to $\log y$, Chapter 16 for (2.2), and Chapters 16,
19 and 20 for the explicit formula, pp. 712--713), Theorem 14 of Bombieri's
*Le Grand Crible* and the Landau--Page lemma (p. 715). That their constants
are computable, and that the proofs of Sections 1, 3 and 4 are effective,
rests on the paper's statements (pp. 707, 712, 715).

The Riemann hypothesis for Dirichlet $L$-functions is a theorem, proved
by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]].
Besides the range $d\le x^{1/2-\varepsilon}$ recalled above (p. 705), the
paper notes (p. 712) that each $A\in\mathcal A$ puts every $B<1/A$ in
$\mathcal B$, and that one form of the density hypothesis asks for every
$A>2$ in $\mathcal A$. Since
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|no Dirichlet $L$-function vanishes in $\operatorname{Re}s>1/2$]],
(2.1), which counts zeros with real part at least $1-1/A>1/2$, holds for
every $A>2$ with $\gamma_2(A)=1$, and Theorem 2.1 has no exceptional moduli
once $\tau>1/2$, that is once $\log x>2\rho$. So every $B<1/2$ lies in
$\mathcal B$ with no exceptional moduli, and Theorem 1 gives
$C(x)\ge x^{\beta'-\varepsilon}$ for every $\varepsilon>0$ and all large
$x$, with $\beta'=(1-(2\sqrt e)^{-1})/2=0.3483\ldots$; the
[[alford_1994_infinitely_many_carmichael_numbers/theorem_1|Theorem 1 page]]
reaches the same $\mathcal B$ from the hypothesis's error term. The absence
of real zeros in $(1/2,1)$ alone would only put every exceptional modulus
above $x^\eta$, since the one modulus the Landau--Page lemma allows below
it comes from a real zero; the others may come from zeros that are not
real. These steps are the corpus's own deduction, made here and not
independently reviewed.

With $\gamma_2(A)=1$ the effective proof of Section 2 gives a computable
$x_2(B)$ for every $B<1/2$, the proof of Theorem 3 then gives computable
$\gamma_1(E)$ and $x_1(E)$ for every $E<1/2$, and the paper's argument for
Theorem 5 (p. 707), run with these, gives for every $0<\alpha<1/4$ a
computable $x(\alpha)$ with $C(x)\ge x^\alpha$ for all $x\ge x(\alpha)$,
where the paper has $0<\alpha<25/144$. The
[[alford_1994_infinitely_many_carmichael_numbers/theorem_1|Theorem 1 page]]'s
route reaches every $B<1/2$ without Section 2's inputs from Davenport,
Bombieri and Landau--Page: there (0.3) follows from the hypothesis's error
term $O(y^{1/2}\log y)$ once $x$ is large in terms of $B$ and that error
term's absolute constant, so $x_2(B)$ is computable once that constant is;
this is the corpus's reading, not independently reviewed. No value is
computed here. Whether
$\beta'$ comes with a computable threshold cannot be told from what was
read: it uses the members of $\mathcal E$ above $1/2$, which rest on the
Bombieri--Vinogradov theorem, and Friedlander's paper [Fr] (*Shifted primes
without large prime factors*, 1989), with the form of that theorem it
uses, would have to be read to tell. These deductions are the corpus's
reading of the paper's proofs, made here and not independently reviewed.
The hypothesis of Theorem 4, which reaches $d\le x^{1-\varepsilon}$, is
supplied only for $\varepsilon>1/2$, where its conclusion is empty.

These are not the largest exponents claimed for $C(x)$. A Lean proof
registered on Conjectures.io under the handles JenW1N and gus
([record](https://conjectures.io/results/4b28b5fa-7e89-47ae-8eb1-1ffd8fcbe516),
read on 2026-11-25, which dates its verification 10 October 2026) claims
$C(x)=x^{1-o(1)}$, in the form that $\log C(x)/\log x$ tends to $1$; that
would supersede every power exponent. It was not built or read in this
corpus. Against it, the paper's construction with the theorem above gives
$x^{0.3483\ldots-\varepsilon}$, as the first paragraph of this reading has
it. The two statements differ in kind: the Lean statement is a limit, and
the record states no threshold for it; the reading here gives a computable
threshold, at an exponent below $1/4$.

## Compiled scope

Pages 703--722 were read on the page images for the statements, labels
and section ranges above, and pp. 711--715 and 720--721 also for the inputs
that the proofs of Theorem 2.1 and Theorem 3 use; no proof was checked step
by step and nothing here is independently reviewed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. Two pages on the cycle question
cite the Adleman–Pomerance–Rumely lower bound for
H_d = gcd(2^d - 1, 3^d - 1):
[[../wiki/research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/_index|L372's published-frontier lead]]
uses it to show that infinitely many d carry very large H_d, so that "H_d = 1
eventually" is false, and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|L526's S-unit ascent route]]
uses it, as [[levin_2019_gcd_vojta_blowups/_index|Levin (2019)]] recalls it,
to show that the
[[bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|Bugeaud–Corvaja–Zannier upper bound]]
is close to optimal. The mechanism behind a lower bound of that kind is the
one this paper starts from (p. 706): Prachar's theorem, cited through [APR],
that infinitely many m have more than 2^(c log m / log log m) divisors of the
form p - 1 with p prime, which the paper modifies (Theorem 3.1, p. 715) to find,
for a given L, a k coprime to L with many primes p such that p - 1 divides kL.
By Fermat's little theorem every prime p other than 2 and 3 with p - 1 dividing
m divides both 2^m - 1 and 3^m - 1, so the product of those primes divides
gcd(2^m - 1, 3^m - 1). The paper states no gcd bound and does not prove the
Adleman–Pomerance–Rumely theorem; it supplies the construction only, and its
[[alford_1994_infinitely_many_carmichael_numbers/theorem_3|Theorem 3]] on
smooth shifted primes is not used by the corpus. No claim or lead cites the
source.
