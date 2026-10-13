---
name: de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces
title: "de Weger: Theorems 5.1, 5.5, 6.1 and 6.2"
desc: |
  Labeled S-integer bounds and census statements from CWI Tract 65,
  with prime sets, exponent conventions, table scope, dependencies and
  a comparison with the L579 citation; missing source clauses remain explicit.
tags: []
sources: []
created: 2026-09-14T00:00:00Z
updated: 2026-10-05T06:03:24Z
---

# de Weger: Theorems 5.1, 5.5, 6.1 and 6.2

***

These are source-attributed statements from B.M.M. de Weger,
*Algorithms for Diophantine Equations*, CWI Tract 65 (1989), ISBN
90 6196 375 3. The [source card](_index.md) records the edition of the scan
read.
It has 216 physical file pages. Printed pages 1–103 correspond to file pages
8–110, printed 106–203 to file 111–208, and printed 205–212 to file 209–216.
Printed 104–105 and 204 are absent. Page references below name both systems.

**Reading standing.** The four labeled statements, their local domain and
exponent definitions, and the table headers below were read and compared with
the page images. This is author statement reading, not proof verification or
an independent examination. The numerical example at the missing end of
Section 5.2, Theorem 5.2(a), the grouping of one slash expression in
Section 6.2, and the imported constant definitions identified below remain
outside the completed account. Consequently the formula list for Theorem 6.1
is not a fully resolved numerical implementation. No census or numerical
specialization is recomputed here.

## Domains and exponent conventions

In Chapter 5, Section 5.1 (printed 102 / file 109), $S$ is the set of
**positive integers** composed of primes from a fixed finite set

$$
\{p_1,\ldots,p_s\},\qquad s\ge 2,\qquad 0<\delta<1.
$$

Its equation (5.1) is the strict inequality

$$
0<x-y<y^\delta,\qquad x,y\in S. \tag{5.1}
$$

Section 5.2 (printed 103 / file 110) orders the primes

$$
p_1<\cdots<p_s
$$

and restricts to $(x,y)=1$. The preceding sentence says that, from a
solution, the finitely many positive integer scaling factors $z$ for which
$(zx,zy)$ is again a solution can be found. The bound and census below retain the
coprime restriction; they do not count all such scaled pairs.

Here $(x,y)$ denotes the greatest common divisor. The source's

$$
\mathbb N_0=\{0,1,2,\ldots\}
$$

notation permits exponent zero, hence the integer 1. Ordinary $\log$ is
rendered as the natural logarithm, and $e$ as its exponential base.
These are notation translations, not added arithmetic restrictions.
Section 2.3 (printed 28 / file 35) defines $\operatorname{ord}_p(\alpha)$
as the starting exponent $k$ in the nonzero $p$-adic expansion

$$
\alpha=\sum_{i=k}^{\infty}u_i p^i,
\qquad u_i\in\{0,\ldots,p-1\},\quad u_k\ne0;
\qquad \operatorname{ord}_p(0)=\infty.
$$

For the positive rational numbers used here, this is the signed prime
valuation. The source's size parameters are **maximum prime exponents**,
not its absolute logarithmic height $h(\alpha)$. That separate height
definition and Lemma 2.6's table retain their existing account on the source
card; they are not re-extracted here.

## Theorem 5.1 — an explicit upper bound

**Location:** Section 5.2, printed 103 / file 110. With the Chapter 5
conventions above, the source puts

$$
X=\max_{1\le i\le s}\operatorname{ord}_{p_i}(xy),
$$

$$
C_1=
\frac{2^{9s+26}s^{s+4}}{1-\delta}
\max\!\left(1,\frac1{\log p_1}\right)
\left(\prod_{i=2}^{s}\log p_i\right)
\log(e\log p_{s-1}),
$$

$$
C_2=\frac{2\log2}{\log p_1}
       +2C_1\log(eC_1\log p_s).
$$

**Theorem 5.1.** “The solutions of (5.1) satisfy $X<C_2$.”

These are Chapter 5's $C_1,C_2$, with dependence on the fixed prime set
and $\delta$. The result is a numerical upper-bound theorem, not a list
or count of solutions. Its proof starts on printed 103 / file 110 and names
Waldschmidt's result, Lemma 2.4. The continuation on printed 104 is missing;
the proof is not verified here.

**The quoted six-prime numerical input.** Section 5.4 (printed 106 /
file 111) specifies the first six primes

$$
\{2,3,5,7,11,13\},\qquad \delta=\tfrac12.
$$

The opening of Theorem 5.5's proof (printed 108 / file 113) says that the
example at the end of Section 5.2 gives

$$
X<X_0,\qquad X_0=1.35\cdot10^{36}.
$$

This is a readable, source-reported starting bound. The referenced original
example lies in the missing printed 104–105 region. In particular, this
scan reading does **not** directly check the consumer's literal assertion

$$
C_2<1.35\cdot10^{36}.
$$

The displayed formula for $C_2$ has not been numerically evaluated to fill
that gap. The readable $X<X_0$ quotation must not be silently substituted
for an inspected $C_2<X_0$ display.

## Theorem 5.5 — a complete count with a partial printed list

**Location:** Section 5.4, printed 107 / file 112. The six primes are those
specified immediately before it on printed 106. Writing the dummy exponents
in the definition of $S$ as $a_i$, to distinguish them from the signed
coordinates introduced below, the labeled statement is:

**Theorem 5.5.** Let

$$
S=\{2^{a_1}3^{a_2}5^{a_3}7^{a_4}11^{a_5}13^{a_6}:
  a_i\in\mathbb N_0\ (1\le i\le6)\}.
$$

Exactly **605** pairs $x,y\in S$ with $(x,y)=1$ satisfy the strict
inequality

$$
0<x-y<\sqrt y.
$$

Of these, **571** satisfy all six bounds

$$
\begin{aligned}
\operatorname{ord}_2(xy)&\le19,&
\operatorname{ord}_3(xy)&\le12,&
\operatorname{ord}_5(xy)&\le8,\\
\operatorname{ord}_7(xy)&\le7,&
\operatorname{ord}_{11}(xy)&\le5,&
\operatorname{ord}_{13}(xy)&\le5,
\end{aligned}
$$

and **Table III** lists the other **34**.

The following remark (printed 108 / file 113) explains that the 571-solution
box was chosen to make brute-force recovery practical and that the entire
605-solution list is too extensive to reproduce. Table III (printed 114 /
file 119) is captioned “Theorem 5.5” and has columns

$$
x_1,x_2,x_3,x_4,x_5,x_6,\quad x,\quad y,\quad x-y.
$$

This is the exceptional 34-solution list, not a printed list of all 605.
Only its caption and column conventions are extracted here; its rows have
not been counted, transcribed, or checked arithmetically.

**Signed coordinates and the reduced search box.** Section 5.4 (printed
106 / file 111) defines

$$
x_i=\operatorname{ord}_{p_i}(x/y),\qquad
X=\max_i|x_i|,\qquad
\Lambda=\sum_{i=1}^{s}x_i\log p_i.
$$

The signed $x_i$ are not the nonnegative dummy exponents defining an
arbitrary member of $S$. Under $(x,y)=1$, the notation translation is

$$
|\operatorname{ord}_{p_i}(x/y)|=\operatorname{ord}_{p_i}(xy).
$$

Display (5.17), printed 109 / file 114, gives

$$
\begin{aligned}
|x_1|&\le42,& |x_2|&\le27,& |x_3|&\le18,\\
|x_4|&\le15,& |x_5|&\le12,& |x_6|&\le11.
\end{aligned} \tag{5.17}
$$

The surrounding text states that every solution of (5.1) in this example
satisfies (5.17), and that these bounds are small enough for direct
enumeration. This is a **source-reported search prerequisite** inside the
proof, distinct from the theorem's 605 count and its smaller 571-solution
presentation box. Reading that assertion does not verify the reduction or
the enumeration. The proof begins on printed 108 and ends on printed 109
(files 113–114); it is not verified here.

## Theorem 6.1 — an exponent bound for an equation

**Domain:** Section 6.1, printed 115 / file 120. Here $S$ consists of
positive integers composed of a fixed finite prime set with $s\ge3$.
The source studies

$$
x+y=z,\qquad x,y,z\in S, \tag{6.1}
$$

assumes that $x,y,z$ are relatively prime, and defines, for $a\in S$,

$$
m(a)=\max_{1\le i\le s}\operatorname{ord}_{p_i}(a).
$$

For an additive triple this relative-primality convention is equivalently
pairwise coprimality; this is an explanatory translation. The bound below
retains the normalization and concerns $m(xyz)$, rather than $x+y+z$,
$\max(x,y,z)$, or $h(xyz)$.

**Local constant definitions:** Section 6.2, printed 116–117 / files
121–122. The constants $C_1,\ldots,C_8$ in this section are a new family;
they are not Chapter 5's $C_1,C_2$. Assume $p_1<\cdots<p_s$, and let

$$
q_i=\text{the smallest prime not dividing }p_i(p_i-1),\qquad
t=\lfloor2s/3\rfloor,\qquad
P=\prod_{i=1}^{s}p_i,\qquad q=\max_iq_i.
$$

The floor notation renders the source's square-bracket notation $[2s/3]$.
The source specifies $C_1(2,t)$ and $a_1$ **as in Lemma 2.6 with $n=t$**.

Those two constants remain an explicit imported definition dependency; the
present account does not repeat or recheck Lemma 2.6 or its table. Its
existing [canonical account](lemma_2_6.md) is identified by the source card.
The symbol $C_1(2,t)$ below denotes that imported constant, whereas the
unargumented $C_1$ below is the new local constant.

$$
\begin{aligned}
U={}&C_1(2,t)a_1^t t^{t+5/2}q^{2t}(q-1)(\log(tq))^2\\
&\cdot\max_{1\le i\le s}
 \frac{(p_i-1)\left(2+\frac1{p_i-1}\right)^t}
      {(\log p_i)^{t+2}}\\
&\cdot(\log p_s)^t
 \left(\log(4\log p_s)+\frac{\log p_s}{8t}\right).
\end{aligned}
$$

The next source line reads, with its slash typography retained,

$$
C_1=U/6\cdot t,\qquad C_2=U\log4.
$$

**Unresolved grouping:** the line is printed without parentheses around
the denominator after the slash. This account does not choose between

$$
U/(6t)\qquad\text{and}\qquad(U/6)t
$$

by reconstructing the proof or recalculating the example. The transcription
preserves the printed line but leaves this local numerical interpretation
unresolved. With the source's $C_1$, the remaining displayed definitions are

$$
V_i=\max(1,\log p_i)\quad(s-t+1\le i\le s),\qquad
\Omega=\prod_{i=s-t+1}^{s}V_i,
$$

$$
\begin{aligned}
C_3&=2^{9t+26}t^{t+4}\Omega\log(eV_{s-1}),\\
C_4&=\max\left\{7.4,
  \frac{C_1\log(P/p_1)+C_3}{\log p_1}\right\},\\
C_5&=\frac{C_2\log(P/p_1)+C_3\log(eV_s)+0.327}{\log p_1},\\
C_6&=\max\left\{C_5,
  \frac{C_2\log(P/p_1)+\log2}{\log p_1}\right\},\\
C_7&=2(C_6+C_4\log C_4),\\
C_8&=\max\left\{p_s,
  \frac{\log\left(2(P/p_1)^{p_s}\right)}{\log p_1},
  C_2+C_1\log C_7,\ C_7\right\}.
\end{aligned}
$$

**Theorem 6.1** (printed 117 / file 122). “The solutions of (6.1)
satisfy $m(x\cdot y\cdot z)\le C_8$.”

The **Examples** following the proof (printed 118 / file 123) state

| Prime set | Source's numerical bound |
| --- | --- |
| $s=3, \{2,3,5\}$ | $C_8<3.98\cdot10^{17}$ |
| $s=6, \{2,3,5,7,11,13\}$ | $C_8<5.60\cdot10^{27}$ |

These strict numerical bounds are quoted from the source, not evaluated from the
unresolved formula line above. The theorem's own inequality is $m(xyz)\le C_8$.

Neither example is a census assertion. The six-prime $5.60\cdot10^{27}$
bound and the three-prime tables of Theorem 6.2 have different scopes.
Theorem 6.1's proof occupies printed 117–118 / files 122–123 and is not
verified here.

## Theorem 6.2 — three signed-equation censuses

**Location:** Section 6.4, printed 120 / file 125.

**Theorem 6.2.** Fix one of the three ordered prime triples

$$
(p,p_0,p_1)=(2,3,5),\ (3,2,5),\ (5,2,3),
$$

and consider

$$
x\pm y=wz \tag{6.7}
$$

in the prime powers

$$
x=p_0^{x_0},\qquad y=p_1^{x_1},\qquad z=p^u,
\qquad x_0,x_1,u\in\mathbb N_0,
$$

with an integer multiplier

$$
w\in\mathbb Z,\qquad |w|\le10^6,\qquad p\nmid w.
$$

The solution counts are exactly **291 for $p=2$**, **412 for $p=3$**, and
**570 for $p=5$**. **Table I** lists every solution with $u\ge3$; each
solution with $u\le2$ has its exponents within

| $p$ | Bound on $x_0$ for $u\le2$ | Bound on $x_1$ for $u\le2$ |
| --- | --- | --- |
| 2 | $x_0\le14$ | $x_1\le9$ |
| 3 | $x_0\le23$ | $x_1\le10$ |
| 5 | $x_0\le25$ | $x_1\le15$ |

The following remark says that the $u\le2$ solutions are easy to find
and points to Section 6.7 for the tables. These cases are included in the
theorem's totals, but they are not the asserted contents of Table I.

**Object and sign conventions.** This theorem is about powers of three
specified, distinct primes in the displayed roles, with both signs in the
equation and a bounded integer multiplier. It is not the unrestricted equation
$x+y=z$ in arbitrary $\{2,3,5\}$-integers. The condition $p\nmid w$ is retained
literally, including when $u=0$; it must not be weakened to $\gcd(w,p^u)=1$ at
that endpoint. The integer $w$ may be negative; it cannot be zero under $p\nmid
w$. These are direct domain translations. The source does not impose $x>y$ or
$w>0$ in this statement.

**Table I scope and headers.** Printed 127–129 / files 132–134 have
Table I (Theorem 6.2), followed by its continuations. The $p=2$ panel
occupies printed 127–128; the $p=3$ and $p=5$ panels are on printed
129. The headers give the ordered prime roles and columns

$$
x_0,\quad p_0^{x_0},\quad x_1,\quad p_1^{x_1},\quad
\text{sign},\quad u,\quad w.
$$

In the displayed equation, the sign column records the choice of $+$ or $-$
before $y$; it is separate from the sign of $w$. The theorem asserts
completeness of these tables only for $u\ge3$ in its specified domain. No table
row, count, or enumeration is verified by this account. The proof begins
immediately after the remark on printed 120 / file 125; it is not verified here.

## Named dependencies and unresolved source material

These are source pointers, not independently established prerequisites or
verified algorithms.

| Interface | Explicit source pointer and role | Reading limitation |
| --- | --- | --- |
| Theorem 5.1 | Printed 103 names Waldschmidt's Lemma 2.4 as the linear-forms input. | Lemma 2.4 and the proof are not extracted here; the continuation of the proof is missing. |
| Chapter 5 reduction | Printed 102 points to homogeneous real approximation, Section 3.2 for $s=2$, Section 3.7 for $s\ge3$. Printed 106 again points to Section 3.7. | Chapter 3 algorithms and their application conditions are unread here. |
| Theorem 5.5 reduction | Printed 107 introduces Lemmas 5.3 and 5.4 as refinements of Lemmas 3.7 and 3.8, with notation from Section 3.7. | The refinement formulas are not a closed algorithmic interface here; their lattice notation and proof are not imported. The source-reported box (5.17) is retained at that standing only. |
| Theorem 6.1 | Printed 116 names Lemma 2.6, Yu [1987], and imports $C_1(2,t),a_1$ with $n=t$. Proof labels on printed 118 also name Lemmas 2.4 and 2.1. | Imported constants retain their named definition dependency. No new reading of Lemma 2.6 or its table, or of the other lemma statements/proofs, is claimed. |
| Edition distinction for 6.1 | Printed 116 says de Weger [1987] used van der Poorten [1977] instead, and refers to the Correction to de Weger [1987]. | Of those external texts the 1987 paper's Lemma 2.2 (printed 328–329) and Theorem 5.1 (printed 348) are claims checked on its card and the Correction is not held; their statements cannot replace the 1989 tract's definitions. |
| Theorem 6.2 | Printed 120 points to Section 3.10. Printed 115 describes using Chapter 5 in place of a real reduction step. Remark 1 on printed 106 explicitly names Theorem 5.2(a) as used in the proof of Theorem 6.2. | Theorem 5.2's statement is missing with printed 104–105. No reconstruction of it or verification of the resulting algorithm is supplied. |

The remaining source gaps are thus: the original six-prime $C_2$ numerical
example at the end of Section 5.2; Theorem 5.2(a)'s missing statement; the
unparenthesized $U/6\cdot t$ grouping; and the unrepeated imported
definitions and unread algorithmic prerequisites above. Missing printed 204
is a separate scan defect and does not remove any of the four selected
statements. A complete census **assertion** can be read even though its
proof and computational prerequisites have not been verified.

## Clause-by-clause comparison with the L579 citation

The [pillai_source_pass
citation](../../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index.md)
names these results as bounds and finished censuses. The comparison here is
limited to its six-line passage, lines 57–62 of that page when this account
read it on 2026-09-14; that passage has since been rewritten, and the
fragments quoted below no longer appear there. The whole consumer and its
mathematical argument are not assessed.
Each quoted fragment below is evaluated only as a source-use clause.

| Consumer clause | Source support and required hypotheses | Disposition |
| --- | --- | --- |
| “read: §1.1, §2.4, ch. 5–6” | This is the consumer's declaration of its own reading. The present account reads only the selected statements and definitions listed below. | Does not warrant chapter-wide coverage or verification by this account. |
| “explicit constants for the S-unit forms” | Theorems 5.1 and 6.1 bound maximum prime exponents of normalized positive S-integer solutions; each has a fixed finite prime set. | Supported at that narrower, source-attributed scope; not a theorem for arbitrary rational S-units or unspecified forms. |
| “Thm 5.1: $C_2<1.35\cdot10^{36}$” | Theorem 5.1's general formula and $X<C_2$ are present. Printed 108 quotes $X<X_0=1.35\cdot10^{36}$ from the missing end-of-5.2 example. | Literal $C_2<X_0$ display unresolved in this scan. Retain the readable starting-bound quotation with this gap. |
| “for $\{2,\ldots,13\}$, $\delta=1/2$” | Printed 106 specifies exactly $\{2,3,5,7,11,13\}$, the first six primes, for the Chapter 5 example; $x,y>0$, $(x,y)=1$, strict (5.1). | Spell out the six primes; do not read the ellipsis as all integers or an arbitrary prime set. |
| “the finished censuses” | Theorems 5.5 and 6.2 assert exact totals for their distinct objects. Theorems 5.1 and 6.1 supply upper bounds. | Separate census assertions from numerical bounds; none is independently verified here. |
| “Thm 5.5's exactly 605 solutions” | Exactly the coprime ordered pairs in the displayed six-prime $S\times S$ with $0<x-y<\sqrt y$. | Matches the labeled theorem's complete-count assertion, including domain and strict inequality. |
| “in coprime $\{2,\ldots,13\}$-integers” | Positive integers with nonnegative prime exponents; $(x,y)=1$; $S$ includes 1. | Coprimality is essential to the count and to identifying absolute signed valuations with product valuations. |
| “reduced box $\vert ord_2\vert \le42, \vert ord_3\vert \le27$” | First two coordinates of (5.17): $\vert \operatorname{ord}_2(x/y)\vert \le42$, $\vert \operatorname{ord}_3(x/y)\vert \le27$; four further bounds are 18, 15, 12, 11. | Supported as a source-reported necessary search box, not by the theorem's 571-solution presentation box and not as a sufficient condition for being a solution. |
| “Thm 6.1 ($C_8<5.60\cdot10^{27}$)” | Printed 118's example is the **six-prime** set, with normalized $x+y=z$; Theorem 6.1 bounds $m(xyz)$. The $\{2,3,5\}$ example has $3.98\cdot10^{17}$. | Match the constant to its prime set and exponent-size parameter. The numerical quotation is read; its calculation is not checked. |
| “Thm 6.2's complete (2,3,5) tables” | Three ordered prime roles, $x\pm y=wz$, nonnegative exponents, integer $\vert w\vert \le10^6$, $p\nmid w$; Table I gives all $u\ge3$ cases, while $u\le2$ receives separate bounds. | Requires these qualifications. It does not mean a displayed list of every solution counted by the theorem, nor a table for arbitrary three-prime S-integer triples. |
| Terminal “Engines” | The admitted passage ends at this word. | A fragment, not a complete machinery assertion; no continuation is inferred. |

The citation can therefore use these statements as attributed literature
inputs only at the scopes above. Applying them to a Collatz construction
would still require identifying the appropriate fixed-prime objects and
proving every domain, normalization and equation/inequality condition. No
such bridge, orbit conclusion, or consumer proof is supplied by this source
comparison.

## Read and source map

| Printed page(s) | File page(s) | Studied statements or regions |
| --- | --- | --- |
| Title and imprint | 2–3 | Title, author, tract number, publisher, ISBN and 1989 imprint. |
| Contents vii | 6 | Chapter 5–6 section locations; navigation only. |
| 28 | 35 | The $p$-adic expansion definition of $\operatorname{ord}_p$, including the zero convention. |
| 102–103 | 109–110 | Chapter 5 domain, (5.1), prime ordering, coprimality, $X,C_1,C_2$, Theorem 5.1. |
| 106 | 111 | Signed-exponent definitions, six-prime example, algorithm pointer and Theorem 5.2(a) dependency remark. |
| 107 | 112 | Theorem 5.5 and its six small-box bounds; refinement lemma names and pointers only. |
| 108–109 | 113–114 | Omitted-list remark, quoted starting bound, display (5.17) and its stated scope/enumeration role. |
| 114 | 119 | Table III caption and column headers, not rows. |
| 115–117 | 120–122 | Chapter 6 domain, $m$, Section 6.2 constants and dependencies, Theorem 6.1. The slash-grouping gap remains explicit. |
| 118 | 123 | Two numerical Examples; named lemma pointers only, not their arguments. |
| 120 | 125 | Section 6.4 introductory pointer, Theorem 6.2 and following remark. |
| 127–129 | 132–134 | Table I captions, prime-role panels, headers and continuation markers, not rows. |

This is sixteen substantive statement/definition/header pages. Full-page
views exposed neighboring proof text and table entries incidentally; they
are not claimed as studied proofs or checked data. OCR served for navigation;
page images governed the displayed statement comparison. No Chapter 3
implementation, missing page, other edition, or external dependency was
read to supply omitted mathematics.
