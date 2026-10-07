---
name: alessandri_berthe_1998_three_distance_theorems/theorem_10
desc: |
  Theorem 10: eventual factor complexity of irrational-rotation codings,
  including boundary-return counts, the connectedness threshold, and the
  unresolved convention match to L346's 2n attribution.
tags: []
sources: []
created: 2026-09-11T03:01:58Z
updated: 2026-10-07T19:57:25Z
---

# alessandri_berthe_1998_three_distance_theorems/theorem_10

***

Pascal Alessandri and Valérie Berthé, *Three distance theorems and
combinatorics on words*, Theorem 10, printed author-copy page 16 (one-based
PDF file page 16; zero-based PDF index 15). The
[[alessandri_berthe_1998_three_distance_theorems/_index|source digest records the held copy and its restricted reading coverage]].
The held PDF is
[the author copy](alessandri_berthe_1998_three_distance_theorems.pdf).

**Read status: claims checked** for the statement of Theorem 10, its coding,
factor-complexity and connectedness-index definitions, its first
rational-independence remark, and the endpoint and Sturmian qualifications
identified below. This is an author comparison with
primary page images. The source proof has not been verified, and no
independent statement-fidelity acceptance is asserted. The exact `2n` import
in L346 remains unmatched to the source's parameters and length threshold.

## Definitions and conventions

Section 2, printed author pages 5–6, identifies the circle with
$\mathbb R/\mathbb Z$, represented by $[0,1)$. Let $p\geq2$ and

$$
F=\{\beta_0<\beta_1<\cdots<\beta_{p-1}\}\subset[0,1),
\qquad \beta_p=\beta_0
$$

with the last equality interpreted cyclically on the circle. The partition
consists of the left-closed, right-open arcs

$$
\mathcal P=\{I_0,\ldots,I_{p-1}\},\qquad
I_j=[\beta_j,\beta_{j+1}).
$$

In particular, the last arc wraps around the circle when necessary; the
source does not require $\beta_0=0$. The notation $[a,b)$ here renders
the source's $[a,b[$.

Let $0<\alpha<1$ be irrational and let $R(t)=\{t+\alpha\}$, where
braces denote fractional part. For a point $x$ of the circle, its coding is
the one-sided sequence $u=(u_n)_{n\in\mathbb N}$ on the alphabet
$\Sigma=\{0,\ldots,p-1\}$, defined by

$$
u_n=j\quad\Longleftrightarrow\quad
\{x+n\alpha\}\in I_j.
$$

The source explicitly takes $\mathbb N=\{0,1,2,\ldots\}$ and calls this
the positive orbit. It places no boundary-orbit avoidance condition on the
initial point $x$. The interval convention assigns an endpoint to one
partition element.

Section 2.1, printed page 6, defines a *factor* as a finite block of
consecutive letters of $u$. Its length is its number of letters, and
$p(n)$ counts the distinct factors of length $n$. Thus $p$ is the
alphabet size while $p(n)$ is the complexity function. The associated
cylinder notation is

$$
I(w_1,\ldots,w_n)
=\bigcap_{j=0}^{n-1}R^{-j}(I_{w_{j+1}}).
$$

The *connectedness index* $n^{(1)}$ is the definition in Section 4.1,
printed pages 14–15. If a partition interval has length greater than
$\sup(\alpha,1-\alpha)$, let $K$ be its index and $a_K$ its
letter, in that section's notation. Then $n^{(1)}$ is the largest integer
$n$ for which the constant word $a_K^n$ is a factor of $u$. If
every partition interval has length at most
$\sup(\alpha,1-\alpha)$, the source sets $n^{(1)}=1$. The equality
case belongs to this latter alternative. This definition, rather than an
unstated identification with a different geometric threshold, is used below.

## Statement

For a coding $u$ as above, define

$$
k_0=p=\operatorname{card}(F),
$$

and, for $n\geq1$,

$$
k_n=\operatorname{card}\left\{
\beta_i\in F:
R^{-k}(\beta_i)\notin F
\text{ for every }k\in\{1,\ldots,n\}
\right\}.
$$

Let $a$ be the limit of this sequence, let $n^{(2)}$ be the smallest
index for which $k_{n^{(2)}}=a$, and put

$$
b=\sum_{i=0}^{n^{(2)}-1}(k_i-a).
$$

Let $n^{(1)}$ be the connectedness index of $u$. Theorem 10 states
that, for every integer $n$ satisfying
$n\geq\max(n^{(1)},n^{(2)})$,

$$
p(n)=an+b.
$$

The backward-return condition uses membership in the entire boundary set
$F$. Pairwise disjoint boundary orbits are not a hypothesis of this
general statement: boundary-return relations enter through $k_n$.
Irrationality and the stated partition convention remain hypotheses.

The first remark after Theorem 10, also on printed page 16, states that if
$1,\alpha,\beta_1,\ldots,\beta_p$ are rationally independent, then
$n^{(2)}=0$, $b=0$, and $a=p$. The subscript range is the one
printed in the source, with $\beta_p=\beta_0$. This is a sufficient
condition in a separate remark, not an assumption needed for the general
theorem. The sum defining $b$ is empty in this case; the stated value is
zero. The remark does not remove the $n^{(1)}$ threshold.

## Endpoint and Sturmian qualifications

On printed page 6 the authors explicitly extend their results from
left-closed, right-open partitions to consistently left-open, right-closed
partitions. This records those two conventions; it does not assert an
extension to arbitrary mixed endpoint assignments or to a two-sided coding.

The same page identifies the Sturmian partition as
$[0,1-\alpha),[1-\alpha,1)$ and also gives the opposite endpoint
convention $(0,1-\alpha],(1-\alpha,1]$. The circle identifies the
endpoints 0 and 1. The source states that the two codings of an orbit are
ultimately equal. The concluding sentence on printed page 7 states that a
Sturmian sequence has $p(n)=n+1$ for every length $n$. That conclusion
was inspected; its preceding argument was not.

The page 15 lead-in describes the eventual form as $p(n)=an+b$ with
$a\leq p$. Theorem 10 is an eventual-affine statement with an explicit
threshold. It is not a literal assertion that every two-interval rotation coding has complexity
$2n$ at every length. Printed page 8 separately mentions Rote's work on
sequences with $p(n)=2n$ for every $n$; that bibliographic mention is
not an extracted theorem about the present consumer's coding.

## Convention seam at L346

[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/_index|L346's J7 setting credits this source with a rotation-word complexity of 2n]].
The compared consumer text is restricted to that page's two-boundary setting
(lines 47–57) and literature-import passage (lines 130–134) as the page stood
on 2026-09-10. The table records what those passages specify, without filling
gaps from the consumer's proof or surrounding conventions.

| Convention or condition | Inspected source | Inspected L346 passages and unresolved match |
| --- | --- | --- |
| Rotation | Irrational $\alpha\in(0,1)$, on $\mathbb R/\mathbb Z$. | They name a rotation word and $\alpha$ in an exclusion, but do not explicitly give this normalization and irrationality hypothesis. |
| Partition and letters | Distinct cyclic boundaries $F$, $p$ arcs, letter $j$ for $I_j$. | They say “two-boundary interval coding”; the precise endpoints and their letter assignment are not given in these excerpts. |
| Boundary relations | The full theorem retains all backward-return counts $k_n$; its separate remark has a rational-independence condition. | They state $c\notin\mathbb Z+\alpha\mathbb Z$. The identification of $c$ with source boundaries or their difference, and the resulting values of $k_n,a,b,n^{(2)}$, are not established here. |
| Endpoints | Left-closed/right-open arcs, or the explicitly permitted opposite consistent convention. | Endpoint inclusion is not specified in the excerpts. |
| Initial phase | An arbitrary circle point $x$, including boundary orbits under the chosen interval convention. | No phase or translation into $x$ is specified in the excerpts. |
| Sidedness | Positive orbit indexed by non-negative integers. | “Parity word” is not an explicit index convention in these excerpts. |
| Complexity and lengths | Number of distinct finite factors; $p(n)=an+b$ only for $n\geq\max(n^{(1)},n^{(2)})$. | They credit “factor complexity 2n” without a length qualifier. Neither the needed range of lengths nor a match to the source's threshold is established here. |
| Sturmian comparison | The stated Sturmian partition has $p(n)=n+1$ at every length. | The excerpts' boundary exclusion must not be silently identified with a complete source-side distinction between their coding and the Sturmian case. |

The direct binary assertion under exactly L346's stated exclusion has not
been located as a separately printed clause in the inspected packet. This
page does not derive a binary specialization, prove an application to L346,
or decide whether its argument needs an all-length complexity assertion.
Those unresolved identifications do not alter L346's recorded standing.
Since 2026-10-07 L346's literature-import passage states the source's
threshold $\max(n^{(1)},n^{(2)})$ and the rational-independence remark
beside its `2n` citation; the identifications in the table remain
unresolved.

## Source location, dependencies and limits

Theorem 10 is on printed author page 16. Its lead-in on printed page 15 says
that the theorem is proved in bibliography item [1]; the general-complexity
paragraph on page 8 also points there for the whole proof. That referenced
source and its internal proof location have not been inspected. No proof of
Theorem 10 has been audited here, and no erratum or alternate source version
has been checked.

The statement-level dependencies retained here are the rotation/coding and
factor definitions on pages 5–6 and the connectedness-index definition on
pages 14–15. The explicit calculation of that index following its definition
and the preceding arguments are not covered. No source frequency theorem,
three-distance proof, Kesten result, or prospective Collatz application is
extracted.

| Printed author page | One-based file page | Zero-based PDF index | Retained reading coverage |
| --- | --- | --- | --- |
| 1 | 1 | 0 | Title and author identity; abstract region viewed but not used as statement warrant. |
| 5 | 5 | 4 | Section 2 rotation and coding definitions. |
| 6 | 6 | 5 | Coding, endpoints, Sturmian partition, factor complexity and cylinder notation; substitution example excluded. |
| 7 | 7 | 6 | Only the Sturmian complexity conclusion. |
| 8 | 8 | 7 | Eventual-affine assertion, Theorem 10/proof pointer and separate Rote reference mention; final paragraph continuation unread. |
| 14 | 14 | 13 | Section 4.1 setup and exceptional long-interval letter. |
| 15 | 15 | 14 | Connectedness definition, short-interval alternative, and Theorem 10 lead-in. |
| 16 | 16 | 15 | Entire Theorem 10 statement and its first remark. |
| 30 | 30 | 29 | Page numeral only, not bibliography content. |

The held PDF has 30 file pages; its byte size is on the
[source card](_index.md).
The retained bibliographic citation is *Enseign. Math.* (2) 44 (1998),
103–132. The inspected author-copy identity image does not display that
journal imprint or establish a correspondence to its page numbers. All
precise locations on this page therefore use the held copy's printed
pagination, without an assumed journal-page offset.

## Retained focused examination

The [[alessandri_berthe_1998_three_distance_theorems/evidence/verify/theorem_10/_index|frozen source-statement record preserves the exact examined pages, report and map]].
Its reported PASS concerns the selected literal statement, explicit definitions
and source-facing qualifications. The consumer comparison is limited to the
exact archived snapshot and its 376-byte fragment; L346 at its normal corpus
path is neither changed nor accepted by that review. The direct binary-2n
import remains **PARTIAL**, with only a bounded unlocated-statement finding.
The author-reading record and convention table above are preserved. The later
examiner's full-page context readings are recorded separately and grant no
proof, parameter or length bridge, consumer application or tier.
