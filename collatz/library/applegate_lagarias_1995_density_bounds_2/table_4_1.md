---
name: library/applegate_lagarias_1995_density_bounds_2/table_4_1
desc: |
  Table 4.1 of Applegate–Lagarias II: printed numerical values for k=2 through
  9, their no-truncation program, and limits on the historical attribution.
tags: []
sources: []
created: 2026-09-11T03:21:26Z
updated: 2026-09-11T08:04:36Z
---

# library/applegate_lagarias_1995_density_bounds_2/table_4_1

***

David Applegate and Jeffrey C. Lagarias, *Density bounds for the 3x+1 problem.
II. Krasikov inequalities*, *Mathematics of Computation* **64**, no. 209
(January 1995), 427–438. The table and its defining program are on printed
p. 436, PDF page 10 (zero-based index 9), in the
[[library/applegate_lagarias_1995_density_bounds_2/_index|held journal source]].

**Read status: claims checked for the table and the explicitly recorded
statement clauses below.** This is an author transcription and comparison with
page images. The decimal entries are published numerical approximations;
neither source proofs nor numerical feasibility certificates have been verified.

## Printed entries

The column labels and all digits below are those printed in Table 4.1.
In the paragraph after its displayed program, the source calls the tabulated
quantities approximations $\widehat\lambda^*(L_k^{\mathrm{NT}})$ to the optimized
values $\lambda^*(L_k^{\mathrm{NT}})$, for $2\le k\le9$. The stars in the table's
column headings do not make the printed decimal strings exact optima.

| $k$ | Printed $\lambda_k^*$ | Printed $\gamma_k^*$ |
| --- | --- | --- |
| 2 | 1.353400 | 0.436589 |
| 3 | 1.527595 | 0.611262 |
| 4 | 1.612286 | 0.689108 |
| 5 | 1.662760 | 0.733580 |
| 6 | 1.694451 | 0.760818 |
| 7 | 1.720191 | 0.782569 |
| 8 | 1.744963 | 0.803196 |
| 9 | 1.761532 | 0.816831 |

The source's exponent convention is $\gamma=\log_2\lambda$, equation (3.1),
p. 432 (PDF page 6, index 5). These printed exponent entries have not been
recomputed from the rounded $\lambda$ column or replaced by inferred exact values.
There is no $k=1$ row in Table 4.1.

## Level and coefficient conventions

Here $k$ is the level of the Krasikov inequalities $\mathcal I_k$, with
congruences modulo $3^k$, not the number of iterates used to define the counting
function below. Proposition 2.1 introduces the inequalities for $k\ge2$ and
sets $\alpha=\log_2 3$ (p. 429, PDF page 3, index 2). Equation (2.7) on that
page defines

$$
[3^j]:=\{n\pmod{3^j}:n\equiv2\pmod3\}.
$$

The source writes this definition with $k$; $j$ here denotes any coefficient
level. Thus $[3^j]$ is a set of residue classes, not an interval of integers.
Superscripts of $c_j^n$ are class labels modulo $3^j$.

For a fixed parameter $\lambda>1$, the source's no-truncation program
$(L_k^{\mathrm{NT}})$ on p. 436 maximizes $c_1^2$ over coefficient variables
$c_j^n$ at levels $1\le j\le k$, subject to

$$
\begin{aligned}
c_k^m&\le c_k^{4m}\lambda^{-2}
       +c_{k-1}^{(4m-2)/3}\lambda^{\alpha-2}
       &&(m\equiv2\pmod9),\\
c_k^m&\le c_k^{4m}\lambda^{-2}
       &&(m\equiv5\pmod9),\\
c_k^m&\le c_k^{4m}\lambda^{-2}
       +c_{k-1}^{(2m-1)/3}\lambda^{\alpha-1}
       &&(m\equiv8\pmod9),\\
c_j^n&\le c_{j+1}^{n+\ell 3^j}
       &&(n\in[3^j],\ \ell=0,1,2,\ 1\le j\le k-1),\\
c_j^n&\ge0
       &&(n\in[3^j],\ 1\le j\le k),\\
c_1^2&\le1.
\end{aligned}
$$

The first three lines range over $m\in[3^k]$, separated by their residues
modulo 9. The source then maximizes $\lambda$ for which this program has a
feasible solution with $c_1^2=1$; Table 4.1 reports approximations to those
resulting quantities. No solution of the program is supplied or checked here.

**Notation normalization.** The nonnegativity line in the printed
$(L_k^{\mathrm{NT}})$ uses $c_n^j\ge0$, whereas its other lines use $c_j^n$.
The display above uses $c_j^n\ge0$ consistently with equation (2.9c), p. 430
(PDF page 4, index 3). The parameter convention $\lambda>1$ also comes from
the sentence introducing (2.9). These are explicit notation conventions for
reading the program, not a silently corrected quotation or a feasibility audit.

## Counting function and the separate lower-bound theorem

Equations (1.1)–(1.2), p. 427 (PDF page 1, index 0), use the map
$T:\mathbb Z\to\mathbb Z$ given by

$$
T(n)=
\begin{cases}
(3n+1)/2,&n\equiv1\pmod2,\\
n/2,&n\equiv0\pmod2,
\end{cases}
\qquad
\pi_a(x)=\#\{n\in\mathbb Z:|n|\le x,\ T^{(r)}(n)=a
\text{ for some integer }r\ge0\}.
$$

The symbol $r$ replaces the source's iterate index $k$ to distinguish it from
the table's congruence level. The target $a$ is an integer, and the paper
restricts the lower-bound question to $a\not\equiv0\pmod3$. The count includes
integer starting values of either sign; it is not defined here as a count only
of positive starting values. The bound form (1.3) is
$\pi_a(x)\ge x^\gamma$ for $x\ge x_0(a)$, with $\gamma>0$.

**Theorem 1.1**, p. 428 (PDF page 2, index 1), states that for each
$a\not\equiv0\pmod3$ there is a positive constant $c_a$ such that

$$
\pi_a(x)\ge c_a x^{.81}\qquad\text{for all }x\ge a.\tag{1.4}
$$

The condition $x\ge a$ is transcribed as printed. The theorem line does not
separately restate a domain for $x$; this transcription makes no additional
claim about negative $x$ and does not extract an effective constant or threshold.
The abstract on p. 427 separately states $\pi_a(x)\ge x^{.81}$ for sufficiently
large $x$. These two printed formulations are recorded separately, without
identifying Table 4.1's last exponent with either theorem conclusion.

The paragraph following Theorem 1.1 describes its proof as a linear program
together with an explicit nonzero feasible solution, says the proof is too long
to write conveniently, and points to §3 for how the program is obtained. That
is the source's proof pointer; it is not a proof or certificate checked here.

## Numerical standing and consumer attribution

Table 4.1 supplies printed numerical approximations. Its caption is retained
verbatim, but this extraction does not establish a bound
$\pi_a(x)\ge c_a x^{\gamma_k^*}$ at each printed exponent. In particular,
Theorem 1.1's `.81` conclusion is not a certificate for `.816831` or the other
Table 4.1 digits.

The surrounding text on p. 436 also describes a proposed upper-bound role for
the optimized quantities and explicitly says that role has not been proved.
No such conjectural extremal role is imported here as a theorem. Equation
(2.11), p. 432, describes a $10^{-6}$ bracket for the earlier
$\lambda^*(\mathcal L_0)$ computation. This page does not transfer that error
statement to $(L_k^{\mathrm{NT}})$ or infer a rounding guarantee for its
$\gamma$ entries.

The historical-table excerpt in
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149 attributes the values through level 9 to Applegate–Lagarias via a later table]].
Four of its numerical values differ from this primary table:

| $k$ | Table 4.1, printed 1995 | L149's attributed value |
| --- | --- | --- |
| 2 | 0.436589 | 0.4365880 |
| 5 | 0.733580 | 0.7335790 |
| 7 | 0.782569 | 0.7825670 |
| 9 | 0.816831 | 0.8168300 |

The entries at $k=3,4,6,8$ agree numerically after trailing zeros are ignored.
Thus the primary prints the earlier-level rows, but it does not establish the
provenance of every digit in the consumer's version. The cause of the four
differences remains unresolved. No later-source result, LP replay, or assumed
rounding correction has been used to fill that gap. A consumer link to this
page supports the qualified historical attribution, not an independently
certified ladder or a new bound beyond the stated source theorem.

## Reading coverage and limits

The retained clauses were compared with images at these source locations:

| Printed page | PDF page (one-based; zero-based index) | Retained coverage |
| --- | --- | --- |
| 427 | 1; 0 | Journal identity; abstract's bound; (1.1)–(1.3); target and parameter conventions. |
| 428 | 2; 1 | Theorem 1.1 and its following proof-location paragraph. |
| 429 | 3; 2 | Proposition 2.1's $k$ and $\alpha$ conventions; (2.7) and definition of $\mathcal I_k$. |
| 430 | 4; 3 | Parameter convention before (2.9) and coefficient-index convention in (2.9c). |
| 432 | 6; 5 | (2.11)'s identified scope and (3.1)'s exponent convention. |
| 436 | 10; 9 | Table 4.1, $(L_k^{\mathrm{NT}})$, and the following approximation and unproved-extremal-role paragraphs. |

Statement/definition portions of pp. 431 and 435 were also inspected for
context, so the total content-page footprint is eight journal pages:
427–432 and 435–436. This is not whole-page or whole-paper coverage. The
auxiliary definitions (2.1)–(2.2) and Theorem 2.1 were inspected for context;
no complete extraction of that auxiliary theorem or its dependencies is offered.
Source proofs, tabulated LP solutions, certificate feasibility, effective
constants, and claims beyond the specified clauses remain unverified.
No external erratum or alternate-edition check is recorded.

The original author record discloses incidental display of footnote, proof and
LP-solution regions outside the selected extraction regions, including full
images of PDF pages 2 and 6 and an initial broad crop of page 3. Locator output
also displayed proof-start fragments on printed page 430. Later narrow crops
do not erase those displays. The author reports no assessment or use of that
content; it supplies no retained support here. No clean author reading-boundary
claim or independent verification follows from this disclosure.

## Retained source-statement review

The [[library/applegate_lagarias_1995_density_bounds_2/evidence/verify/table_4_1/_index|retained review]]
reports a scoped source-statement PASS for the exact source pages at
`c96542d63dfb3cbf34639cbdc60a78319f115da7`. It supplies no source-proof,
numerical-certificate, application or claim-tier warrant.

The report treats caption retention at the combined two-page-record level:
the title is in the digest, not in the extraction's own table display. That
local omission and the reviewed notation, domain and approximation limits
remain unchanged. This filing notice postdates the reviewed pin; it adds no
new mathematical or historical verification.
