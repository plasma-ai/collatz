---
name: library/palojarvi_seppala_2022_padic_linear_form/lemmas_4_2_5_1
desc: |
  Lemmas 4.2 and 5.1: Padé coefficients, denominator normalization,
  and the printed determinant formula, with unresolved normalization
  and boundary conventions kept explicit.
tags: []
sources: []
created: 2026-09-11T03:21:30Z
updated: 2026-09-11T09:58:25Z
---

# library/palojarvi_seppala_2022_padic_linear_form/lemmas_4_2_5_1

***

**Source.** Neea Palojärvi and Louna Seppälä, *A p-adic lower bound for
a linear form in logarithms*, arXiv:2107.00971v2, 18 May 2022;
[[library/palojarvi_seppala_2022_padic_linear_form/_index|source identity and reading coverage]].
The statements are on printed pages 7–8 and 9, respectively, in the
[held PDF](palojarvi_seppala_2022_padic_linear_form.pdf).
These are also one-based PDF pages; their zero-based indices are 6–7 and 8.
Both labels are printed in this version. Lemma 4.2 constructs the coefficients;
the displayed determinant is in Lemma 5.1.

**Read status: claims checked**, limited to the formulas and parameter clauses
below; the rest of the paper is unread. The formulas and parameter clauses
below were read clause by clause on page images and compared with this
transcription. The normalization correspondence and the boundary convention
identified below remain unresolved. This is not a blanket claims-checked
record for an application, a proof verification, or an independent
assessment. The paper's main lower bound is not extracted here.

## Parameters and coefficient definitions

The opening of Section 2, printed page 2 (PDF index 1), fixes a prime
\(p\), takes \(\alpha_1,\ldots,\alpha_m\in\mathbb Q\), and uses boldface
\(\mathbf{log}\) for the \(p\)-adic logarithm. Its convention is

\[
\mathbf{log}(1+t)=\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}t^{n+1},
\qquad |t|_p<1.
\]

Non-bold logarithms are real natural logarithms. The paper sets
\(M=\max_{1\le i\le m}|\alpha_i|\) and
\(\alpha=\max_{1\le i\le m}|\alpha_i|_p\). The opening of page 3
(PDF index 2) states the standing assumption \(\alpha<1\), says
\(M\ne1\), and chooses an integer \(Q>0\) such that
\(Q\alpha_i\in\mathbb Z\) for every \(i=1,\ldots,m\).
These are the paper's ambient conventions, not hypotheses checked for
the consumer's parameter family. Its integer linear-form coefficients
\(\lambda_0,\ldots,\lambda_m\), introduced on page 2, do not occur in
the two displayed constructions below.

At the start of Section 4, page 7 (PDF index 6), let
\(m,k\in\mathbb Z_{\ge1}\). For \(i=0,\ldots,mk\) the paper defines

\[
\sigma_i=\sigma_i(k,\overline\alpha)
:=(-1)^i\sum_{i_1+\cdots+i_m=i}
\binom{k}{i_1}\cdots\binom{k}{i_m}
\alpha_1^{k-i_1}\cdots\alpha_m^{k-i_m}.
\]

Here \(\overline\alpha\) denotes the parameter tuple. The printed summation
subscript gives the sum condition without separately writing the bounds on
each \(i_j\). The finite binomial-sum reading uses \(0\le i_j\le k\);
that explicit range is a notation clarification here, not an additional
printed clause. The following Lemma 4.1 estimate is not imported as a result.

## Lemma 4.2

For \(m,k\in\mathbb Z_{\ge1}\) and \(\mu\in\{0,1,\ldots,m\}\), set

\[
A_{k,\mu,0}(z)
:=(-1)^{mk}\sum_{i=0}^{mk}
\binom{i+k+\mu}{k}\sigma_i(k,\overline\alpha)z^{mk-i}.
\]

For each \(j=1,\ldots,m\), the lemma gives polynomials
\(A_{k,\mu,j}(z)\) and remainders \(R_{k,\mu,j}(z)\) by the following
formulas on page 8 (PDF index 7):

\[
A_{k,\mu,j}(z)
:=\sum_{N=0}^{mk+\mu-1}
\sum_{i=mk-\min\{N,mk\}}^{mk}
(-1)^{mk}\binom{i+k+\mu}{k}
\frac{\sigma_i(k,\overline\alpha)\alpha_j^{N-mk+i}}
{N-mk+i+1}\,z^N.
\tag{14}
\]

\[
R_{k,\mu,j}(z)
:=\sum_{N=mk+k+\mu}^{\infty}\sum_{i=0}^{mk}
(-1)^{mk}\binom{i+k+\mu}{k}
\frac{\sigma_i(k,\overline\alpha)\alpha_j^{N-mk+i}}
{N-mk+i+1}\,z^N.
\tag{15}
\]

It asserts

\[
A_{k,\mu,0}(z)\frac{\mathbf{log}(1-\alpha_jz)}{-\alpha_jz}
-A_{k,\mu,j}(z)=R_{k,\mu,j}(z),
\tag{16}
\]

with the printed degree and order clauses

\[
\begin{cases}
\deg A_{k,\mu,0}(z)=mk,\\
\deg A_{k,\mu,j}(z)\le mk+\mu-1,\\
\operatorname{ord}_{t=0}R_{k,\mu,j}(z)\ge mk+k+\mu.
\end{cases}
\tag{17}
\]

The last line prints \(t=0\) although the remainder's displayed variable is
\(z\); it is retained as printed. The local statement does not supply a
separate domain for \(z\), or an explicit convention for the quotient in
(16) when \(\alpha_jz=0\). It does not separately state that the
\(\alpha_j\) are distinct or nonzero. This record neither fills those
boundary conventions nor promotes the degree clause to a checked assertion
at every degenerate parameter choice. The \(\mu=0\) endpoint is expressly
included by the printed range.

**Proof pointer.** The proof marker follows (17) on page 8; only its label
was inspected. The proof was not read or verified.

## Definitions between Lemmas 4.2 and 5.1

Page 9 (PDF index 8) introduces the denominator-clearing factor in the
definitions

\[
B_{k,\mu,0}(t):=d_{mk+\mu}A_{k,\mu,0}(-t),
\tag{18}
\]

\[
B_{k,\mu,j}(t):=d_{mk+\mu}\alpha_jtA_{k,\mu,j}(-t),
\qquad j=1,\ldots,m,
\tag{19}
\]

\[
S_{k,\mu,j}(t):=d_{mk+\mu}\alpha_jtR_{k,\mu,j}(-t).
\tag{20}
\]

The meaning of that factor is explicitly printed in the sentence on page 13
(PDF index 12):

\[
d_{mk+\mu}=\operatorname{lcm}(1,2,\ldots,mk+\mu).
\]

The unnumbered identity following (20) is

\[
B_{k,\mu,0}(t)\mathbf{log}(1+\alpha_jt)
-B_{k,\mu,j}(t)=S_{k,\mu,j}(t).
\]

The prose before (18) describes multiplication by \(d_{mk+\mu}\) as
ensuring integer coefficients for the numerator polynomials. That wording
must be read alongside the rational \(\alpha_i\) and denominator parameter
\(Q\) above. This extraction records the specified scaling; it does not
certify that evaluating these polynomials at arbitrary rational parameters
produces integers. A complete integrality claim needs its parameter and
evaluation conventions stated separately.

## Lemma 5.1

On page 9 (PDF index 8), with the \(B\)'s named in (18)–(19), the lemma
defines the \((m+1)\)-by-\((m+1)\) determinant

\[
\Delta(t):=
\begin{vmatrix}
B_{k,0,0}(t)&B_{k,0,1}(t)&\cdots&B_{k,0,m}(t)\\
B_{k,1,0}(t)&B_{k,1,1}(t)&\cdots&B_{k,1,m}(t)\\
\vdots&\vdots&\ddots&\vdots\\
B_{k,m,0}(t)&B_{k,m,1}(t)&\cdots&B_{k,m,m}(t)
\end{vmatrix}.
\]

Thus rows are indexed by \(\mu=0,\ldots,m\) and columns by
\(j=0,\ldots,m\). Its printed conclusion is

\[
\Delta(t)=\pm\frac{(k!)^m}{(mk+m)!}
\left(
t^{m(m+1)/2}\alpha_1\alpha_2\cdots\alpha_m
\prod_{1\le i<j\le m}(\alpha_i-\alpha_j)
\right)^{2k+1}.
\]

The sign is printed as \(\pm\); no sign choice is added here. The local
statement does not repeat the parameter domains, so this transcription retains
the preceding definitions and ambient conventions. In particular, the printed
formula is recorded without deleting the \(d_{mk+\mu}\) factors from the
definitions of \(B\), or inserting new factors into the conclusion.

**Attribution pointer.** The heading cites the paper's reference
“[16, Proposition, p. 290]”; the introductory sentence names Rhin and Toffin.
That referenced text was not inspected. No proof of Lemma 5.1 is verified here.

## Consumer notation and remaining correspondence

The
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved-corner route borrows this coefficient machinery for its recorded determinant probe]].
Its normalization paragraph describes a rational matrix before clearing
denominators and a second matrix after row scaling. Its numerical determinant
identities are the consumer's record, not results checked by this extraction.

To identify the notation without evaluating a determinant, define a precursor
row by omitting the factor \(d_{mk+\mu}\) from (18)–(19):

\[
C_{k,\mu}(t):=
\bigl(A_{k,\mu,0}(-t),\,
\alpha_1tA_{k,\mu,1}(-t),\ldots,
\alpha_mtA_{k,\mu,m}(-t)\bigr).
\]

The symbol \(C\) is introduced here, not printed in the paper. For
\((m,k,t)=(2,1,1)\), these rows have the form

\[
\bigl(A_{1,\mu,0}(-1),\,
\alpha_1A_{1,\mu,1}(-1),\,
\alpha_2A_{1,\mu,2}(-1)\bigr),
\qquad \mu=0,1,2.
\]

Equations (18)–(19) specify the corresponding \(B\)-rows by multiplying
these rows by \(d_2,d_3,d_4\), respectively. This only translates the
definitions. The consumer's exact entries have not been compared with these
rows, and no value of either determinant is computed here.

The remaining source-use question is how the consumer's rational precursor
description relates to the paper's printed determinant formula. The lemma names \(B\), whereas
the consumer calls its initial matrix rational before denominator clearing.
The displayed closed form and the factors in (18)–(19) are retained together
for source-fidelity clarification; this page does not silently reassign the
formula to \(C\) or propose a corrected theorem. Establishing the consumer's
exact matrix correspondence, any integrality assertion, or a wider
nonvanishing application requires work beyond this partial source record.

## Coverage

The inspected statement/definition regions are on printed/PDF pages 2, 3,
7, 8, 9 and 13 (zero-based indices 1, 2, 6, 7, 8 and 12). Page 1 supplies
the title and version. On page 3 only the opening parameter paragraph is
used; on page 13 only the least-common-multiple definition is used. The
source's main lower bound, lemma proofs, referenced proposition, later
estimates, and other editions or errata remain outside the extracted coverage.
The source statement transcription does not establish the consumer's
numerical identities, probe verdict, or an application to Collatz.
