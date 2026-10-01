---
name: library/bell_miles_ward_2013_polya_carlson_dichotomy/algebraic_dynamics_dichotomy_interface
desc: |
  Bell–Miles–Ward's labeled rationality and natural-boundary results for
  periodic-point generating functions and algebraic dynamical zeta functions,
  with arithmetic hypotheses, radius normalizations, and missing orbit bridges.
tags: []
sources: []
created: 2026-09-14T20:55:03Z
updated: 2026-09-14T21:28:37Z
---

# library/bell_miles_ward_2013_polya_carlson_dichotomy/algebraic_dynamics_dichotomy_interface

***

Bell, Miles and Ward prove rationality/natural-boundary results for particular
algebraic dynamical systems. Their coefficients count periodic points, and their
zeta function is an exponential of a weighted counting series. The results do
include circles of radius less than one. The selected statements do not supply a criterion for an
arbitrary integer series specified by successive forward-orbit coefficient ratios.

**Source and standing.** This is an author-recorded, claims-checked statement
extraction from the
[[library/bell_miles_ward_2013_polya_carlson_dichotomy/bell_miles_ward_2013_polya_carlson_dichotomy.pdf|held primary PDF]],
*Towards a Pólya–Carlson dichotomy for algebraic dynamics*. Its first-page strip
is `arXiv:1307.2369v1 [math.DS] 9 Jul 2013`; the same page carries an
“August 18, 2021” preprint footer. This account uses those exact held bytes,
not a comparison with the published edition. There are 19 file pages; page 1
is unnumbered, and the selected numbered page images agree with file pagination.
Locations below use those printed/file page numbers. Proofs are not verified;
imported propositions and contextual assertions retain the paper's attribution.
Coverage and unresolved source details are listed at the end.

## Counting series, zeta, and Lemma 1

On p. 1, let $\theta:X\to X$ be a continuous map on a compact metric space
such that, for every integer $n\geq1$,

$$
\mathrm F_\theta(n)=\#\{x\in X:\theta^n x=x\}<\infty.
$$

The source defines the dynamical zeta function by

$$
\zeta_\theta(z)=\exp\left(\sum_{n\geq1}
                  \frac{\mathrm F_\theta(n)}{n}z^n\right).
$$

The ordinary periodic-point generating function in **Lemma 1** (p. 4) is
$F(z)=\sum_{n\geq1}\mathrm F_\theta(n)z^n$. The source states:

- Rationality of $\zeta_\theta$ implies rationality of $F$.
- Analytic continuation of $\zeta_\theta$ beyond its circle of convergence
  implies continuation of $F$; in particular, a natural boundary at the
  circle of convergence for $F$ implies one for $\zeta_\theta$.

The relation recorded immediately below the lemma is
$F(z)=z\zeta_\theta'(z)/\zeta_\theta(z)$. This is the source's transfer between
its two functions. A converse rationality implication is separately proved in
Corollary 5 for the one-dimensional family below; Lemma 1 does not assert that
converse for arbitrary counting sequences. The coefficient of $z^n$ in
$\zeta_\theta$ is not defined to be $\mathrm F_\theta(n)$.

## One-dimensional setup: Section 2 and equation (1)

Pages 3–4 describe a one-dimensional solenoid in the compact connected
abelian setting; its Pontryagin dual is isomorphic to a subgroup of $\mathbb Q$. For an
automorphism, the dual action is multiplication by a fixed
$r\in\mathbb Q^\times$, and the source excludes $r=\pm1$ throughout this section.
Thus the later shorthand $r\in\mathbb Q\setminus\{\pm1\}$ on p. 4 does not
license $r=0$.

Write $\mathcal P(\mathbb Q)$ for the rational primes. The source uses
$|x|_S=\prod_{p\in S}|x|_p$, where $|\cdot|_p$ is its $p$-adic absolute value,
and $|\cdot|$ without a subscript is the real absolute value. Let
$S\subseteq\mathcal P(\mathbb Q)$ and $T=\mathcal P(\mathbb Q)\setminus S$.
The standing arithmetic restriction is

$$
|r|_p=1\quad(p\in T),
$$

or equivalently that every prime with $|r|_p\ne1$ belongs to $S$. The source
also assumes **$T\ne\varnothing$ throughout**: $T=\varnothing$ gives the
excluded constant sequence $(1,1,\ldots)$. It attributes the periodic-point
formula to [11] and writes, in equation (1),

$$
f_S(n)=\mathrm F_\theta(n)
      =|r^n-1|\,|r^n-1|_S
      =|r^n-1|_T^{-1},\qquad
F_S(z)=\sum_{n\geq1}f_S(n)z^n.
$$

In particular, these are integer periodic-point counts, not freely chosen
integer coefficients. The source states that the automorphism $x\mapsto rx$
on $\mathbb Z[1/p:p\in S]$ dualizes to a solenoid automorphism with this
formula. Its construction is referred to [3]; no construction or realization
for a different coefficient sequence is supplied here.

For products of number-field absolute values, p. 4 explicitly requires the
normalization for which the Artin product formula holds. A conversion to a
different normalization would need its own accounting; see the source-notation
limitation below.

## Theorem 4 and Corollary 5: rationality

**Theorem 4** (p. 5), with all the preceding Section 2 restrictions, states

$$
F_S\text{ is rational}\quad\Longleftrightarrow\quad
|r|_p\ne1\text{ for every }p\in S.
$$

There is no assumption that $S$ is finite in this theorem. In the source's
notation $S'=\{p\in S:|r|_p=1\}$, the rational branch is exactly
$S'=\varnothing$.

**Corollary 5** (p. 7) states that $F_S$ is rational if and only if its
associated dynamical zeta function is rational. The adjacent source formula
makes the rational branch explicit:

$$
f_S(n)=a^n-b^n,\qquad
\zeta_\theta(z)=\frac{1-bz}{1-az},\qquad a>|b|\geq1.
$$

Here the normalization on p. 5 writes $r=a/b$ after, if necessary, replacing
the automorphism by its inverse; the source notes
$\zeta_\theta=\zeta_{\theta^{-1}}$. Taking the rational representation in lowest
terms and choosing $a>0$ makes the integer numerator/denominator convention
explicit. The sign of $b$ is retained. In this normalization $a>1$, and the
rational branch has convergence radius $1/a<1$, as also noted on p. 7.

Theorem 4's argument is on pp. 5–7; Corollary 5 and its formula are on p. 7.
These are proof locations, not a claim that their arguments have been checked.

## Theorem 9: radial singularities of a local-factor series

The **$F$ in Theorem 9** (p. 9) is a different function from $F_S$. To avoid
colliding names, denote its prime set by $U$ and its function by $\Phi_U$ here.
The source assumes that $U$ is a finite set of rational primes and
$|r|_p=1$ for every $p\in U$, with the same fixed rational $r\ne0,\pm1$.
It defines

$$
\Phi_U(z)=\sum_{n\geq1}|r^n-1|_U z^n.
$$

Then there is a constant $E(U)>0$ such that, for any $q\in U$ and any
$\delta\in\mathbb Z[1/q]$, with the possible exception of finitely many
values of $\delta$,

$$
\left|\Phi_U\bigl(\lambda\exp(2\pi\delta i)\bigr)\right|
   \longrightarrow\infty\quad\text{as }\lambda\longrightarrow1^-,
\qquad\text{whenever }|\delta|_q>q^{E(U)}.
$$

The approach is radial from inside the unit disc. Both the strict $q$-adic
threshold and the finite-exception clause are part of the statement. The
notation $E(U)$ suppresses the fixed multiplier $r$; it is not a claim of
uniformity over all rational multipliers.

For nonempty $U$, the opening definition in the source's proof gives a choice
of threshold. Let $m_p$ be the multiplicative order of the reduction of $r$
modulo $p$, and let $V$ consist of the primes in $U$ together with all prime
divisors of the $m_p$, $p\in U$. Then the choice displayed on p. 9 is

$$
E(U)=1+\max\{\operatorname{ord}_t(m_p):t\in V,\ p\in U\}.
$$

Here $V$ renames the proof's $T$ and is not the complement $T$ from Section 2.
The $m_p$ notation is the rational-prime instance of the residue-field
multiplicative order defined before Lemma 2 on p. 4. If $U=\varnothing$, the
quantifier $q\in U$ is empty: Theorem 9 then asserts no radial singularity.
The nonempty case is the one used for a natural boundary. The coefficients
of $\Phi_U$ are local absolute-value products, not asserted to be integers.
Theorem 9's argument occupies pp. 9–11.

## Corollary 10: finite sets and the radius below one

**Corollary 10** (p. 11) states: if $S$ is finite and $F_S$ is irrational,
then its circle of convergence is a natural boundary. The standing Section 2
restrictions still apply. By Theorem 4 its irrationality hypothesis means
$U=S'=\{p\in S:|r|_p=1\}\ne\varnothing$.

The exact normalization is given by equation (2) on p. 5 and the displayed
identity beside Corollary 10:

$$
f_S(n)=(a^n-b^n)|r^n-1|_U,\qquad
F_S(z)=\Phi_U(az)-\Phi_U(bz),\qquad a>|b|\geq1.
$$

The source locates the natural boundary at **$|z|=1/a$**. Thus Theorem 4
and Corollary 10 give the finite-$S$ dichotomy for $F_S$: rational when
$U=\varnothing$, otherwise a natural boundary of radius $1/a$. Corollary 5
and Lemma 1 supply the corresponding rationality and natural-boundary transfers
to the associated zeta function. This uses the specific local-factor identity;
it is not a general radius rescaling argument for integer series. The source's
Corollary 10 explanation and radius are on p. 11.

## Corollary 6 and Theorem 13: other prime-set regimes

**Corollary 6** (p. 7) states that, if $F_S$ has convergence radius exactly
one, it has the unit circle as a natural boundary. The exclusion
$T=\varnothing$ remains in force. As a source-attributed example on pp. 7–8,
a finite nonempty complement $T$ gives polynomially bounded $f_S(n)$ and radius
one, hence this corollary applies. This statement does not assert that every
infinite $S$ gives radius one.

**Theorem 13** (p. 13) assumes that

$$
T=\mathcal P(\mathbb Q)\setminus S=\{p_1<p_2<\cdots\}
\text{ is infinite},\qquad
\frac{\log(p_{n+1})}{p_n}\longrightarrow\infty.
$$

It concludes that $F_S$ admits some circle of radius $R\leq1$ as its natural
boundary. The inherited condition $|r|_p=1$ for $p\in T$ is explicitly recalled
at the start of its proof. The sparsity condition is on **the complement $T$**,
not on $S$. The labeled statement does not identify a numerical value of $R$,
and this account does not replace its conclusion by $R=1$ or by an entropy
formula. Its argument is on pp. 13–14, using the preceding Lemmas 11 and 12.
Lemma 1 is the source's natural-boundary transfer to the associated zeta.

## Proposition 14: higher-dimensional periodic-point objects

The Section 3 setting (p. 14) is a compact connected abelian group $X$ of
finite dimension $d\geq1$, whose Pontryagin dual embeds in $\mathbb Q^d$.
**Proposition 14** assumes that $\theta:X\to X$ is an **ergodic automorphism**.
It states the existence of algebraic number fields $\mathbb K_1,\ldots,\mathbb K_k$,
sets of finite places $T_j\subseteq\mathcal P(\mathbb K_j)$, and
$\xi_j\in\mathbb K_j$, none a root of unity, such that

$$
\mathrm F_\theta(n)=\prod_{j=1}^k|\xi_j^n-1|_{T_j}^{-1}
\quad(n\geq1).\tag{9}
$$

Here “sets of finite places” means places of non-archimedean type; it does
not assert that each set $T_j$ is finite in cardinality. For a set of places,
the source's notation is $|x|_A=\prod_{v\in A}|x|_v$, with the product-formula
normalization already stipulated on p. 4.

The paragraph following the proposition states that the fields and sets depend
only on $X$ and $\theta$, describes the dual as a $\mathbb Z[t^{\pm1}]$-module
with $t$ acting by $\widehat\theta$, and notes $\mathbb K_j=\mathbb Q(\xi_j)$.
This is an imported formula: BMW attribute it to [11, Theorem 1.1] and its
construction to [11, Section 4]. Those external statements are not checked here.

Equation (10) and the continuation on p. 15 give

$$
\mathrm F_\theta(n)=\prod_{j=1}^k
 |\xi_j^n-1|_{P_j^\infty\cup S_j},\qquad
S_j=\mathcal P(\mathbb K_j)\setminus T_j,\tag{10}
$$

where $P_j^\infty$ denotes the infinite places of $\mathbb K_j$.
The source also records $|\xi_j|_v=1$ for every $v\in T_j$, attributed to
[11, Remark 1]. The sets are retained in the source's notation; the potential
ambiguity in its use of $\mathcal P(\mathbb K)$ is recorded below.

## Theorem 15: dichotomy and entropy normalization

**Theorem 15** (p. 15) assumes all of Proposition 14 and additionally:

- The product in equation (10) involves only finitely many places.
- For every $j=1,\ldots,k$ and every $v\in P_j^\infty$,
  $|\xi_j|_v\ne1$.

Then $\zeta_\theta$ is rational or has a natural boundary at its circle of
convergence. The natural-boundary alternative occurs **if and only if**
$|\xi_j|_v=1$ for some $j\in\{1,\ldots,k\}$ and some $v\in S_j$.
Under the second hypothesis such a place is not archimedean. The paper
identifies the second hypothesis with the absence of algebraic conjugates of
any $\xi_j$ on the complex unit circle. It is a genuine hypothesis of the
proved statement, even though the authors suggest it may be unnecessary.

The explicit entropy/radius normalization is inside the explanation of
Theorem 15 on pp. 16–17. With
$S_j'=\{v\in S_j:|\xi_j|_v\ne1\}$, the source defines

$$
f(n)=\prod_j|\xi_j^n-1|_{S_j\setminus S_j'},\qquad
 g(n)=\prod_j|\xi_j^n-1|_{P_j^\infty\cup S_j'},\qquad
\mathrm F_\theta(n)=f(n)g(n).
$$

Its equation (11) writes $g(n)=\sum_{I\in\mathcal I}d_Iw_I^n$ for a finite
indexing set $\mathcal I$, with $d_I\in\{-1,1\}$ and $w_I\in\mathbb C$.
The no-unit-circle-conjugate hypothesis gives the source's dominant term $w_J$,
whose modulus on p. 17 is

$$
\Lambda=|w_J|
 =\prod_{j=1}^k\ \prod_{v\in P_j^\infty\cup\mathcal P(\mathbb K_j)}
          \max\{|\xi_j|_v,1\},\qquad
|w_J|>|w_I|\quad(I\ne J).
$$

The source identifies $h(\theta)=\log\Lambda$ as the topological entropy,
citing [8]. It records $\limsup_{n\to\infty}f(n)^{1/n}=1$ and locates the
natural-boundary circle in the irrational branch at

$$
|z|=\Lambda^{-1}=\exp(-h(\theta)).
$$

This is the source's specified radius under Theorem 15's hypotheses, not a
radius computation for an arbitrary prime-set system or a proposed forward
orbit. The theorem's rational branch is the case with no unit place in any
$S_j$; the source then has $f(n)\equiv1$ and a rational zeta. The displayed
entropy and dominant-term formulas have been read as normalization data, not
independently derived. The labeled theorem itself gives no separate explicit
radius formula for its rational branch; no such additional computation is
claimed here. Theorem 15's argument is on pp. 16–17 and uses Lemma 17.

## Corollary 16: dimension at most three

**Corollary 16** (p. 15), in the same ergodic compact connected abelian
setting, assumes $\dim X\leq3$ and that the product in equation (10) comprises
finitely many places. It concludes that $\zeta_\theta$ is rational or has a
natural boundary at its circle of convergence. The preceding Section 3 setting
has $\dim X\geq1$.

The corollary does not separately impose the archimedean condition in its
statement. Its proof is immediately below on p. 15 and is not extracted here.
The dimensional conclusion is not asserted for an unrelated coefficient sequence.

## Proved statements versus suggestions

The unnumbered **Pólya–Carlson Theorem** quoted on p. 2 requires integer
coefficients and convergence radius exactly one, and concludes rationality or
a natural boundary on the unit circle. BMW quote it as a classical theorem;
it is not their new below-radius-one theorem.

On pp. 2–3 the authors suggest a rationality/natural-boundary dichotomy at the
radius of convergence for compact-group automorphisms in general, and explicitly
say they cannot prove that full statement. Their comments on removing
connectedness, restrictions on prime sets, and the unit-circle-conjugate
condition are motivation and proposed extensions. The comment after Theorem 15
that its archimedean exclusion may be unnecessary is likewise not a theorem.
There is no numbered general conjecture being silently promoted here.

## Object and normalization ledger for the prospective consumer

The
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|below-radius-one criterion door]]
poses a rationality-or-boundary criterion for integer power series whose
one-step coefficient ratios belong to $\{1/2\}\cup(3,4]$ for the stated
$3x+1$ C-norm, with $R_\infty\in(0,1)$. The comparison here uses only that
posed target. It does not assert a result about the rest of the door or about
L172, which is merely named at the end of the inspected passage.

| Source object or hypothesis | What the source supplies | Missing before use for the posed orbit series |
| --- | --- | --- |
| Map and group | A solenoid multiplier, or an ergodic automorphism of a finite-dimensional compact connected abelian group. | An identified native system with the required group, dimension and ergodicity properties, or a separately proved transfer theorem. |
| Coefficients | $f_S(n)$ or $\mathrm F_\theta(n)$ count points fixed by $\theta^n$. | Equality with the proposed coefficients; successive coefficient ratios alone supply no periodic-point interpretation. |
| Function | $F_S$ is an ordinary counting series; $\zeta_\theta$ is its exponential integral; $\Phi_U$ is a local-factor series. | Specify which of these, if any, represents the proposed series, with the exact transformation and implication direction. |
| Arithmetic | Equation (1) uses a fixed rational $r$, admissible $S$, and nonempty complement; (9)–(10) use number-field/place data. | Exact multiplier or field data and the stated coefficient product identities. The orbit ratio set is not such a product identity. |
| Finiteness and exceptions | Finite $S$ in Corollary 10; sparse infinite complement in Theorem 13; finite product and no unit conjugates in Theorem 15. | Verification of the selected theorem's actual regime, including each exceptional or excluded case. |
| Integrality | Integer periodic-point counts; local-factor coefficients are not asserted integral. The classical theorem needs integer coefficients at radius one. | A justified integer-coefficient radius-one object if using Pólya–Carlson. Rescaling an integer series does not by itself supply that hypothesis. |
| Radius | Finite-$S$ normalization gives $1/a$; Theorem 15's boundary is $e^{-h(\theta)}$; Theorem 13 only specifies some $R\leq1$. | Identify the proposed $R_\infty$ with the applicable source radius. No such identity is in the inspected target. |
| Transfer | Lemma 1 and Corollary 5 relate particular count series and their associated zeta; Corollary 10 uses $\Phi_U(az)-\Phi_U(bz)$. | A warranted implication for the proposed series, including any rescaling, subtraction, or zeta conversion. |

Thus the paper supplies a precisely delimited algebraic-dynamics specimen.
The table records unresolved bridges; it neither proves that a bridge exists
nor rules out its future construction. No statement in this account closes the
consumer's below-radius-one criterion.

## Read map, dependencies, and unresolved source details

The following locations were compared with the held page images for the
selected statements and their explicit definitions. “Proof location” identifies
the source argument without claiming proof verification.

| Selected item | Statement and definition locations | Proof location or attribution |
| --- | --- | --- |
| General objects; Lemma 1 | p. 1; p. 4. | Lemma 1, p. 4. |
| Section 2 setup; equation (1) | pp. 3–4. | BMW's attributions to [3] and [11], not followed. |
| Theorem 4; Corollary 5 | p. 5 and equation (2); p. 7. | pp. 5–7; p. 7. |
| Theorem 9 | p. 9; residue-order definition on p. 4; threshold definition on p. 9. | pp. 9–11. |
| Corollary 10 | p. 11; equation (2) on p. 5. | p. 11. |
| Corollary 6 | p. 7; finite-complement example continues onto p. 8. | p. 7. |
| Theorem 13 | p. 13 and standing setup on pp. 3–4. | pp. 13–14; Lemmas 11–12 are dependencies. |
| Proposition 14; (9)–(10) | pp. 14–15; absolute-value convention on p. 4. | Imported from BMW's [11, Theorem 1.1]; no external inspection. |
| Theorem 15; entropy/radius | p. 15; explicit normalization on pp. 16–17. | pp. 16–17; Lemma 17; entropy attributed to [8]. |
| Corollary 16 | p. 15 with Proposition 14's setting. | p. 15. |
| Classical theorem and unproved suggestion | p. 2; restrictions discussed on p. 3 and after Theorem 15 on p. 15. | Background and suggestions, not new proved conclusions. |

Reading is selective, not a whole-paper certification. Full page images were
consulted for pp. 1–5, 7–9, 11, 13–17; the statement text of Lemmas 11 and 12
on p. 12 was inventoried but those auxiliary results were not extracted or
image-checked. Proof passages and examples appearing on displayed pages are
incidental context except for the explicit definitions and normalization
expressions identified above. Lemmas 2 and 7, Remark 3, Lemma 17 and Examples 8
and 18 have no completed standalone extraction here. No external reference,
alternate edition, source proof, or Collatz application has been verified.

The remaining source limitations are specific:

- **Place notation.** Pages 4 and 14 call $\mathcal P(\mathbb K)$ the set of
  places, while Section 3 separately writes $P^\infty$ and unions it with
  $\mathcal P(\mathbb K)$ or $S_j$. The local arithmetic also uses residue
  fields. This account preserves equations (9)–(10) and the all-place union in
  the entropy expression; it does not silently replace the source's conventions
  by a new disjoint indexing convention. Its explicit absolute-value
  normalization is the Artin-product-formula requirement; further local-degree
  details are referred by the paper to [19] and [25], not reproduced here.
- **Auxiliary Lemma 17.** Its p. 15 wording is “non-unit root” and “finite list
  of places”, without explicitly saying that the list is nonempty. No corrected
  standalone lemma is asserted here. Theorem 15's displayed hypotheses and
  conclusion are retained as printed; this is not an audit of the auxiliary
  lemma or of the theorem's argument.
- **Unspecified general radius.** Theorem 13 gives the bound $R\leq1$, not an
  exact value; arbitrary prime-set radii and the unrestricted dichotomy remain
  outside the established coverage. No entropy formula is substituted there.
- **External dependencies and edition.** The periodic-point construction,
  valuation details and entropy formula remain source-attributed imports.
  The 2014 publication citation on the source card has not been checked against
  that edition, nor have errata or other versions been searched.

These limitations do not change the recorded clauses of the selected labeled
statements. They delimit what the source extraction and any proposed consumer
use can claim.
