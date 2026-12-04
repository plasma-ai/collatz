---
name: research/g0_cycles/second_cycle_density_criteria/cycle_word_reports
title: A label barrier, a return count and a digit count for cycle words
desc: |
  Three reports on the exponent words of positive cycles, none derived
  here. A barrier: on a family of words with no integer cycle, no closed
  path of the digit graph with bounded laps and with labels bounded by a
  multiple of the least numerator carries an interior mark. A bound
  H_C(Y)^3 <= 16 q n^2 on the low odd elements of one least period
  that follow a string of unit exponents. A count of digit vectors by
  residue, which restates L526. Second readers judged the first two.
tags: []
sources: []
created: 2026-12-04T02:04:25Z
updated: 2026-12-04T02:04:25Z
---

# A label barrier, a return count and a digit count for cycle words

[[research/g0_cycles/second_cycle_density_criteria/_index|..]]

***

**This page records three reports on the exponent words of positive
cycles: a barrier for one kind of certificate that a word has no
integer cycle, a bound on a count of low odd elements that every
integer cycle must meet, and a count of digit vectors that restates
L526.** None is derived here and none has a tier.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 is the statement that the only positive cycle of the shortcut map is $\{1,2\}$; its card has it open]],
and nothing on this page changes that. The three reports come from the
outside work that gave
[[research/g0_cycles/second_cycle_density_criteria/_index|the three density criteria of the parent page]].
Each has its statement, its argument and its standing. A second reader
judged the first report correct. Another second reader repaired the
statement of the second report and judged it correct in that form. No
one has judged the third.

## Words and their cycles

$T$ is the shortcut map of the parent page: $T(x)=x/2$ for even $x$
and $T(x)=(3x+1)/2$ for odd $x$. It extends to the rationals with odd
denominator, where $x$ is even or odd as its numerator in lowest terms
is.

A **word** is a list $e_0,\dots,e_{K-1}$ of positive integers, with
$K\ge1$. The indices of a word are read modulo $K$. Put

$$
n=e_0+\dots+e_{K-1},\qquad\Delta=2^n-3^K .
$$

**Throughout, $\Delta>0$.** $\Delta$ is prime to 6. A word is
**primitive** when it is not a shorter word repeated.

**The cycle of a word.** The $K$ equations $2^{e_i}x_{i+1}=3x_i+1$
have exactly one solution, $x_i=R_i/\Delta$, where

$$
R_0=\sum_{j=0}^{K-1}3^{K-1-j}\,2^{e_0+\dots+e_{j-1}}
$$

and $R_i$ is the same sum for the word read from $e_i$ on. The $R_i$
are odd positive integers, the **raw numerators**, and

$$
2^{e_i}R_{i+1}=3R_i+\Delta .      \tag{1}
$$

So each $x_i$ is positive and odd, and $T$ takes $x_i$ to $x_{i+1}$ in
exactly $e_i$ steps. The $x_i$ are the odd elements, in order, of a
periodic orbit of $T$ on the rationals, with $n$ steps in all. For a
primitive word they are distinct.

**The reduced denominator.** Put $G=\gcd(\Delta,R_0)$ and
$q=\Delta/G$. By (1), $\gcd(\Delta,R_i)$ divides $2^{e_i}R_{i+1}$; it
is odd, so it divides $\gcd(\Delta,R_{i+1})$. Around the cycle, all
these numbers are equal to $G$. So every $x_i$ has the denominator $q$
in lowest terms, and the integers $X_i=R_i/G=q\,x_i$ are prime to $q$
and satisfy $2^{e_i}X_{i+1}=3X_i+q$. They are the odd elements of a
cycle of the map $T_q$ on the positive integers, where $T_q(x)=x/2$
for even $x$ and $T_q(x)=(3x+q)/2$ for odd $x$. Here $q$ is prime to 6,
and $T_1=T$.

**Integer cycles.** The word **has an integer cycle** when $q=1$, that
is when $\Delta$ divides $R_0$. Then the $x_i$ are the odd elements of
a positive cycle of $T$, and every positive cycle of $T$ comes from a
primitive word in this way. The cycle $\{1,2\}$ has the word $(2)$. So
L526 says that $q>1$ for every word that is not $(2)$ repeated.

**Circuits and margin.** $m$ is the number of $i$ with $e_i\ge2$. For
a primitive word it is the number of maximal runs of consecutive odd
elements of the cycle, which is the number of circuits in the sense of
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0), which excludes at most 98 circuits on published statements]].
The **margin** of the word is $n-K\log_23$. It is positive.

## Report 1. A barrier for certificates with bounded laps and labels

### The digit graph

Fix a word and put $s=\min_iR_i$. For each $i$ modulo $K$, the
**states of phase $i$** are the residues modulo $R_i$, and the residue
0 is the **top** of the phase. The **digit graph** of the word has
these states as its vertices. Its edges go from phase $i$ to phase
$i+1$ and are of two kinds:

- an **ordinary edge** for each integer $z$ with $1\le z\le3R_i$,
  called its **label**, from the residue of $z$ modulo $R_i$ to the
  residue of $z$ modulo $R_{i+1}$;
- a **mark** for each integer $c$ with $1\le c\le\Delta$, called its
  **charge**, from the top of phase $i$ to the residue of $c-\Delta$
  modulo $R_{i+1}$.

Three ordinary edges leave each state, one for each ternary digit. By
(1), $3R_i+c$ and $c-\Delta$ are equal modulo $R_{i+1}$. So the
ordinary edges and the marks of phase $i$ end at the residues of the
integers $1,2,\dots,2^{e_i}R_{i+1}$, and each state of phase $i+1$ is
the end of $2^{e_i}$ edges, one for each string of $e_i$ binary
digits. The marks are the $\Delta$ edges by which the binary side
exceeds the ternary side.

A **closed path of $\ell$ laps** is a closed walk of $\ell K$ edges.
It passes each phase $\ell$ times. A mark is **interior** when its
charge is less than $\Delta$. The mark of charge $\Delta$ goes from a
top to a top.

**What an interior mark shows.** Suppose $\Delta<s$. A word with an
integer cycle other than $\{1,2\}$ has $\Delta<s$, because every $x_i$
is then at least 3. Under $\Delta<s$:

- if a closed path contains an interior mark, then $q>1$; this is the
  identity (2) below, since at $q=1$ every $R_i$ is a multiple of
  $\Delta$;
- if $q>1$, some closed path contains an interior mark, with every
  label at most $3s$; this is the last part of the argument below.

So an interior mark on a closed path is a certificate that the word
has no integer cycle, and every such word with $\Delta<s$ has one. The
report is that the laps and the labels of this certificate cannot both
be bounded.

### Statement

**Report.** Let $\lambda\ge3$ be real and $\ell\ge1$ an integer. There
are primitive words, with $K$ as large as wanted, that have these
three properties.

- (i) $\Delta<s$ and $q\ge\sqrt\Delta$. So $q>1$, the $X_i$ are a
  positive cycle of $T_q$ with $q$ prime to 6, and the word has no
  integer cycle.
- (ii) No closed path of at most $\ell$ laps whose labels are all at
  most $\lambda s$ contains an interior mark. The path may contain
  other marks.
- (iii) The margin lies between $1/K$ and $4/K$, the ratio $s/\Delta$
  is at least $K/8$, and $m/K$ tends to $1/2$ as $K$ grows.

Two rates come with it. On these words, for a fixed $\lambda$, a
closed path with an interior mark and labels at most $\lambda s$ has
at least a constant times $K$ laps. For a fixed $\ell$, such a path of
at most $\ell$ laps needs $\lambda$ at least a constant times
$(K/\ln K)^{\ln(3/2)/\ln3}$. The exponent is $0.369...$.

### The identity that an interior mark forces

Let a word have $\Delta<s$. Let a closed path of at most $\ell$ laps,
with labels at most $\lambda s$, contain a mark of charge $c<\Delta$.
Put $d=\Delta-c$, so $0<d<\Delta$. The mark ends at the residue of
$-d$, which is not a top, because $d<\Delta<s$. Follow the path from
there to the start of its next mark, which may be the same mark one
traversal later. This stretch has ordinary edges only, with labels
$z_1,\dots,z_t$ in order, $t\ge1$. It passes $t+1$ phases, its two
ends included. The closed path has at most $\ell K$ edges and one of
them is the mark, so $t+1\le\ell K$. The phases passed are
consecutive, so each phase is passed at most $\ell$ times. Now

$$
d=(z_1+d)+\sum_{u=1}^{t-1}(z_{u+1}-z_u)-z_t .
$$

Each of the $t+1$ terms is a multiple of the numerator of the phase at
which it is read. The term $z_1+d$ is read at the first phase, where
the stretch starts at the residue of $-d$. The term $z_{u+1}-z_u$ is
read at the phase between two edges, where one state is the end of
the first edge and the start of the second. The term $z_t$ is read at
the last phase, where the stretch ends at a top. So

$$
d=\sum_vb_vR_{(v)},      \tag{2}
$$

where $v$ runs over the passages of the stretch through a phase,
$R_{(v)}$ is the numerator of the phase passed, and the $b_v$ are
integers. The terms are bounded: $0<z_1+d<\lambda s+\Delta$,
$|z_{u+1}-z_u|<\lambda s$ and $0<z_t\le\lambda s$. Every $R_i$ is at
least $s$, and $s>\Delta$. Hence

$$
|b_v|<\lambda+1,\qquad b_v\ne0\ \text{only if}\ R_{(v)}<\lambda s+\Delta .      \tag{3}
$$

The identity (2) uses no bound on the labels. At $q=1$ every $R_i$ is
a multiple of $\Delta$, and (2) would make $d$ a multiple of $\Delta$.
So a word with $\Delta<s$ and an integer cycle has no interior mark on
any closed path.

### The words

Write $\theta=\log_23$.

**The counts.** Let $p/k$ be a convergent of $\theta$ that is above
$\theta$, and put $\varepsilon=k(p-k\theta)$, so $0<\varepsilon<1$.
Put $\mu=\lceil\varepsilon^{-1/2}\rceil$, $K=\mu k$ and $n=\mu p$.
Then $K(n-K\theta)=\mu^2\varepsilon$, which lies in $[1,4)$. There are
infinitely many such convergents, so $K$ is as large as wanted.

**The exponents.** Let $D=\lfloor\log_2K\rfloor-6$, for $K$ large. Put
$e_i=1$ for $0\le i<D$. For $D\le i\le K-2$ let the $e_i$ alternate
$2,1,2,1,\dots$, beginning with 2. Let $e_{K-1}$ make the sum $n$. The
exponents before the last sum to at most $3K/2$, and $n>K\theta$ with
$\theta>3/2$, so $e_{K-1}$ grows with $K$. It is then larger than every
other exponent, and the word is primitive. Its number of circuits is
$m=1+\lceil(K-1-D)/2\rceil$. A second word is made by exchanging the
pair $(e_{D+1},e_{D+2})=(1,2)$ for $(2,1)$. It is primitive with the
same $m$.

**The sizes.** Write $S=R_0$ and $a_j=e_0+\dots+e_{j-1}$, so that
$S/3^K=\frac13\sum_{j<K}2^{a_j}/3^j$. For $j\le D$, $a_j=j$, and the
terms with $j<D$ sum to $1-(2/3)^D$. From $j=D$ on, two steps multiply
a term by $8/9$, and these terms sum to at most $7(2/3)^D$. The
exchange raises $a_{D+2}$ by one and no other $a_j$. So $S/3^K$ tends
to 1 for both words. And $\Delta/3^K=2^{n-K\theta}-1$ lies between
$(\ln2)/K$ and $4/K$. Hence $S/\Delta$ is of the order of $K$, and
$S/\Delta\ge K/8$ for large $K$.

**The denominator.** The numerators $S$ of the two words differ by
$2^{a_{D+2}}3^{K-D-3}$, which is prime to $\Delta$. So the two values
of $G$ are coprime divisors of $\Delta$, and their product is at most
$\Delta$. One of the two words has $G\le\sqrt\Delta$, that is
$q\ge\sqrt\Delta$. Take that word.

**The numerators of the phases.** For $0\le j\le D$, (1) with exponents
1 gives

$$
R_j=(S+\Delta)(3/2)^j-\Delta .      \tag{4}
$$

For $j\ge D$, dropping $\Delta$ in (1) gives $R_j\ge S\,3^j/2^{a_j}$.
For the first word at $j=D+u$ this bound is
$S\,(3/2)^D(9/8)^{\lfloor u/2\rfloor}(3/4)^{u\bmod2}$, and the exchange
costs at most a factor 2. So $R_j\ge\frac38(3/2)^DS$ for
$D\le j\le K-1$. For large $K$ this has two consequences. First,
$s=S$, so $\Delta<s$ and $s/\Delta\ge K/8$. Second, every phase with
$R_j<\lambda s+\Delta$ has $j<D$, and then by (4)

$$
j\le J=\lfloor\log_{3/2}(\lambda+1)\rfloor .
$$

These are (i) and (iii).

### The obstruction

Take one of these words, with $K$ large, and suppose that a closed
path as in (ii) has an interior mark. By (3), only the phases $j\le J$
have $b_v\ne0$ in (2). Add the $b_v$ of each phase $j$ into one integer
$b_j$. Each phase is passed at most $\ell$ times, so
$|b_j|\le\ell\lceil\lambda+1\rceil$. With (4),

$$
d=(s+\Delta)A-\Delta B,\qquad A=\sum_{j\le J}b_j(3/2)^j,\qquad B=\sum_{j\le J}b_j .
$$

Here $2^JA$ is an integer and
$|B|\le\ell(J+1)\lceil\lambda+1\rceil$. If $A=0$, then $d=-\Delta B$
is a multiple of $\Delta$, against $0<d<\Delta$. Otherwise
$|A|\ge2^{-J}$, and $(s+\Delta)|A|=|d+\Delta B|<\Delta(1+|B|)$. So

$$
\frac{s/\Delta+1}{2^J}<1+\ell(J+1)\lceil\lambda+1\rceil .      \tag{5}
$$

The right side does not depend on $K$, and the left side is at least
$K/2^{J+3}$. So (5) fails for large $K$, which is (ii).

The two rates are (5) read in two ways. With $\lambda$ fixed, (5)
gives $\ell\ge cK$ for a $c>0$ that depends on $\lambda$. With $\ell$
fixed, use $2^J\le(\lambda+1)^{\ln2/\ln(3/2)}$ and that $J+1$ is of the
order of $\ln(\lambda+1)$. Then (5) bounds $K$ by a constant times
$\ell\,(\lambda+1)^{\ln3/\ln(3/2)}\ln(\lambda+1)$. This holds as long
as the phases $j\ge D$ are out of reach. They come into reach only when
$\lambda+1$ exceeds $\frac38(3/2)^D$, which is of the order of
$K^{\log_2(3/2)}$, a larger power of $K$.

### A path when the laps are not bounded

Let a word have $\Delta<s$ and $q>1$. Then $K\ge2$, because the word
with $K=1$ has $R_0=1$. Rotate the word so that $R_0=s$, and put
$M=R_1$. By (1), $2^{e_0}M=3s+\Delta<4s$, and $M\ge s$. So $e_0=1$,
$2M=3s+\Delta$ and $M<2s$. Since $s$ is odd,
$\gcd(M,s)=\gcd(3s+\Delta,s)=\gcd(\Delta,s)=G$.

*A lap that adds $M$.* Let the path be at the residue of $z$ at phase
0, with $1\le z\le s$. Take the label $z$ on the first edge and the
label $z+M$ on every later edge of the lap. This is allowed: at phase
1 the two labels are equal modulo $M$, and $z+M<3s$. The lap ends at
the residue of $z+M$ modulo $s$.

*The path.* Start at the top of phase 0 and take the mark of charge
$\Delta-G$. It is interior, because $G<\Delta$. It ends at the residue
of $-G$ modulo $M$. Take the label $M-G$ on every later edge of the
lap. The lap ends at the residue of $M-G$ modulo $s$, which is a
multiple of $G$. The laps that add $M$ reach every multiple of $G$
modulo $s$. So at most $s/G-1$ of them bring the path back to the top
of phase 0. The closed path has one mark, which is interior, labels
below $3s$, and at most $s/G$ laps.

This path is built from $G$, that is from the conclusion $q>1$.

### Reported data

The figures below come from computations that are not in the
repository. They were not rerun here.

**Three small cycles.** Take the graph made in the same way from the
$X_i$ and $q$, and a closed path of one lap with one mark, which is
interior. The least bound on its labels is 49 for the cycle of $T_5$
through 19, where three times the least $X_i$ is 57. It is 640 for
the cycle of $T_5$ through 187, where three times the least $X_i$ is
561. It is 26677, seven times the least $X_i$, for the cycle of
$T_{29}$ through 3811. The working text has the last two figures, and
for the first that 57 suffices. The second reader found all three by a
search of its own. For the first, the mark of charge 4 at the phase of
49, then the labels 18 and 49, close the lap.

**Three words of the family.** The second reader computed three words
of the family. Its search found no stretch from an interior mark to a top
within six laps with labels at most $7s$, and none within twenty laps
with labels at most $3s$. The last column is the least number of laps
that (5) allows at $\lambda=3$, where $J=3$.

| $K$ | $n$ | $m$ | bits of $q$ | integer part of $s/\Delta$ | laps, at least |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 14,271 | 22,619 | 7,133 | 22,606 | 12,806 | 100 |
| 31,202 | 49,454 | 15,598 | 49,440 | 33,913 | 265 |
| 158,670 | 251,486 | 79,330 | 251,469 | 146,366 | 1,144 |

### Standing of Report 1

*Report, not derived here.* The statement and its argument are from a
working text of the outside work. A second reader, another session of
the same model family, read that text with the task of finding an
error. It judged the statement correct, in the form of (i) to (iii)
with the closing sentence on the path at unbounded laps. It judged each
part of the argument correct as written: the identity (2) with its
bounds, the words and their sizes, the obstruction (5) with the two
rates, and the path at unbounded laps. It recomputed the constants and
ran the search reported above. It asked for no repair of this
argument. Its one repair in this part of the text is to a remark on
periodic 2-adic points, which the argument does not use. The reader is
not independent of the writer. No record of the reading is filed, and
nothing here has a tier.

The reader added the first bullet under "What an interior mark
shows", and with it the equivalence: for $\Delta<s$, some closed path
has an interior mark exactly when $q>1$.

The second reader of Report 2 read this report's statement, its words
and its controls in order to test Report 2, and did not judge this
report.

### What Report 1 does not give

- **Nothing about a cycle of $T$.** The words of the family are
  rational cycles with $q>1$. No integer cycle is built or excluded.
- **No barrier at unbounded laps.** Every word with $\Delta<s$ and
  $q>1$ has the path above, with labels below $3s$. That path uses
  $q>1$. A proof of L526 on this route would need an interior mark
  that is forced without that assumption, and this page has none.
- **No barrier for labels that grow with the phase.** The labels
  $1\le z\le3R_i$ of each phase stay available. The report bounds them
  by a multiple of the least numerator $s$ only.

## Report 2. Low odd elements after a string of unit exponents

### Statement

Let a positive cycle of $T$ on the rationals with odd denominator be
given, and let $n$ be its **least** period. List its $K$ odd elements
once, in cyclic order, as $x_0,\dots,x_{K-1}$, and let $e_i$ be the
number of steps of $T$ from $x_i$ to $x_{i+1}$. In the terms of this
page, $e_0,\dots,e_{K-1}$ is a primitive word and the $x_i$ are its
cycle, with the common denominator $q$ and the numerators
$X_i=q\,x_i$. Indices are read modulo $K$.

For each $i$ let $j_i$ be the greatest integer $j\ge0$ such that
$e_{i-2-t}=1$ for every integer $t$ with $1\le t\le j$. So $j_i$ is
the number of consecutive exponents equal to 1 that end just before
the pair $e_{i-2},e_{i-1}$. Some exponent is at least 2, because
$n>K$, so $0\le j_i\le K-1$. The stretch from $x_{i-2-j_i}$ to $x_i$
has $j_i+2$ exponents and may be longer than one turn of the cycle.
When $K=1$ the pair is the one exponent taken twice. For every real
$Y$ put

$$
H_C(Y)=\#\{\,i\in\{0,\dots,K-1\}:\ x_i\le Y\le3^{j_i+2}\,\}.
$$

The subscript $C$ stands for the cycle. Both ends of the interval
$[x_i,3^{j_i+2}]$ are included. An odd element $x_i$ is counted when
it is at most $Y$ and comes two odd steps after a string of at least
$\log_3Y-2$ exponents equal to 1. The two exponents in between are
free.

**Report.** For every such cycle and every real $Y$,

$$
H_C(Y)^3\le16\,q\,n^2 .      \tag{6}
$$

For every positive integer cycle, the cycle $\{1,2\}$ included, and
every real $Y$,

$$
H_C(Y)^3\le64\,K^2,\qquad H_C(Y)\le4K^{2/3}.      \tag{7}
$$

So a primitive word with $H_C(Y)>4K^{2/3}$ at one $Y$ has no integer
cycle. There is no threshold on $K$ and no condition on $m$.

To test every $Y$ on one cycle it is enough to test the values
$Y=x_i$: if some $i$ are counted at $Y$, the greatest $x_i$ among them
counts them all.

### Why one least period, and why the factor q

**The count is over one least period, each odd element once.** Counted
over the visits of a longer traversal, the bound is false. Traverse
the cycle $\{1,2\}$ 65 times and count visits. There are 65 visits to
1 in 130 steps, every exponent is 2, every $j_i$ is 0, and every visit
has $1\le1\le9$. The count at $Y=1$ would be 65, and $65^3=274625$ is
more than $270400=16\cdot130^2=64\cdot65^2$. All 65 visits have the
same numerator and the same pair of exponents. What fails is the step
of the argument that needs distinct numerators.
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 (tier 1) states its cycle equation for a traversal whose period need not be the least]],
so the condition must be stated.

**The factor $q$ cannot be dropped.** Take the word of 64 exponents 2
followed by one exponent 3, so $K=65$ and $n=131$. It is primitive,
because the exponent 3 occurs once. Its numerator is
$R_0=4^{65}-3^{65}$ and $\Delta=2\cdot4^{65}-3^{65}$. These are
coprime, so $q=\Delta$. Then $x_0<1$, and a step with exponent 2 takes
an $x$ between 0 and 1 to $(3x+1)/4$, again between 0 and 1. So all 65
odd elements are below 1, and all are counted at $Y=1$. Thus
$H_C(1)=65$, while $16n^2=274576$ is less than $65^3=274625$.

Both examples are the second reader's. Their arithmetic was checked
again, exactly, for this page.

### Argument

The argument given here is the second reader's. That reader was not
given the original write-up and wrote the argument anew. It has the
same steps as the argument of the original write-up, with one
difference, in step 3. The original takes the modulus
$3^{\lceil\log_3Y\rceil}$, which needs $Y\ge1$. The reader takes the
least $3^{j_i+2}$ among the counted $i$, which serves every real $Y$.
No second reader has read the lines of the original write-up. The
argument uses no published estimate.

*1. The cycle.* A positive cycle has an odd element, because halving
alone does not bring a positive number back. By "Words and their
cycles", $\Delta>0$, the reduced denominator $q$ is common to the
$x_i$ and prime to 6, and the
$X_i=q\,x_i$ are positive integers with $2^{e_i}X_{i+1}=3X_i+q$.
[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6 (tier 0), clauses (i) to (iii), has the rational cycle of a parity word, with its formula]].
The $X_i$ are distinct, because the $K$ odd elements of one least
period are distinct.

*2. The identity of a pair.* Fix $i$ and write $j=j_i$, $a=e_{i-2}$,
$b=e_{i-1}$ and $s=i-j-2$. The $j$ exponents 1 are
$e_s,\dots,e_{i-3}$; there are none when $j=0$. At an exponent 1 the
equation reads $X_{u+1}+q=\frac32(X_u+q)$. So
$2^j(X_{i-2}+q)=3^j(X_s+q)$. The next two steps give
$2^{a+b}X_i=9X_{i-2}+(3+2^a)\,q$. Together,

$$
2^j\bigl(2^{a+b}X_i-(2^a-6)\,q\bigr)=3^{j+2}(X_s+q),
$$

so $2^{a+b}X_i$ and $(2^a-6)\,q$ are equal modulo $3^{j+2}$. The
exponent in $2^a-6$ is the first of the pair.

*3. At most $q$ counted elements for each pair.* Write $H=H_C(Y)$. If
$H=0$ there is nothing to show. Otherwise let $P$ be the least of the
numbers $3^{j_i+2}$ over the counted $i$. Every counted $i$ has
$Y\le P$, so $0<X_i\le qY\le qP$, and its congruence holds modulo $P$.
Since $2^{a+b}$ is invertible modulo $P$, each ordered pair $(a,b)$
gives one class modulo $P$ for $X_i$. Exactly $q$ integers of
$(0,qP]$ lie in a class. The $X_i$ are distinct, because the period is
least. So at most $q$ of the counted $i$ have a given pair.

*4. Few pairs.* Over all $K$ indices the sum of $a+b$ is $2n$, so over
the counted $i$ it is at most $2n$. Hence at least $H/2$ of the
counted $i$ have $a+b\le4n/H$. Otherwise more than $H/2$ of them would
have $a+b>4n/H$, and their sum would exceed $2n$. Put
$t=\lfloor4n/H\rfloor$. The ordered pairs of positive integers with
sum at most $t$ number $t(t-1)/2$. So

$$
\frac H2\le q\,\frac{t(t-1)}2\le\frac q2\Bigl(\frac{4n}H\Bigr)^2,
$$

which is (6).

*5. Integer cycles.* The product of the $K$ equations is
$2^n=\prod_i(3+1/x_i)$, which is
[[theory/g0_cycles/L3_cycle_product_identity/_index|the product identity of L3 (tier 0)]].
For positive integers $x_i$ the product is at most $4^K$, so
$n\le2K$, and (6) with $q=1$ gives (7).

### Two more consequences in the original write-up

The original write-up draws two more consequences from (6). No second
reader has read them. Each follows from the steps above in a few
lines.

- **The denominator.** If $H_C(Y)\ge K^\beta$ at one $Y$, with
  $2/3<\beta\le1$ and $K\ge2$, then $q$ is at least
  $K^{3\beta-2}/(16\,(\log_2(K+3))^2)$. The original states this with
  an unnamed constant. The reason: $x_i\ge1/q$, so $2^n\le(3+q)^K$.
  If $q\le K$, then $n\le K\log_2(K+3)$ and (6) gives the bound. If
  $q>K$, the bound holds because $K^{3\beta-2}\le K$.
- **Any interval.** For real $L\ge0$ and $Y\ge1$, (6) holds for the
  number of $i$ with $L<x_i\le L+Y$ and $Y\le3^{j_i+2}$ in the place
  of $H_C(Y)$. The reason: in step 3 the $X_i$ of the counted $i$ lie
  in an interval of length $qY\le qP$ that is closed on one side only,
  and such an interval holds at most $q$ integers of each class
  modulo $P$.

### What the bound excludes

The bound does not show that any rational cycle fails to exist. A
reading of that kind is false. What can be said is this.
**Infinitely many primitive words, each a positive rational cycle,
fail the integer bound (7) at some $Y$, while they pass the numerical
conditions of three claims on file. The bound (6), with its factor
$q$, holds for every one of them.** The three claims are
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0), on two consecutive runs and on the cycles with at most 98 circuits]],
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), on the fast crossings of the bit height and on the number of circuits of a cycle]]
and
[[theory/g0_cycles/L13552_low_head_return_count/_index|L13552 (tier 0, conditional on a published theorem), on the odd elements of a cycle whose next run starts low]].
They are statements about integer orbits. The comparison tests their
inequalities on rational cycles.

The family that shows this is the second reader's. It is not the
family of the original write-up, which has its own section below.

*The counts.* Take $K$ and $n$ as in "The counts" of Report 1, so the
margin $n-K\theta$ lies between $1/K$ and $4/K$. Put
$\nu=1-3^K/2^n$. Then $1/(2K)\le\nu\le4/K$.

*The word.* Let $d\ge2$ be the least integer with
$d\,(3^d-1)\,\nu\ge3K$. For large $K$,
$d\le\lceil\log_3(6K^2+1)\rceil$. Put $m=\lfloor K/d\rfloor-1$ and
$r=K-md$. For large $K$, $0<r<m$. The cycle has $m$ runs of
consecutive odd elements: first $r$ runs of $d+1$ odd elements, then
$m-r$ runs of $d$. A run of $D$ odd elements that begins after $S$ odd
elements is given $B=\lfloor n(S+D)/K\rfloor-\lfloor nS/K\rfloor$
steps of $T$. Its exponents are $D-1$ ones and then $1+g$, where
$g=B-D\ge1$. The word has $K$ exponents, with the sum $n$, and $m$
circuits. Around the cycle the length of the runs changes from $d$ to
$d+1$ once, so the word is primitive.

*The heads.* The **head** of a run is its first odd element. Let $w$
and $w'$ be the heads of two successive runs, the first with $D$ odd
elements and $B$ steps, and put $\lambda=3^D/2^B$. Then

$$
w'=\lambda\,(w+1)-2^{-g}=\lambda\,w+\lambda\,\bigl(1-(2/3)^D\bigr).
$$

Over a stretch of whole runs within one turn of the cycle, with $U$
odd elements, the number of steps differs from $nU/K$ by less than 1.
So the product of the $\lambda$ over the stretch lies strictly between
$1/4$ and 2. One turn of the cycle then gives $\nu\,w$ as a sum of $m$
terms. Each term is such a product times a factor $1-(2/3)^D$, which
lies between $1/3$ and 1. Hence, for every head $w$,

$$
\frac m{12\,\nu}<w<\frac{2m}\nu,\qquad w>\frac{mK}{48}.
$$

*The count.* Let $x_i$ be the head of the run that follows a run of
$D$ odd elements. Then $j_i=D-2$ and $j_{i+1}=D-1$, so the intervals
of $x_i$ and of $x_{i+1}$ end at $3^D$ and at $3^{D+1}$, and $D\ge d$.
A head $w$ and the odd element after it, $(3w+1)/2$, are below
$3m/\nu+1/2$. That is below $3^d$, by the choice of $d$ and because
$K/d\ge m+1$. So at $Y=3^d$ every head and the odd element after it
are counted:

$$
H_C(3^d)\ge2m,\qquad 2m>4K^{2/3}\ \text{ for large }K .
$$

By (6) these words have $q\ge m^3/(2n^2)$.

*The three comparisons*, as the reader states them, for every large
enough word of the family:

- **L13510.** $m>98$, and every head exceeds $2^{12832}$, the last
  height of the test on two runs in its clause (a). So this comparison
  is for the words whose heads are above that height, and for the
  exact word below. The words of the family between them were not
  compared with clause (a), by the reader or here.
- **L13550.** The greatest head is less than 24 times the least, so
  the bit heights of the heads have a ratio that tends to 1. There is
  no crossing of a factor 16. Clause (b) holds whenever its condition
  on the length holds. Clauses (c1) to (c3) hold, because $m$ is at
  least $K/\lceil\log_3(6K^2+1)\rceil-2$.
- **L13552.** Every head exceeds $K^{20/19}$. The count $N(Y)$ of that
  claim is zero below the least head, and from there on the bound of
  its clause (b) exceeds $K$. In particular $N(K)=0$. The runs have
  $O(\log K)$ odd elements, within the ceiling of clause (a), and the
  conditions of clause (a) on the head after a run hold for the
  numerators.

*One exact word*, computed by the reader and not rerun here. It has
$K=63069$, $n=99962$, $d=18$, $m=3502$ and a denominator $q$ of 99947
bits. At $Y=3^{18}=387420489$ exactly 7004 odd elements are counted,
and $7004^3=343588336064$ is more than $64K^2=254572720704$. The
least and the greatest head have the integer parts 86714653 and
173412153. Two successive runs have at most 38 odd elements together,
below the least ceiling $104+24$ of L13510 (a).

*What was followed here.* The estimates for the heads and the count
$H_C(3^d)\ge2m$ were followed. The three comparisons are given as the
reader states them.

### The family of the original write-up

The original write-up has another family. No second reader has read
it: the second reader was not given that text. The symbols of this
section are its own.

*The counts.* With $p/k$ and $\varepsilon$ as in Report 1, put
$\mu'=\lceil2\varepsilon^{-1/2}\rceil$, $K=\mu'k$ and $n=\mu'p$. Then
$4\le K(n-K\theta)<9$. Put

$$
t=\lceil\log_2K\rceil,\quad Y_0=2^{2t+3},\quad d_0=\lceil\log_3Y_0\rceil-1,\quad
W=\max(\lceil K^{1/4}\rceil,\,100t+d_0+100),\quad V=\lfloor K/(2W)\rfloor .
$$

*The word.* The word is given by its runs of odd elements and by the
numbers of even elements between them. A run of $w$ odd elements
followed by $g$ even elements is $w-1$ exponents 1 and then the
exponent $g+1$. The odd elements are numbered from 0, and $x_0$ begins
the word. The first part of the word has $V$ **packets** of $W$ odd
elements each. Put $E(A)=\lfloor(n-K)A/K\rfloor$. In the first part, a
run that begins at the odd element of number $A$ and has $w$ elements
is followed by $E(A+w)-E(A)$ even elements. The one exception is the
opening of each packet: a run of $d_0$ odd elements, then $g_1$ even
elements, one odd element and $g_2$ even elements, with $g_1,g_2\ge1$
and $g_1+g_2=E(A+d_0+1)-E(A)$. Call an odd element a **boundary** when
it begins a run of the first part and is not the single odd element of
an opening. A boundary of number $A$ has exactly $E(A)$ even elements
before it. After its opening, a packet has runs of 24 or 25 odd
elements. They first write the number of the packet in binary, with
the runs 24, 25 for one digit and 25, 24 for the other. Then come runs
of 24 and a last run of 24 to 47.
The second part has the other $K-VW$ odd elements, about $K/2$ of
them, in one excursion. It has runs whose lengths grow slowly, with
one even element after each. Then come two long blocks of even
elements, of nearly equal and different lengths, with
$\lfloor\sqrt t\rfloor+3$ single odd elements between them. The longer
block occurs once, so the word is primitive.

*The marked elements.* Let $x_i$ be the odd element after the $g_2$
even elements of a packet. It is a boundary. Here $e_{i-2}=g_1+1$ and
$e_{i-1}=g_2+1$, and $d_0-1$ exponents 1 come before them. So
$3^{j_i+2}\ge3^{d_0+1}\ge Y_0$.

*The sizes.* Let $E_u$ be the number of even elements before the odd
element of number $u$, and $S_u=\frac13\sum_{v<u}2^{E_v-(\theta-1)v}$.
Then

$$
x_u=2^{(\theta-1)u-E_u}(x_0+S_u),\qquad x_0=\frac{S_K}{2^{n-K\theta}-1}.
$$

The original bounds $E_u-(\theta-1)u$ below 1 at every $u$, and
between $-1$ and 1 at the boundaries, of which there are at least a
constant times $K$. So $S_K\le2K/3$, and $S_K$ is of the order of $K$.
Hence $x_0$ is of the order of $K^2$ and below $K^2$, every odd
element is at least $x_0/2$, and every boundary is at most
$2(x_0+2K/3)$, which is below $Y_0$.

*The count.* So each of the $V$ marked elements is counted at $Y_0$,
and $H_C(Y_0)\ge V$. For large $K$, $V$ is of the order of $K^{3/4}$,
which is more than $4K^{2/3}$. By (6), $q\ge V^3/(16n^2)$, which is of
the order of $K^{1/4}$. The original adds that the pairs
$(g_1+1,g_2+1)$ of the packets take at most a constant times $d_0+1$
values, which gives $q$ at least a constant times $K^{3/4}/\ln K$, by
step 3 of the argument.

*Its comparisons.* For large $K$ these words have $m$ of the order of
$K$, and their least odd element is of the order of $K^2$, so no run
starts at a value at most $K$. So they have more than 98 circuits,
more circuits than clause (c3) of L13550 excludes, and the count
$N(K)$ of L13552 is zero. The original also says, with short reasons,
that these words pass the tests of L13499 (i), L13500, L13501, L13503,
L13504, L13505 and L13496, and that the longest repeated factor of the
word is about half as long as the bit length of its largest element.

*What was followed here.* The marked elements, the formula for $x_u$,
and the sizes on the first part of the word were followed. The
original's estimates on the excursion are stated for large $K$; they
were read and not checked line by line. Its comparisons with the
seven claims just named and its statement on repeated factors were
not followed. The original reports one computed word, with $K$ of
8,203 bits, for which $V^3/(16n^2)$ has 2,043 bits. That figure was
not rerun.

### The second reader's exact checks

The reader tested the identity of step 2 and the bound (6) by exact
arithmetic with a program of its own. The program is not in the
repository, and these figures were not rerun here.

| What was tested | The reader's figures |
| --- | --- |
| Every primitive word with $n\le17$ | 13,980 cycles with 103,142 odd elements; (6) at 310,516 values of $Y$, at every end of an interval and between the ends |
| Cycles of $T_q$ found by iteration, for $q\le101$ | 91 cycles; the longest has $K=56$, $n=100$ and $q=85$, and its greatest $H_C$ is 33 |
| Integer orbits | the 2,048 odd starts up to 4095, each followed to 1; the identity on 54,251 pairs |
| Long strings of exponents 1 | 16384 exponents 1 and then the pair $(2,2)$, for $q=1$ and $q=5$; the identity holds |
| A stretch longer than one turn | the word of 1,024 exponents 1 and then the exponent 1026, with $K=1025$ and greatest $j_i=1024$; the identity holds |
| The cycles of $T_5$ through 19 and through 187, and of $T_{29}$ through 3811 | $(K,n)$ is $(3,5)$, $(17,27)$ and $(41,65)$; the greatest $H_C$ is 2 on each |
| The words of Report 1 at $K=14271$ and $K=31202$, with either order of the exchanged pair | every interval $[x_i,3^{j_i+2}]$ is empty, so $H_C(Y)=0$ at every $Y$ |
| Negative cycles, and the cycles of the map with multiplier 5 | the cycle through $-1$ has no finite $j_i$; on those through $-5$ and $-17$ the argument stops at $X_i>0$ in step 3; with multiplier 5 it stops at the first equation |

### Standing of Report 2

*Report, not derived here.* The bound is from a working text of the
outside work, which was stopped before any reply to that text came. A
second reader, another session of the same model family, was later
given the statement with the task of finding an error. It was given
the statement as a list of findings had it, and not the working text.
That statement said "period" where the working text says "one least
period". The reader found the statement false for a traversal that is
not least, which is the first example above. It repaired the
statement: the count is over the odd elements of one least period,
each listed once. It judged the repaired statement correct, with both
constants, 16 in (6) and 4 in (7), by the argument given above, and
it ran the exact checks above.

The reader states its limits. It did not have the working text, so
the lines of the original proof, any further examples in that text
and that text's largest computed case are unverified. It makes no
claim that the constants are the best, and it gives no Lean proof. So
the two further consequences and the family of the original write-up
stand as that text has them, unread. The reader is not independent of
the writer. No record of the reading is filed, and nothing here has a
tier.

### What Report 2 does not give

- **Nothing for a word with $H_C(Y)\le4K^{2/3}$ at every $Y$.** The
  original write-up ends on this point: for those words a reason for
  $q>1$ is missing.
- **No rational cycle is shown not to exist.** The words of both
  families are rational cycles with $q>1$, and (6) holds for them.
- **A comparison with three claims only.** The reader's family passes
  the numerical conditions of L13510, L13550 and L13552. Nothing here
  shows that it passes every claim on file.
- **No best constants, and no claim.** The bound is filed here as a
  report. It has no card and no tier.

## Report 3. A count of digit vectors that restates L526

### Statement

Fix a word. A **binary vector** is a list $(\beta_i)_{i<K}$ of
integers with $0\le\beta_i<2^{e_i}$, and its **weight** is
$\sum_i\beta_iR_{i+1}$. A **ternary vector** is a list
$(\tau_i)_{i<K}$ with every $\tau_i$ in $\{0,1,2\}$, and its weight is
$\sum_i\tau_iR_i$. There are $2^n$ binary vectors and $3^K$ ternary
vectors. For a residue $j$ modulo $\Delta$, let $B_j$ and $C_j$ be the
numbers of binary and of ternary vectors whose weight is $j$ modulo
$\Delta$.

**Report.** For every word and every residue $j$ modulo $\Delta$,

$$
B_j-C_j=G\ \text{ if }G\text{ divides }j,\qquad B_j-C_j=0\ \text{ otherwise.}
$$

In particular $B_0-C_0=G=\Delta/q$. Since $q$ is prime to 6, $q>1$
exactly when $q\ge5$. So L526 is the statement that

$$
5\,(B_0-C_0)\le\Delta
$$

for every word that is not $(2)$ repeated.

Equality holds for the word $(1,1,3)$, whose numerators $19,31,49$ are
the odd elements of a cycle of $T_5$: there $\Delta=5$, $B_0=7$ and
$C_0=6$. For the word $(2)$, $\Delta=1$, $B_0=4$ and $C_0=3$.

### Argument

At $q=1$ every weight is a multiple of $\Delta$, and
$B_0-C_0=2^n-3^K$. Let $q>1$. Work first with the integers $X_i$ in
the place of the $R_i$, and with residues modulo $q$. The generating
polynomials of the two kinds of weights are

$$
P(z)=\prod_i\frac{1-z^{2^{e_i}X_{i+1}}}{1-z^{X_{i+1}}},\qquad
Q(z)=\prod_i\frac{1-z^{3X_i}}{1-z^{X_i}} .
$$

Let $\zeta\ne1$ be a $q$-th root of 1. The integers $X_i$ and $3X_i$
are prime to $q$, so no numerator and no denominator of $Q$ vanishes
at $\zeta$. Since $2^{e_i}X_{i+1}=3X_i+q$, the numerators of $P$ at
$\zeta$ are those of $Q$, and the denominators of $P$ are those of $Q$
in another order. So $P(\zeta)=Q(\zeta)$. Hence $P-Q$, reduced modulo
$z^q-1$, is a constant times $1+z+\dots+z^{q-1}$. The value at $z=1$
gives the constant: it is $(2^n-3^K)/q=G$. So each residue modulo $q$
has $G$ more binary vectors than ternary vectors. The weights with the
$R_i$ are $G$ times the weights with the $X_i$. So a weight with the
$R_i$ is $j$ modulo $\Delta$ only when $j=Gj'$, and then exactly when
the weight with the $X_i$ is $j'$ modulo $q$.

### Standing of Report 3

*Report, not derived here.* The law and its argument are from the
working notes of the outside work. No second reader has reported on
the argument. The second reader of Report 1 restated that
$B_0-C_0=\Delta/q$ makes the inequality the same as $q>1$, and did not
report on the law. The second reader of Report 2 read the statement of
the law only, and did not judge it. The source says the same of the
inequality: it is the open statement in another form, and the law does
not prove it. No record is filed, and nothing here has a tier.

### What Report 3 does not give

A proof of the inequality for every word is a proof of L526. The law
gives the difference of the two counts at each residue. It gives no
bound for either count alone. Report 1 is a barrier on one way to the
inequality: an interior mark on a closed path of the digit graph shows
$q>1$, and no such mark is found with bounded laps and bounded labels.
