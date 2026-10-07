---
name: mignotte_voutier_2022_three_logs_kit/three_log_bound_statement_account
desc: |
  Mignotte–Voutier Theorem 2.1: literal source statement, printed
  conventions and notation, and unresolved definition boundaries.
tags: []
sources: []
created: 2026-09-13T00:00:00Z
updated: 2026-10-07T05:52:15Z
---

# mignotte_voutier_2022_three_logs_kit/three_log_bound_statement_account

***

Maurice Mignotte and Paul Voutier, with an appendix by Michel Laurent,
*A kit for linear forms in three logarithms*,
[arXiv:2205.08899v3](https://arxiv.org/abs/2205.08899v3), version date
29 September 2023, paper date October 2, 2023. The
[[mignotte_voutier_2022_three_logs_kit/_index|source card records the held edition and the limits of its corpus hooks]].
The canonical [held PDF](mignotte_voutier_2022_three_logs_kit.pdf) has 44 file
pages; its fingerprint is on the source card. The directory's `2022` does not
identify the date of this held edition.

Theorem 2.1 is in section 2.3, file/printed page 5. Its incorporated
conventions are in section 2.1, file/printed pages 3–4, and notation in
section 2.2, file/printed pages 4–5. File and printed page numbers agree
throughout the selected pages 1–5. Display numbers below are the source's
numbers. The theorem and footnote blocks are literal transcriptions with
mathematical typesetting and line breaks adapted; the surrounding account
labels definitions, stated relations, and unresolved terms separately.

Read status: **claims checked**, limited to the literal Theorem 2.1 clauses,
its incorporated section 2.1 conventions and section 2.2 notation, and the
wording of footnote 1, compared clause by clause to the held page images.
The missing definitions in the convention map remain unresolved. Sections
1.2–1.3 were read and compared as source process/advice, and section 1.6 only
for the stated locators. This status does not certify their proofs or uses.

This is an author-recorded source account, not an independent fidelity
examination or source-proof verification. In particular, the theorem's
lower-bound branch is an alternative in a disjunction. The statement is not
an unconditional lower bound on every three-log form. No constants or
parameters have been evaluated, chosen, or specialized here.

## Conventions incorporated by the theorem

Section 2.1, file/printed page 3, considers three distinct non-zero algebraic
numbers $\alpha_1,\alpha_2,\alpha_3$, positive rational integers
$b_1,b_2,b_3$ with $\gcd(b_1,b_2,b_3)=1$, and the linear form

$$
\Lambda=b_1\log\alpha_1+b_2\log\alpha_2-b_3\log\alpha_3\ne0.
\tag{2.1}
$$

The source restricts its study to the following two cases. The case names
and hypotheses are source conventions, not a choice made for a corpus form.

- **The real case:** $\alpha_1,\alpha_2,\alpha_3$ are real numbers greater
  than $1$, and their logarithms are all real and positive. The source assumes
  that $\alpha_1,\alpha_2,\alpha_3$ are multiplicatively independent over
  $\mathbb Q$.
- **The imaginary case:** $\alpha_1,\alpha_2,\alpha_3$ are complex numbers
  $\ne1$ of modulus one; their logarithms are arbitrary determinations of
  the logarithm. The source assumes that at least two of the $\alpha$'s are
  multiplicatively independent over $\mathbb Q$, and the third, if not
  multiplicatively independent of the other two, is a root of unity. This
  sentence continues onto file/printed page 4.

Section 2.1 also states that the real-case logarithms are
$\mathbb Q$-linearly independent. In the imaginary case it states that every
logarithm determination is purely imaginary, and refers to Lemma 3.16 for
its assertion that the logarithms are again $\mathbb Q$-linearly independent.
These are recorded source assertions; Lemma 3.16 and the asserted
consequences have not been checked here. The selected text does not give
formal definitions of either kind of independence.

On file/printed page 4, section 2.1 states the relation

$$
|\Lambda|\ge\max\{|\operatorname{Re}(\Lambda)|,
                         |\operatorname{Im}(\Lambda)|\}.
$$

It then says that, after possibly rearranging the terms and possibly
replacing some logarithms by their negatives in the imaginary case, one
may assume

$$
b_3|\log\alpha_3|
 =b_1|\log\alpha_1|+b_2|\log\alpha_2|\pm|\Lambda|.
$$

The source notes the resulting asymmetry between the roles of $b_1,b_2,b_3$.
These relations and the permitted rearrangement are transcribed as stated,
without deriving them or performing a rearrangement for an application.

## Explicit notation in section 2.2

The following definitions and relations are printed on file/printed page 4
unless a continuation onto page 5 is specified. Ancillary notation is
included to make the source's section 2.2 references identifiable; no
interpolation determinant is evaluated or used as a proof here.

$\mathbb N$ denotes the set of non-negative rational integers.
$K,L,R,S,T$ are positive rational integers with $K\ge3$ and $L\ge5$.
The source puts

$$
N=K(K+1)L/2
\qquad\text{and assumes}\qquad RST\ge N.
$$

An index $i$ runs from $1$ to $N$ so that $(k_i,m_i,\ell_i)$ runs through
all triples of integers with

$$
k_i\ge0,\qquad m_i\ge0,\qquad k_i+m_i\le K-1,
\qquad 0\le\ell_i\le L-1.
$$

The source states that each $0\le k_i\le K-1$ occurs $(K-k_i)L$ times,
each $m_i$ occurs $(K-m_i)L$ times, and each number $0,\ldots,L-1$
occurs $K(K+1)/2$ times as an $\ell_i$. These occurrence relations are
source text, not counts independently derived here.

The source puts

$$
g=\frac14-\frac{N}{12RST},\qquad
G_1=\frac{NLR}{2}g,\qquad
G_2=\frac{NLS}{2}g,\qquad
G_3=\frac{NLT}{2}g.
\tag{2.2}
$$

With $d_1=\gcd(b_1,b_3)$ and $d_2=\gcd(b_2,b_3)$, it puts

$$
\begin{gathered}
b_1=d_1b_1',\qquad b_2=d_2b_2'',\qquad
b_3=d_1b_3'=d_2b_3'',\\
\beta_1=b_1/b_3=b_1'/b_3',\qquad
\beta_2=b_2/b_3=b_2''/b_3''.
\end{gathered}
\tag{2.3}
$$

It defines

$$
\lambda_i=\ell_i-\frac{L-1}{2},\qquad
\eta_0=\frac{R-1}{2}+\beta_1\frac{T-1}{2},\qquad
\zeta_0=\frac{S-1}{2}+\beta_2\frac{T-1}{2},
\tag{2.4}
$$

and

$$
b=(b_3'\eta_0)(b_3''\zeta_0)
  \left(\prod_{k=1}^{K-1}(k!)^{K-k}\right)^{-\frac{12}{K(K-1)(K+1)}}.
\tag{2.5}
$$

The lowercase $b$ in (2.5) is the symbol used in $\log b$ in (2.8).
This is an explanatory identification of the printed symbols, not a
replacement of $b$ by a coefficient bound.

The interpolation determinant is defined by

$$
\Delta=\det\left(
 \binom{r_jb_3'+t_jb_1'}{k_i}
 \binom{s_jb_3''+t_jb_2''}{m_i}
 \alpha_1^{\ell_i r_j}\alpha_2^{\ell_i s_j}\alpha_3^{\ell_i t_j}
\right).
\tag{2.6}
$$

The continuation on file/printed page 5 specifies $1\le i,j\le N$ and
non-negative integers $r_j,s_j,t_j$ less than $R,S,T$, respectively, such
that $(r_j,s_j,t_j)$ runs over $N$ distinct triples. With these indices,
the source defines

$$
M_1=\frac{L-1}{2}\sum_{j=1}^{N}r_j,\qquad
M_2=\frac{L-1}{2}\sum_{j=1}^{N}s_j,\qquad
M_3=\frac{L-1}{2}\sum_{j=1}^{N}t_j.
$$

Finally, section 2.2 on page 5 states that, here and throughout, by
$\alpha^\beta$ it means $\exp(\beta\log\alpha)$ for any complex numbers
$\alpha,\beta$ with $\alpha\ne0$ and some determination of the logarithm.
No additional principal-branch convention is imposed in this account.

## Theorem 2.1 — literal statement

Section 2.3, file/printed page 5, introduces the main result with the above
conventions and notation. The following is the theorem's statement; its
reference to “this section” is to the source's section 2.

**Theorem 2.1.** Let $\alpha_1$, $\alpha_2$ and $\alpha_3$ be three distinct
non-zero algebraic numbers which, along with their logarithms, satisfy one
of the two conditions at the start of this section. Also let $b_1$, $b_2$,
$b_3$ and $\Lambda$ be as there. Assume that

$$
0<|\Lambda|<2\pi/w,
$$

where $w$ is the maximal order of a root of unity belonging to the number
field $\mathbb Q(\alpha_1,\alpha_2,\alpha_3)$ [source footnote 1 below].
Let $R_1$, $R_2$, $R_3$, $S_1$, $S_2$, $S_3$, $T_1$, $T_2$, $T_3$ be
positive rational integers with

$$
R>R_1+R_2+R_3,\qquad S>S_1+S_2+S_3
\qquad\text{and}\qquad T>T_1+T_2+T_3.
\tag{2.7}
$$

Let $\rho\ge2$ be a real number. Suppose that

$$
\left(\frac{KL}{2}+\frac{L}{2}-0.37K-2\right)\log\rho
\ge (\mathcal D+1)\log N+gL(a_1R+a_2S+a_3T)
   +\frac{2\mathcal D(K-1)\log b}{3}.
\tag{2.8}
$$

where

$$
a_i\ge\rho|\log\alpha_i|-\log|\alpha_i|+2\mathcal D\mathrm h(\alpha_i)
\qquad\text{for }i=1,\ 2,\ 3.
$$

Put $\mathcal V=\sqrt{(R_1+1)(S_1+1)(T_1+1)}$.
If, for some positive real number $\chi$,

$$
(R_1+1)(S_1+1)(T_1+1)
>K\max\{R_1+S_1+1,S_1+T_1+1,R_1+T_1+1,\chi\mathcal V\},
\tag{2.9}
$$

$$
\operatorname{Card}\{\alpha_1^r\alpha_2^s\alpha_3^t:
 0\le r\le R_1,\ 0\le s\le S_1,\ 0\le t\le T_1\}>L,
\tag{2.10}
$$

$$
\operatorname{Card}\{\alpha_1^r\alpha_2^s\alpha_3^t:
 0\le r\le R_2,\ 0\le s\le S_2,\ 0\le t\le T_2\}>2KL,
\tag{2.11}
$$

$$
(R_2+1)(S_2+1)(T_2+1)>K^2\qquad\text{and}
\tag{2.12}
$$

$$
(R_3+1)(S_3+1)(T_3+1)>3K^2L
\tag{2.13}
$$

all hold, then either

$$
\Lambda':=|\Lambda|\cdot
 \frac{LT e^{LT|\Lambda|/(2b_3)}}{2|b_3|}>\rho^{-KL}
$$

or at least one of the following conditions (2.14) or (2.15) holds:

$$
|b_1|\le\max\{R_1,R_2\}\quad\text{and}\quad
|b_2|\le\max\{S_1,S_2\}\quad\text{and}\quad
|b_3|\le\max\{T_1,T_2\},
\tag{2.14}
$$

(2.15) there exist $u_1,u_2,u_3\in\mathbb Z$ such that
$u_1b_1+u_2b_2+u_3b_3=0$, with $\gcd(u_1,u_2,u_3)=1$,

$$
\begin{gathered}
|u_1|\le\frac{(S_1+1)(T_1+1)}{\mathcal M-\max\{S_1,T_1\}},\qquad
|u_2|\le\frac{(R_1+1)(T_1+1)}{\mathcal M-\max\{R_1,T_1\}}
\qquad\text{and}\\
|u_3|\le\frac{(R_1+1)(S_1+1)}{\mathcal M-\max\{R_1,S_1\}},
\end{gathered}
$$

where
$\mathcal M=\max\{R_1+S_1+1,S_1+T_1+1,R_1+T_1+1,\chi\mathcal V\}$.

### Source footnote 1

The following is the footnote's wording on file/printed page 5, attributed to
the source without an independent check of any consequence or its reference.
The bracketed reference is the paper's own bibliography label.

> If $D$ is the degree of this number field, then $\varphi(w)\le D$, where
> $\varphi$ is the Euler totient function. Using [27, Theorem 15] and some
> calculation for small $w$, we see that $\varphi(w)\ge(w/2)^{0.63}$, which
> implies $w<2D^{1.6}$. Hence $0<|\Lambda|<2\pi/w$ is satisfied if
> $0<|\Lambda|\le\pi D^{-1.6}$ and then $\Lambda\notin i\pi\mathbb Q$.
> Obviously, $\Lambda\notin i\pi\mathbb Q$ is also satisfied when $\Lambda$
> is real and non-zero.

The “If $D$ is the degree” and “and then” wording is retained as printed.
No footnote implication is added as a separately established result here.

## Convention and dependency map

This table distinguishes explicit source material from explanatory labels
and missing formal definitions. “Not explicit” refers only to the selected
regions of this edition, not to the rest of the paper or the literature.

| Term or item | What the selected packet supplies | Boundary of this account |
| --- | --- | --- |
| $\alpha_i,b_i,\Lambda$ and the two cases | Section 2.1, pages 3–4, explicitly gives the domains, distinctness, signs, gcd, non-vanishing form, real/imaginary cases, logarithm determinations and independence assumptions recorded above. | The named independence assumptions are preserved; they are not proved or instantiated. |
| Independence and roots of unity | Section 2.1 names multiplicative independence over $\mathbb Q$, $\mathbb Q$-linear independence, and a root of unity. It states relations between these and points to Lemma 3.16. | No formal definition of either kind of independence or of a root of unity is supplied in the selected regions. The lemma is unread; no textbook definition or implication is imported. |
| Logarithms and powers | Section 2.1 specifies real positive logs in the real case and arbitrary determinations in the imaginary case; section 2.2, page 5, defines the meaning of $\alpha^\beta$ using $\exp(\beta\log\alpha)$. | No separate analytic definition or explicit base statement for $\log$ is given in these regions. No extra principal-branch convention is added. |
| $\mathbb N,K,L,R,S,T,N,k_i,m_i,\ell_i$ | Explicit domains and ranges occur in section 2.2, page 4. Its occurrence counts are printed relations. | The counts are transcribed without deriving them. |
| $g,G_i,d_i,b_i',b_i'',\beta_i,\lambda_i,\eta_0,\zeta_0,b$ | Direct definitions and relations in (2.2)–(2.5), page 4. | Calling (2.5) “lowercase $b$” identifies its typography; it does not identify it with a corpus coefficient or compute it. |
| $\Delta,r_j,s_j,t_j,M_1,M_2,M_3$ | (2.6) and its continuation, pages 4–5, specify the determinant, index domains and sums. | These are ancillary notation transcriptions, not a determinant argument. The calligraphic $\mathcal M$ of (2.15) is separately defined there. |
| $w$ | Theorem 2.1 defines it as the maximal order of a root of unity in $\mathbb Q(\alpha_1,\alpha_2,\alpha_3)$. | No maximal order is calculated here. |
| $\mathcal D$, $D$ and the field convention | The theorem prints a calligraphic $\mathcal D$ in (2.8) and in the $a_i$ inequalities. Footnote 1 says “If $D$ is the degree of this number field” in an italic $D$; the referenced field is written $\mathbb Q(\alpha_1,\alpha_2,\alpha_3)$. | There is no separate definition of $\mathcal D$ or $D$ in sections 2.1–2.2 or in the theorem body, and the selected regions do not identify the two symbols with each other. They do not spell out the field construction or a degree normalization. Preserve the footnote's conditional wording; do not silently insert a different or normalized degree. |
| $\mathrm h(\alpha_i)$ | It occurs in the displayed lower requirement on $a_i$, page 5. | No definition of $\mathrm h$, height convention or height normalization is explicit in the selected regions. This is a necessary unresolved convention; no remembered height formula is supplied. |
| $a_i$ | The theorem prints its three inequalities for $i=1,2,3$. | It gives no separate domain or quantifier sentence for $a_i$ there. The account retains the inequalities rather than adding such a sentence as source text. |
| $R_i,S_i,T_i,\rho,\chi,\mathcal V,\Lambda',\mathcal M,u_i$ | Theorem 2.1 gives the nine positive rational integer parameters, real $\rho\ge2$, existential positive real number $\chi$, displayed definitions, and existential integer $u_i$ with the relation, gcd and bounds. | Their order and logical connectors are retained; no parameter is selected and neither exceptional alternative is excluded. |
| $\operatorname{Card}$ and unindexed $r,s,t$ in (2.10)–(2.11) | The displays use $\operatorname{Card}$ and the printed inequality ranges. Section 2.2 separately gives integer domains for the indexed $r_j,s_j,t_j$. | “Cardinality conditions” is an explanatory label. The theorem displays do not separately state a domain for unindexed $r,s,t$; no silent domain insertion is made. |
| Other standard notation | The source uses $\mathbb Q,\mathbb Z,\gcd,\det$, binomial/factorial notation, absolute values, real/imaginary parts, $\exp$ and $\pi$ without a full glossary. Footnote 1 explicitly names $\varphi$ as the Euler totient function. | This page transcribes that notation and does not manufacture a formal foundational glossary. |
| Source-stated relations | Section 2.1's logarithm-independence and rearrangement assertions, section 2.2's counts and displayed relations, and footnote 1's consequences are recorded above. | Reading their wording does not independently establish them. |
| External results used by the kit process | Section 1.2 names a general estimate of Matveev and results of Laurent [19]; footnote 1 names [27, Theorem 15]. | These are source cross-references only. No statement, proof or constants from those references have been read into this account. |

## Source-stated process and use restrictions

Sections 1.2 and 1.3, file/printed page 2, describe how the authors intend the
kit to be used. The following is an explanatory transcription of their
process and advice, not extra hypotheses appended to Theorem 2.1 and not an
application of the kit.

1. Obtain an upper bound for a linear form in logarithms associated with the
   problem.
2. Combine that upper bound with a general estimate of Matveev to obtain an
   upper bound $B_1$ for the maximum of the absolute values of the form's
   coefficients.
3. Supposing the three-log form is non-degenerate, use $B_1$ to obtain a
   second upper bound $B_2$. If $B_2$ is smaller than $B_1$, proceed to step 4.
4. Supposing the three-log form is degenerate, consider it as a form in two
   logarithms and apply Laurent [19] together with $B_1$ to obtain $B_3$.
5. Repeat steps 3 and 4 as often as desired to make the upper bound as small
   as possible.

Between steps 4 and 5, the source states that the quantity has been bounded
above by $\min\{B_1,\max\{B_2,B_3\}\}$. It reports very little further
improvement after three iterations in the authors' experience and points to
section 6's example tables; those examples and tables are not part of this
account. No meaning of “degenerate” or “non-degenerate” is formally defined
in the selected process paragraphs. These words are retained as source
terminology, without identifying them with a particular exceptional
alternative by an unprovided argument.

Section 1.3 says the kit is most suited to the case where at least one of the
algebraic numbers in the linear form is a variable. If all three are fixed
algebraic numbers, it says it is much better first to use Matveev's result
and then a reduction technique such as the LLL algorithm [21] or variants
of Baker–Davenport reduction [3], such as Dujella–Pethő [12]. These are the
source's recommendations. The named results and methods have not been
inspected or applied here.

## Proof pointers, coverage, and prospective use

Section 1.6, file/printed page 3, locates the main result in section 2
(Theorem 2.1), supporting lemmas and the Matveev result in section 3, the
proof of Theorem 2.1 in section 4, and information on parameter choice in
section 5. These are pointers read from section 1.6 only; no destination
section has been followed for a proof, another theorem, or parameter work.

Reading coverage is the page-1 identity and abstract, sections 1.2–1.3 on
page 2, the stated locator portion of section 1.6 and section 2.1 on page 3,
sections 2.1–2.2 on page 4, and section 2.2's completion and the literal
Theorem 2.1 with footnote 1 on page 5. The author's own full-page renderings
also displayed neighboring background, numerical/code and future-work text,
acknowledgments, and method/comparison commentary. Those neighboring regions
were not studied as selected results, proofs, comparisons, or application
strategy. No page 6 or later page was read. The source proof, code and
appendix remain unread, and there is no independent statement-fidelity or
application verdict.

The two inspected citation excerpts from
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch/_index|L580's two-completion-bank lead]]
identify a later three-log constants and cutoff task.
One says no constants have been extracted there; the other begins its
THREE-LOG next step. This account provides the literal source statement and
its convention boundaries for that prospective use. Matching a corpus form,
supplying the unresolved conventions, satisfying the hypotheses, addressing
the alternatives and carrying out the constants/cutoff work remain outside
this account. No consuming argument, claim standing or earlier corpus result
is established by this source reading.
