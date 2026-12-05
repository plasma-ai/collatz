---
name: heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1
title: "Satz 1 (p. 318): the n ≤ x that fail to drop by a power of x in [log x / log d] steps"
desc: |
  Heppner's Satz 1, read in print: for Hasse's map T with d >= 2,
  gcd(m, d) = 1, any residue system R and m < d^(d/(d-1)), there are
  delta_1, delta_2 > 0 with #{n <= x : T^N(n) >= n x^(-delta_1)} =
  O(x^(1-delta_2)) at N = [log x / log d]. It is Garcia-Tal's
  Proposition 1, whose delta_2 is one minus Heppner's. The proof fixes
  the constants through two free choices and prints no value.
tags: []
sources: []
created: 2026-12-05T06:59:00Z
updated: 2026-12-05T07:08:10Z
---

# Satz 1 (p. 318): the n ≤ x that fail to drop by a power of x in [log x / log d] steps

[[heppner_1978_bemerkung_hasse_syracuse_algorithmus/_index|Source digest]]

***

## Statement

**Source.** E. Heppner, *Eine Bemerkung zum Hasse-Syracuse-Algorithmus*,
Arch. Math. 31 (1978), 317–320, doi:10.1007/BF01226454, in German. The result
is Satz 1 on p. 318, proved on pp. 318–320 through Lemmas 1–4. The print
numbers no display, so a place is given by its page and by the statement it
belongs to. Page numbers are the printed ones; the edition read is identified
on the
[[heppner_1978_bemerkung_hasse_syracuse_algorithmus/_index|source card]].

**Setting** (p. 317). $m$ and $d$ are natural numbers with $d\ge2$ and
$\gcd(m,d)=1$ (the print writes $(m,d)=1$), and $R$ is a complete system of
residues modulo $d$ without the class of 0: one integer from each non-zero
class. Hasse's map is

$$
T(n)=
\begin{cases}
n/d, & n\equiv0 \bmod d,\\
(mn+r)/d, & n\not\equiv0 \bmod d,\ \text{with the } r\in R \text{ for which } mn+r\equiv0 \bmod d,
\end{cases}
$$

with $T^0(n)=n$ and $T^{i+1}(n)=T(T^i(n))$. The print puts no further
condition on $R$, and it does not say that $T$ maps the natural numbers to
themselves: its proof shows $(mn+r)/d>0$ for large $n$ only (p. 319). For
$d=2$, $m=3$ and $R=\{1\}$, $T$ is the map $T_0$ with which the paper opens,
$T_0(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$, from $\mathbb N$ to
$\mathbb N$: the shortcut 3x+1 map.

**Satz 1** (p. 318). If $m<d^{d/(d-1)}$, there are real numbers
$\delta_1,\delta_2>0$ such that, with $N=[\log x/\log d]$,

$$
\#\{\,n\le x:\ T^N(n)\ge n\,x^{-\delta_1}\,\}=O(x^{1-\delta_2}).
$$

So every $n\le x$ outside a set of $O(x^{1-\delta_2})$ numbers has
$T^N(n)<n\,x^{-\delta_1}$ at the one step count $N$.

**Quantifiers, as printed.** The statement holds for every $m$, $d$ and $R$
of the setting with $m<d^{d/(d-1)}$; there is no lower bound on $m$. $n$ runs
over the natural numbers up to $x$. The step count is the single number
$N=[\log x/\log d]$, the integral part, fixed by $x$: the statement is not
about some step or about every step up to $N$. The inequality that defines
the set is weak. The print does not say whether $x$ is real or an integer, and
gives no $x$ from which the bound holds: the $O$ is for $x\to\infty$, and the
proof works for $x\ge x_0(\varepsilon',R)$ (p. 319). The remark after Satz 2
(p. 318) says that the constants $\delta_i$ "werden in Abhängigkeit von $m$
und $d$ im Beweis angegeben", and that $m=d^{d/(d-1)}$ cannot occur because
$\gcd(m,d)=1$.

**The exceptional set.** The statement bounds its size only. The proof
(pp. 319–320) shows more: with $A(n)$ the number of division steps among the
first $N$ steps of $n$, the bound $T^N(n)<n\,x^{-\delta_1}$ holds, for large
$x$, for every $n$ with $x^{7/8}<n\le x$ and $|A(n)-N/d|<\varepsilon N$. The
numbers left out are the $n\le x^{7/8}$ and the $n\le x$ whose count of
division steps is off the mean $N/d$ by $\varepsilon N$ or more, which
Lemma 4 bounds by $O(x^{1-\eta})$.

**The constants.** The print displays no formula and no value for $\delta_1$
or $\delta_2$. What its proof fixes (pp. 319–320) is

- a number $\varepsilon'>0$ with
  $\varepsilon_1=\dfrac{\log d}{\log(m+\varepsilon')}-1+\dfrac1d>0$, which
  exists because $m<d^{d/(d-1)}$;
- a number $\varepsilon$ with
  $0<\varepsilon<\min\bigl(\frac1d(1-\frac1d),\ \frac34-\frac1d,\ \varepsilon_1\bigr)$;
- from these, $K$ with
  $\log K=(1-\frac1d+\varepsilon)\log(m+\varepsilon')-\log d<0$, for which
  $T^N(n)\le nK^N$ outside the exceptional set, and the exponent
  $\eta=\eta(\varepsilon)>0$ of Lemma 4.

The proof ends there ("Hieraus folgt die Behauptung", p. 320). Read off on
this page, and not printed: $\delta_1$ may be any positive number below
$-\log K/\log d$, since $K^N\le K^{-1}x^{\log K/\log d}$; and
$\delta_2=\min(\frac18,\eta)$, where the last line of the proof of Lemma 4
gives $\eta=\varepsilon^2/\bigl(\gamma(1+\varepsilon/\gamma)^2\log d\bigr)$
with $\gamma=\frac2d(1-\frac1d)$. Both exponents depend on $m$ and $d$ alone,
through the two free choices. The threshold $x_0(\varepsilon',R)$, and with it
the constant in the $O$, depends on $R$ as well. A larger $\varepsilon$ raises
$\eta$ and lowers $-\log K/\log d$, so the two constants trade against each
other.

At $(m,d)=(3,2)$ the three bounds on $\varepsilon$ are $\frac14$, $\frac14$
and $\varepsilon_1<\log2/\log3-\frac12\approx0.1309$, and $\gamma=\frac12$.
With $\varepsilon$ just below $0.0993$ and $\varepsilon'$ small, the formulas
above allow $\delta_1=\frac1{20}$ with any $\delta_2$ below about $0.0198$.
This is arithmetic done for this page from those formulas; it is not in the
print and has not been checked by a second reader.

**Satz 2** (p. 318), the mirror statement, has no page of its own: if
$m>d^{d/(d-1)}$ there are $\delta_3,\delta_4>0$ with
$\#\{n\le x: T^N(n)\le n\,x^{\delta_3}\}=O(x^{1-\delta_4})$ at the same $N$.
The print gives it no proof beyond "Mit der gleichen Beweismethode folgt
auch".

**Read depth.** Claims checked: the setting (p. 317), Satz 1, Satz 2 and the
remark (p. 318) were read clause by clause on the page images. The proof of
Satz 1 (pp. 318–320) was read line by line once and is followed step by step
under "Proof pointer"; the steps the print leaves to the reader were filled
in there for the 3x+1 case only. Lemma 3 is quoted by the print from a
textbook that was not read. Nothing here is independently reviewed.

## Against Garcia–Tal's Proposition 1

[[garcia_tal_1999_dossier/_index|Garcia–Tal (1999)]] state the theorem as
their Proposition 1 (Section 1 of their paper; p. 248 by their card), name it
"an important result of Heppner", and for its proof refer the reader to this
paper. Their statement was read in the held transcription of their paper and
compared with the page images of this one.

- **Map.** Garcia–Tal write $H(x)=x/d$ when $d$ divides $x$ and
  $H(x)=(mx-\varphi(mx))/d$ otherwise, where $\varphi(mx)$ is the member of a
  complete system $R_d$ of non-zero residues modulo $d$ that is congruent to
  $mx$. The print adds its residue: $(mn+r)/d$ with $mn+r\equiv0$. The two
  maps agree when $R=-R_d$. For the 3x+1 case Garcia–Tal take
  $R_2=\{0,-1\}$ and the print has $R=\{1\}$; both give
  $(3n+1)/2$ for odd $n$.
- **Parameters.** Garcia–Tal assume $m>d\ge2$, $\gcd(m,d)=1$ and
  $m<d^{d/(d-1)}$. Satz 1 has the last two conditions with $d\ge2$ and no
  lower bound on $m$; its proof reduces to $m>d$ in one word ("offenbar",
  p. 319). The proposition is the narrower statement.
- **Scale and step count.** The proposition takes an integer $k$ and
  $N(k)=\lfloor\log_d k\rfloor$; the print takes $x$ and
  $N=[\log x/\log d]$. These are the same.
- **Exceptional set.** The same set, with the same weak inequality:
  $g(k)=\#\{n\le k: H^{N(k)}(n)\ge n\,k^{-\delta_1}\}$ against
  $\#\{n\le x: T^N(n)\ge n\,x^{-\delta_1}\}$. The first constant is the same
  number in both.
- **Bound, and the second constant.** The print bounds the set by
  $O(x^{1-\delta_2})$ with $\delta_2>0$; the proposition by $O(k^{\delta_2})$
  with $\delta_2<1$. The proposition's $\delta_2$ is one minus Heppner's.
- **Ranges.** The print has "reelle Zahlen $\delta_1,\delta_2>0$"; the
  proposition has both constants in $(0,1)$. Nothing is lost: lowering
  Heppner's $\delta_1$ shrinks the set and lowering his $\delta_2$ weakens the
  bound, so both may be taken below 1, and then the proposition's $\delta_2$
  lies in $(0,1)$ too.
- **Dependence.** The proposition writes $\delta_i=\delta_i(m,d)$. That is the
  print's remark, and the proof bears it out for the two exponents. The
  constant in the $O$, about which the proposition is silent, depends on the
  residue system too.
- **Values.** Neither paper gives a value. Garcia–Tal say so of the exponent
  they derive from it ("we do not have an estimate for $c_0$ in this case",
  their introduction).
- **Use.** Garcia–Tal's Proposition 2 uses the complement of the set:
  $H^{N(k)}(s)<s\,k^{-\delta_1}\le k^{1-\delta_1}$ for every $s\le k$ outside
  $g(k)$ numbers. Their Theorem 1 then needs $\delta_1>0$ and their
  $\delta_2<1$, which is Heppner's $\delta_2>0$. Satz 1 gives each of these.

So the print supports Proposition 1 as Garcia–Tal state it and use it. The
proposition is Satz 1 restricted to $m>d$, with the residue system negated
and the second constant replaced by its complement to 1.

[[lagarias_1985_generalizations/_index|Lagarias (1985)]] restates both
theorems as his Theorem Q (read in the held transcription only). It differs
from the print in two places: its map is $(mn-r)/d$ with $mn\equiv r$ and the
representatives fixed by $r_i\equiv i \bmod d$, and its two sets are defined
by strict inequalities, $U^{(N)}(n)>n\,x^{-\delta_1}$ and
$U^{(N)}(n)<n\,x^{\delta_3}$, where the print has weak ones.

## Proof pointer

Pp. 318–320, in five steps.

1. **Lemma 1** (p. 318). If $n=n'+l\,d^N$ with $N\ge1$, then
   $T(n)=T(n')+m^{\alpha}\,l\,d^{N-1}$ with $\alpha\in\{0,1\}$. The print says
   that this follows at once from the definition: $n$ and $n'$ lie in one
   class modulo $d$, so the same branch and the same $r$ apply, with
   $\alpha=0$ on the division branch and $\alpha=1$ on the other.
2. **Lemma 2** (p. 318). Put $a_i(n)=T^{i-1}(n) \bmod d$ for $1\le i\le N$.
   Then $a_i(n)=a_i(n')$ for all these $i$ exactly when
   $n\equiv n' \bmod d^N$. One direction iterates Lemma 1. For the other, if
   $n=n'+l\,d^k$ with $k<N$ and $d\nmid l$, Lemma 1 gives
   $T^k(n)=T^k(n')+l\,m^{\beta}$, and $\gcd(m,d)=1$ makes the two residues at
   step $k+1$ differ. What the proof then uses, and the print does not state,
   is the consequence: $n \bmod d^N\mapsto(a_1(n),\ldots,a_N(n))$ is a
   bijection onto the $d^N$ residue vectors. For $d=2$ this is the bijection
   between residues modulo $2^N$ and parity vectors of length $N$.
3. **Lemma 3** (pp. 318–319), quoted from Rényi's
   *Wahrscheinlichkeitsrechnung* (Kap. VII, § 4, Satz 2) and not proved: for
   the relative frequency $\zeta_N$ of an event of probability $p$ in $N$
   independent trials, $q=1-p$ and $0<\varepsilon\le pq$,
   $P(|\zeta_N-p|\ge\varepsilon)\le2\exp\bigl(-N\varepsilon^2/(2pq(1+\varepsilon/(2pq))^2)\bigr)$.
   The paper's opening calls it Bernstein's sharpening of Chebyshev's
   inequality.
4. **Lemma 4** (p. 319). Let $A(n)$ be the number of $i\le N$ with
   $a_i(n)\equiv0$, the division steps among the first $N$. For
   $0<\varepsilon\le\frac1d(1-\frac1d)$ there is $\eta(\varepsilon)>0$ with
   $\#\{n\le x:|A(n)-N/d|\ge\varepsilon N\}=O(x^{1-\eta})$. Since
   $x<d^{N+1}$, the $n\le x$ lie in at most $d$ blocks of $d^N$ consecutive
   integers; over one block the bijection of step 2 makes $A(n)$ a binomial
   count with $p=1/d$, and Lemma 3 bounds its tail.
5. **The estimate** (pp. 319–320). Leave out the $n$ of Lemma 4 and the
   $n<x^{7/8}$, and assume $m>d$. When $1/d+\varepsilon\le\frac34$, every
   iterate up to step $N$ satisfies
   $T^k(n)\ge x^{7/8}d^{-N(1/d+\varepsilon)}\ge x^{1/8}/d$. For values that
   large and $x\ge x_0(\varepsilon',R)$, a step that does not divide
   multiplies by at most $(m+\varepsilon')/d$. There are fewer than
   $N(1-\frac1d+\varepsilon)$ such steps and more than
   $N(\frac1d-\varepsilon)$ divisions, so $T^N(n)\le nK^N$ with $K<1$ by the
   choice $\varepsilon<\varepsilon_1$.

**What the print leaves to the reader.** The bijection in step 2; the
reduction to $m>d$ and to $n\ge x^{7/8}$ ("offenbar", p. 319); the lower
bound in step 5, which needs that a step that does not divide never lowers
the value; and the passage from $T^N(n)\le nK^N$ to the two exponents. For
the 3x+1 case, $(m,d,R)=(3,2,\{1\})$, each was filled in for this page:
$m>d$ holds; $(3n+1)/2>n$ for every $n$, so the value falls only at the
fewer than $N(\frac12+\varepsilon)$ halvings and stays at least
$x^{7/8}2^{-3N/4}\ge x^{1/8}$; $(3y+1)/2\le(3+\varepsilon')y/2$ for
$y\ge1/\varepsilon'$; and the exponents are as read off under "The
constants". For other $m$, $d$, $R$ these steps were read and not worked
through. Satz 2 was not worked through at all.

## Dependencies

Within the paper: Lemmas 1, 2 and 4. Outside it: the inequality of Lemma 3,
which the print cites as [4], A. Rényi, *Wahrscheinlichkeitsrechnung*, Berlin
1977, Kap. VII, § 4, Satz 2. That book has no card here and was not read; the
inequality is used as the print quotes it.

## Bears on

- [[garcia_tal_1999_dossier/_index|Garcia–Tal's Proposition 1]] is this
  theorem, imported by citation; the section above gives the dictionary.
  Their window bound, display (6), takes its constants $\delta_1$ and
  $g(k)=O(k^{\delta_2})$ from it.
- [[../wiki/theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926's value-tail rate]]
  uses Garcia–Tal's display (6) at $m=3$, $d=2$ with constants that are
  only said to exist. Through Proposition 1 that existence is Satz 1 at
  $(m,d,R)=(3,2,\{1\})$, where $3<2^2$. L926 claims no value of the
  constants, and the print gives none.
- [[../wiki/theory/spine_potential/L683_garcia_tal_floor/_index|L683's FLOOR]]
  does not consume this theorem: its census of the classical case, with
  $(\delta_1,\delta_2)=(\frac1{20},\frac{199}{200})$ in Garcia–Tal's
  normalization, stands in for Proposition 1. That pair is
  $(\frac1{20},\frac1{200})$ in the print's normalization. By the index of
  its evidence, the census counts words against residues and bounds a
  binomial tail, which is the shape of the print's Lemmas 2 to 4 at $d=2$.
- [[../wiki/theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980's occupation exponent]]
  puts an exact class count in the place of the same input and does not
  consume this theorem.

Cautions for a consumer. The step count is tied to the scale: $N$ is
$[\log x/\log d]$ for the same $x$ that bounds $n$. The statement counts
exceptions and says nothing about any one $n$. The constants exist for each
$(m,d)$ and are not uniform in $(m,d)$; the $O$ constant also depends on $R$.
No value is printed.
