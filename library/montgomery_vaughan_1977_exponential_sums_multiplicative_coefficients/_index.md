---
name: montgomery_vaughan_1977_exponential_sums_multiplicative_coefficients
title: "Montgomery–Vaughan (1977): Exponential sums with multiplicative coefficients"
desc: |
  Theorem 2: if no Dirichlet L-function vanishes in Re s > 1/2 (the paper's
  GRH), every partial sum of a non-principal character mod q is
  << q^(1/2) log log q, for any x, with an absolute constant not made
  explicit; the proof uses the hypothesis for twists of the character by
  characters of small modulus. The hypothesis is a theorem here (the corpus's
  reading, not independently reviewed). Claims checked on the page images;
  proof not checked.
tags: []
sources: []
license: reserved
created: 2026-11-25T19:12:27Z
updated: 2026-11-25T19:48:58Z
---

# Montgomery–Vaughan (1977): Exponential sums with multiplicative coefficients

[[_index|..]]

[[montgomery_vaughan_1977_exponential_sums_multiplicative_coefficients/theorem_2|theorem_2]]: If no Dirichlet L-function has a zero with real part above 1/2, then for
every non-principal character chi mod q and every x the sum of chi(n) over
n <= x is << q^(1/2) log log q, with an absolute implied constant that the
paper does not make explicit. Claims checked on the page image of p. 70;
proof read only for where the hypothesis enters.

***

H. L. Montgomery and R. C. Vaughan, "Exponential Sums with Multiplicative
Coefficients," *Inventiones Mathematicae* **43** (1977), 69--82. The edition
read is the journal print, on the page images of volume 43 at the Göttingen
Digitization Center
(<https://gdz.sub.uni-goettingen.de/id/PPN356556735_0043>), where image
canvases 75--88 are printed pages 69--82. The first page prints the notice
"© by Springer-Verlag 1977", from which the term `reserved` is recorded, and
the last page prints "Received April 6, 1977". No file of this source is held:
no license on record permits its redistribution, and the card cites the
edition it names above.

## Theorem 2 and its hypothesis

The paper's main result, Theorem 1 (p. 70), bounds exponential sums
$\sum_{n\le N}f(n)e(na/q)$ uniformly over a class of multiplicative functions
$f$; the corpus does not consume it. The corpus consumes
[[montgomery_vaughan_1977_exponential_sums_multiplicative_coefficients/theorem_2|Theorem 2]]
(p. 70): on the paper's GRH, every partial sum of a non-principal character
modulo $q$, up to any $x$, is $\ll q^{1/2}\log\log q$. The paper presents it as
a conditional improvement on the Pólya–Vinogradov inequality, which it prints
as $|\sum_{n\le x}\chi(n)|<q^{1/2}\log q$ (display (7), p. 70), and calls it
essentially best possible, since Paley showed that infinitely many fundamental
discriminants $D\equiv1\pmod 4$ have
$\max_x|\sum_{n\le x}(D/n)|>\tfrac17D^{1/2}\log\log D$ (pp. 70--71).

The hypothesis is defined on p. 70: "By the Grand Riemann Hypothesis (GRH) we
mean that no Dirichlet $L$-function $L(s,\chi)$ has any zeros $\rho$ with
$\operatorname{Re}\rho>\frac12$." The proof is §§ 8--9 (pp. 78--81), with
Theorem 1 for the minor arcs (p. 71). § 8 reduces to primitive characters: for
$\chi$ modulo $q$ induced by $\chi^*$ modulo its conductor $r$, the paper
bounds $|\sum_{n\le x}\chi(n)|$ by $2^{\omega(q/r)}\max_y|\sum_{n\le
y}\chi^*(n)|$ and notes $2^{\omega(q/r)}\ll(q/r)^{1/2}$ (pp. 78--79). It then
uses Littlewood's bound $L(1,\chi)\ll\log\log q$, a consequence of GRH, and
its Lemma 2 (p. 79), which assumes $L(s,\chi)\ne0$ for
$\operatorname{Re}s>\frac12$ for one non-principal character $\chi$ modulo
$k$. § 9 (p. 80) applies Lemma 2 to $\psi\chi$, which it calls "a non-principal
character modulo $qr/d$", where $\psi$ runs over the characters modulo $r/d$
for a rational approximation $b/r$ with $r<(\log u)^3$ and $d\mid r$. So the
proof uses the hypothesis for $L$-functions of moduli beyond $q$, not only for
$L(s,\chi)$. The implied constant of Theorem 2 carries no subscript, so it is
absolute; the pages read give no value for it and do not say whether it is
effective.

The paper's GRH is the statement that no Dirichlet $L$-function, of any
modulus and any character, primitive or not, vanishes in
$\operatorname{Re}s>\frac12$, which
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|the
Lean proof's result of that form]] makes a theorem. So the hypothesis of
Theorem 2 is a theorem here, at the moduli beyond $q$ that § 9 uses as well,
and its bound rests on the authors' proof alone, which is not checked here;
this transfer is the corpus's own reading and is not independently reviewed.

## Reading status and use

**Read status: claims checked; proof not checked.** Theorem 2, the definition
of GRH and display (7) were checked clause by clause on the page image of
p. 70, and the inequality of § 8 for induced characters on those of
pp. 78--79. Display (7), $|\sum_{n\le x}\chi(n)|<q^{1/2}\log q$ for a
non-principal character $\chi$ modulo $q$ and any $x$, is the paper's report
of what "Pólya [9] and Vinogradov [10] independently showed", not a result it
proves. Pages 69--71 and 78--82 were read: the statement of results, the
remarks after Theorem 2, § 8 and § 9 for where the hypothesis enters, and the
references. Theorem 1 and Corollaries 1 and 2 were read as stated on p. 70 but
not checked; §§ 2--6, which prove them, and § 7, which proves the paper's
examples, were not read, and no step of the proof of Theorem 2 was verified.

[[../wiki/research/models_computation/guarded_mod8_termination/configuration_frontier|The
configuration frontier's wall-supply paragraph]] uses Theorem 2 to say what
the Riemann hypothesis for Dirichlet $L$-functions changes in L1235's
large-order condition: nothing for the wall denominators computed there. The
same page uses display (7) and the § 8 inequality, with no hypothesis, to
bound a coset count at a composite denominator through the conductors of the
characters trivial on the subgroup generated by 2. [[montgomery_vaughan_1979_mean_values_character_sums/_index|The same
authors' 1979 paper]] cites this one as its reference [7] for the
Pólya–Vinogradov inequality (p. 476).
