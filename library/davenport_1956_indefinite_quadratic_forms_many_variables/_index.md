---
name: davenport_1956_indefinite_quadratic_forms_many_variables
title: "Davenport (1956): Indefinite quadratic forms in many variables"
desc: |
  Davenport (1956), Indefinite quadratic forms in many variables,
  Mathematika 3, 81-101, read in print. It proves that a real indefinite
  quadratic form with at least 37 positive and 37 negative squares takes
  values arbitrarily near 0 at integer points other than the origin. Its
  opening paragraph reports, as proved by Meyer in 1883, that an
  indefinite form with rational coefficients in 5 or more variables
  represents 0: the premise of the rational Gram-image construction. The
  paper applies Meyer's theorem by name once (p. 90) and gives neither a
  proof of it nor a reference for it.
tags: []
sources: []
license: reserved
created: 2026-10-27T08:16:14Z
updated: 2026-12-05T08:51:43Z
---

# Davenport (1956): Indefinite quadratic forms in many variables

[[_index|..]]

[[davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem|meyer_theorem]]: Meyer's theorem as Davenport (1956) reports it, read in print: an
indefinite quadratic form with rational coefficients in 5 or more
variables represents 0, that is, has a zero in integers not all 0
(p. 81, first paragraph; applied to a form with integral coefficients
in 5 variables on p. 90). The paper says Meyer proved it in 1883,
gives no reference and no proof, and states no bound for the zero.

***

## Source and access

H. Davenport, *Indefinite quadratic forms in many variables*, Mathematika
**3** (1956), no. 2, 81–101 (received 5 August 1956, revised 22 September
1956). DOI
[10.1112/S0025579300001741](https://doi.org/10.1112/S0025579300001741)
(Crossref: Wiley, in print December 1956; ISSN 0025-5793, online ISSN
2041-7942).

The copy read for this card is the publisher's PDF from Wiley Online Library,
where the article is served at
https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/S0025579300001741:
21 physical pages, printed pp. 81–101 (PDF p. $n$ is printed p. $80+n$), a
scanned journal print with an OCR text layer that garbles the formulas;
785,108 bytes. Its first page prints the journal's masthead ("Mathematika",
"A Journal of Pure and Applied Mathematics", "Vol. 3. Part 2. December,
1956. No. 6."), the title, the author's name and, at its foot, "[Mathematika
3 (1956), 81–101]"; its last page prints "University College, London." and
"(Received 5th August, 1956; revised 22nd September, 1956.)". Every page was
read on its page image, and the page and display numbers on this card are
the printed ones. The journal's pages print no copyright line and name no
license. The Crossref record of the article (read 2026-12-05) names Wiley
Online Library's terms and conditions for the version of record; Wiley's
article page refused an automated request on 2026-12-05 and was not read.
The article's page on Cambridge Core
(https://www.cambridge.org/core/journals/mathematika/article/abs/indefinite-quadratic-forms-in-many-variables/9533360D8FECEC350C45E1DEF8C7FAC8,
read 2026-12-05) states "Copyright © University College London 1956" and
does not mark the article Open Access, every other right reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

No transcription of the work is made: its terms are reserved, and what the
corpus uses of it is restated on this card's result pages and checked
against the print.

The paper prints no abstract. The extract on the Cambridge Core page is the
first paragraph of the Introduction (p. 81) without its footnote mark.

## Digest and reading status

The paper has two theorems and sixteen lemmas, and numbers its displays
(1)–(69). Its forms are real quadratic forms $Q(x_1,\ldots,x_n)$ that are
sums of $r$ positive and $n-r$ negative squares of real linear forms, $n$
squares in all, so they are non-singular. The conjecture it addresses
(p. 81, with a footnote to Oppenheim, Proc. Nat. Acad. Sci. U.S.A. 15 (1929),
724–727) is that every indefinite real quadratic form in 5 or more variables
takes values arbitrarily near 0 at integer points other than the origin.
Throughout, $\|\theta\|$ is the distance from $\theta$ to the nearest integer,
$e(\xi)=e^{2\pi i\xi}$, and $F\ll G$ means $|F|<cG$ for a suitable constant
$c$.

- **Section 1, Introduction** (pp. 81–83). Meyer's theorem is named as the
  basis of the conjecture; see the
  [[davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem|result page]].
  Known cases: diagonal forms in five variables (Davenport and Heilbronn,
  J. London Math. Soc. 21 (1946), 185–193) and forms with one cross-product
  term (Watson, Proc. London Math. Soc. (3) 3 (1953), 170–181). **Theorem 1**
  (pp. 81–82): if $n\ge185$, $r\ge37$ and $n-r\ge37$ (display (1)), then for
  every $\epsilon>0$ there are integers $x_1,\ldots,x_n$, not all 0, with
  $|Q(x_1,\ldots,x_n)|<\epsilon$ (display (2)). **Theorem 2** (p. 82): the
  same conclusion under $r\ge37$ and $n-r\ge37$ alone (display (3)). Two
  consequences are stated on p. 82. By a result of Oppenheim (Quart. J. Math.
  (2) 4 (1953), 54–59 and 60–66), a form under (3) whose coefficients are not
  all in rational ratios takes values at integer points that are dense in the
  reals. And the region
  $|X_1^2+\cdots+X_r^2-X_{r+1}^2-\cdots-X_n^2|<1$ (display (4)) contains a
  point other than the origin of every $n$-dimensional lattice, a star body
  of infinite type in Mahler's sense. The method is the Davenport–Heilbronn
  form of the Hardy–Littlewood method, with the estimates it needs deduced
  from the hypothesis that (2) has no solution, through a bound of Cassels
  for the size of a zero of a quadratic form (Proc. Cambridge Philos. Soc. 51
  (1955), 262–264, and 52 (1956), 604).
- **Section 2, preliminaries to the proof of Theorem 1** (pp. 83–86). It is
  enough to take $\epsilon=1$, and the proof assumes $|Q(x)|\ge1$ at every
  integer point other than 0 (display (5)) for a contradiction. After an
  integral change of variables $Q$ is positive on the first $r$ coordinates
  and negative on the last $n-r$ (displays (6)–(9)). With a real zero
  $(c_1,\ldots,c_n)$ of $Q$ in general position (display (11)) and
  $P_j=[\frac23c_jP]$ (display (12)), $S(\alpha)$ is the sum of
  $e(\alpha Q(x))$ over the box $P_j\le x_j\le2P_j$ (display (13)). **Lemma
  1** (p. 85): there is an even real kernel $K$ with $|K(\alpha)|\ll1$ and
  $|K(\alpha)|\ll|\alpha|^{-n-1}$ whose transform
  $\psi(\theta)=\int e(\theta\alpha)K(\alpha)\,d\alpha$ has $0\le\psi\le1$,
  $\psi(\theta)=0$ for $|\theta|\ge1$ and $\psi(\theta)=1$ for
  $|\theta|\le\frac13$ (displays (14)–(19)). Under (5),
  $\Re\int_0^\infty S(\alpha)K(\alpha)\,d\alpha=0$ (display (22)), and the
  range of integration is cut at $P^{-3/2}$, $P^{-1/2}$ and $P^{1/4}$
  (display (23)).
- **Section 3, the range $P^{-1/2}<\alpha<P^{1/4}$** (pp. 86–91). Write
  $Q=\sum\lambda_{jk}x_jx_k$ (display (24)). **Lemma 2** (p. 87): let
  $1\le Z\le P$; if for some $m$ columns of $(\lambda_{jk})$ the inequalities
  $\|2\alpha\sum_k\lambda_{jk}z_k\|<P^{-1}$ for $j=1,\ldots,n$ and $|z_k|<Z$
  have no solution in integers not all 0 (displays (26), (27)), then
  $|S(\alpha)|\ll Z^{-m/2}P^n(\log P)^{n/2}$ (display (28)). The columns are
  split into five sets of at least 37, the first being columns 1 to 37 and
  the last columns $n-36$ to $n$ (pp. 88–89); this is where $n\ge185$ enters.
  **Lemma 3** (p. 89): if the hypothesis of Lemma 2 fails for all five sets,
  there is a form $\Phi$ in 5 variables with $|\phi_{\mu\nu}|\ll\alpha Z^2$,
  $\|\phi_{\mu\nu}\|\ll ZP^{-1}$, $\phi_{11}>0$, $\phi_{55}<0$ and
  $|\Phi(T)|\ge2\alpha$ at every integer point other than 0 (displays
  (36)–(40)). **Lemma 4** (p. 90), quoted from Cassels: a form in 5 variables
  with integral coefficients $f_{\mu\nu}$ that has a zero in integers not all
  0 has one with $|T_\rho|<c(\max|f_{\mu\nu}|)^2$, $c$ an absolute constant
  (display (46)). With $Z=P^{1/9}\alpha^{-1/3}(\log P)^{-1}$ (display (47)),
  **Lemma 5** (p. 90): the hypothesis of Lemma 2 holds for at least one of
  the five sets, so that $|S(\alpha)|\ll Z^{-37/2}P^n(\log P)^{n/2}$ (display
  (35)) throughout the range. Its proof rounds $\Phi$ to a form $F$ with
  integral coefficients and $f_{11}>0>f_{55}$, applies Meyer's theorem to
  $F$, the one place where the paper applies it by name, and then Lemma 4.
  **Lemma 6**
  (p. 91):
  $\int_{P^{-1/2}}^{P^{1/4}}|S(\alpha)K(\alpha)|\,d\alpha\ll P^{n-2-1/18}(\log P)^n$.
- **Section 4, the range $0<\alpha<P^{-3/2}$** (pp. 91–94). $I(\alpha)$ is
  the integral over the box that corresponds to $S(\alpha)$ (display (49)).
  **Lemma 7** (p. 91): $|S(\alpha)-I(\alpha)|\ll P^{n+2}\alpha^2+P^n\alpha$
  for $0<\alpha<P^{-1}$ (display (50)). **Lemma 8** (p. 92):
  $|I(\alpha)|\ll\alpha^{-n/2}(\log2P^2\alpha)^{n/2}$ for $\alpha>P^{-2}$.
  **Lemma 9** (p. 93): $\Re\int_0^\infty I(\alpha)K(\alpha)\,d\alpha\gg P^{n-2}$.
  **Lemma 10** (p. 94):
  $\Re\int_0^{P^{-3/2}}S(\alpha)K(\alpha)\,d\alpha\gg P^{n-2}$.
- **Section 5, the range $P^{-3/2}<\alpha<P^{-1/2}$** (pp. 95–96). **Lemma
  11** (p. 95): for $P^{-2}<\alpha<1$,
  $|S(\alpha)|\ll\alpha^{-n/2}(\log P)^{n/2}+P^{n/2}(\log P)^{n/2}+\alpha^{n/2}P^n$,
  proved without (5). **Lemma 12** (p. 96):
  $\int_{P^{-3/2}}^{P^{-1/2}}|S(\alpha)K(\alpha)|\,d\alpha\ll P^{n-2-1/4}$.
- **Section 6, completion of the proof of Theorem 1** (p. 96). The first
  range contributes $\gg P^{n-2}$ to the integral in (22), the second
  $\ll P^{n-2-1/4}$, the third $\ll P^{n-2-1/18}(\log P)^n$ and the fourth
  $\ll P^{3n/4}$, which contradicts (22).
- **Section 7, proof of Theorem 2** (pp. 96–101). Sections 4 and 5 stand, and
  the third range is treated again without $n\ge185$. The least solutions of
  the inequalities of Lemma 2 for the first $r$ columns, for the last $n-r$
  columns and for all the columns give numbers $Z_1$, $Z_2$ and
  $W_1\le\cdots\le W_5$, the last five from linearly independent solutions,
  with $W_\nu=\infty$ where there is none (displays (55)–(63)). **Lemma 13**
  (p. 98): if $W\ge1$, and $W\le W_5$ when $W_5$ exists, the number of
  solutions of (61) with $|w_k|<W$ is $\ll W^4$. **Lemma 14** (p. 99):
  $|S(\alpha)|\ll(\min(W_5,P))^{-(n-4)/2}P^n(\log P)^{n/2}$ (display (66)).
  **Lemma 15** (p. 99): if $Z_1\le P$, $Z_2\le P$ and $W_5$ exists with
  $W_5\le P$, then $\alpha^3(Z_1+Z_2+W_5)^9\gg P$ (display (68)); its proof
  builds a form in 5 variables from five independent solutions and proceeds
  "As in the proof of Lemma 5" (p. 100). **Lemma 16** (p. 101):
  $|S(\alpha)|\ll P^{n-2-1/18}\alpha^{37/6}(\log P)^{n/2}$ for
  $P^{-1/2}<\alpha<P^{1/4}$ (display (69)), after which the proof ends as for
  Theorem 1.

**Results.**

- [[davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem|Meyer's theorem]]
  (p. 81, first paragraph of the Introduction; applied on p. 90, in the proof
  of Lemma 5): an indefinite quadratic form with rational coefficients in 5
  or more variables has a zero in integers not all 0. Reported as Meyer's,
  not proved here.

Without a result page: Theorems 1 and 2 and Lemmas 1–16. The corpus uses
none of them.

How the corpus states it.
[[../wiki/theory/g1_tower/L3596_positive_gram_interval_image/_index|L3596]]
assumes "the published Meyer theorem for indefinite rational quadratic forms
in at least five variables" as its one outside premise, and its
[[../wiki/theory/g1_tower/L3596_positive_gram_interval_image/_proof|proof]]
applies it to a rational form in $d\ge5$ variables that it has shown to be
non-singular of signature $(d-1,1)$, to get a nonzero rational zero. Against
the print: the hypotheses are the print's (indefinite, rational coefficients,
5 or more variables); the print's conclusion is a zero in integers not all 0,
which for a homogeneous form is the same as a nonzero rational zero; and the
print reports the theorem as Meyer's, with a year and no reference, and does
not prove it. The result page gives the comparison clause by clause. The
research pages
[[../wiki/research/spine_potential/g1_tower_kill_l527/positive_source/quadratic_image|quadratic_image]],
[[../wiki/research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive_source]]
and
[[../wiki/research/spine_potential/g1_tower_kill_l527/positive_source/moments|moments]]
use the premise through L3596, and
[[../wiki/theory/g1_tower/L3594_reciprocal_first_face_budget/_index|L3594]]
and
[[../wiki/theory/g1_tower/L3595_positive_zero_center_cost/_index|L3595]]
name it as external in their verification notes. None of them imports a
bound for the size of the zero; the paper's bound is Cassels's, quoted as
Lemma 4 for forms in 5 variables.

**Read status: claims checked** for Meyer's theorem as the paper reports it:
the first paragraph of the Introduction (p. 81) and the paragraph of the
proof of Lemma 5 that applies the theorem (p. 90) were read clause by clause
on the page images. The rest of the paper, pp. 81–101, was read once on the
page images for the digest above. The arguments were read for structure and
no proof is verified. The paper contains no proof of Meyer's theorem and no
reference for it; Meyer's own paper has no card here and was not read.
Nothing here is independently reviewed.

## Extracted result

- [[davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem|Meyer's theorem, as reported on p. 81]].
