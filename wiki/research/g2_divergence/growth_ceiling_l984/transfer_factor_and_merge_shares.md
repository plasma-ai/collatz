---
name: research/g2_divergence/growth_ceiling_l984/transfer_factor_and_merge_shares
title: A factor for one weight read from cells, and the masses at the two parents of a merge
desc: |
  Two reports beside Proposition 6 of the page on the class of n + 1
  modulo 3. A summable weight, a coefficient of the cell times a
  power of n + 1, on cells of 2^(beta h) consecutive integers and a
  class modulo an odd q up to 2^(alpha h), has the transfer
  inequality of K steps only with a factor above
  (3/2)^(K (beta - alpha)). The masses at the two parents of a
  merge differ by factors 2^(d/3) either way at equal residues. A
  second reader judged that each stands. No floor.
tags: []
sources: []
created: 2026-12-04T06:31:54Z
updated: 2026-12-04T06:31:54Z
---

# A factor for one weight read from cells, and the masses at the two parents of a merge

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page has two reports on ways to show that the weights
$4^{-E_j(n)}/(n+1)^2$ decay: one weight function with a transfer
inequality at every large end point, and a comparison of the two
parents of a merge. Each is closed in the form stated. Nothing here
bounds an orbit.**

[[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|The page on the class of $n+1$ modulo 3 has the setting, the weights $w_j$ and their sum $S_j$, and its Proposition 6: no family of constraints on the masses of cells of shell and residue gives a rate]].
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has, under "Weights on the starts", five more reports on weights, one of them on the masses $D_k(z)$ that are used below]].
The two reports here stand beside those, and each section says what
it adds to Proposition 6.

**Standing of what is here.** Each section is a report: a statement
and its argument, from a working text, restated in the notation of
the page on the class. A second reader, who did not write the texts,
judged that each statement stands, and each section says what that
reader checked. Both arguments were derived again for this page from
the statements, except where a section says otherwise. That is one
reading and not a review. Nothing here has a tier, and no record is
filed. The programs named are not in the repository.

## The setting

$T$, $E_j(n)$, $w_j(n)=4^{-E_j(n)}/(n+1)^2$, $S_j$, $\rho$ and (LF)
are as on the page on the class. Write $y=n+1$. In that coordinate
an odd step is $2u\mapsto3u$ and an even step is $2u-1\mapsto u$, on
the integers $y\ge2$. So the parents of a $z\ge2$ are

$$
P(z)=2z-1\ \text{ by an even step},\qquad
F(z)=\tfrac23z\ \text{ by an odd step, when }3\mid z,
$$

and both are at least 2. The **shell** of $y$ is the $h$ with
$2^h\le y<2^{h+1}$; Proposition 6 takes the shell of $n$, which
differs only at the powers of 2.

## A lower bound for the factor of one weight

**The inequality.** Let $W>0$ be a function on the positive integers
with a finite sum $\|W\|$, let $K\ge1$ be an integer and
$\lambda,r>0$ reals. At an end point $m\ge1$ consider

$$
\sum_{x\ge1,\ T^K(x)=m}\lambda^{E_K(x)}\,W(x)\ \le\ r\,W(m).\tag{1}
$$

Take $\lambda=\tfrac14$. If (1) holds at every $m\ge1$ and
$W\ge b\,w_0$ for some $b>0$, then $S_{Kj}\le b^{-1}\|W\|\,r^j$ for
every $j$. Indeed $E_{Kj}(x)=E_K(x)+E_{K(j-1)}(T^K(x))$, so the sums
$\Lambda_j=\sum_x4^{-E_{Kj}(x)}W(x)$ have
$\Lambda_j\le r\,\Lambda_{j-1}$, and $S_{Kj}\le\Lambda_j/b$. One step
multiplies $S_j$ by at most $\tfrac52$. So a weight with (1) and
$r<1$ would give $\rho<1$, and (LF) by Proposition 1 (b) of that
page.

**Statement.** Fix an integer $K\ge1$, reals $\lambda>0$ and
$\sigma$, reals $0\le\alpha<\beta\le1$, and $C\ge1$. For every shell
$h\ge h_0$ let the integers $y$ of the shell be divided into
intervals $J$ of consecutive integers, each of at least
$2^{\beta h}/C$ integers, and let each $J$ have an odd integer
$1\le q_J\le C\,2^{\alpha h}$ and a real $A_{J,t}>0$ for each class
$t$ modulo $q_J$. Let $W>0$ have a finite sum and

$$
W(y-1)=A_{J,\,y\bmod q_J}\;y^{-\sigma}\qquad\text{for every }y\text{ in every }J .
$$

If (1) holds with some $r>0$ at every $m\ge m_0$, then

$$
r>\Bigl(\frac32\Bigr)^{K(\beta-\alpha)} .
$$

Two cases. With one interval for each shell and one fixed odd
modulus, $r>(3/2)^K$. With one interval for each shell and odd
moduli $q_h$ such that $q_h/2^h\to0$, in place of the bound
$C\,2^{\alpha h}$, the conclusion is $r\ge1$.

*Argument.* Put $\Gamma=(3/2)^K$, $\Gamma_1=(1+\Gamma)/2$ and
$\delta=\beta-\alpha$.

*One row.* If $2^K\mid y$, the $K$ steps from $y-1$ are odd and end
at $z-1$ with $z=\Gamma y$. So $x=y-1$ is a term of (1) at
$m=z-1$, with $E_K(x)=0$, and if $z-1\ge m_0$ then

$$
W(z-1)\ \ge\ W(y-1)/r .\tag{2}
$$

*One reset.* Let $z$ lie in the interval $J$ of the shell $h$, with
$q=q_J$. The integers $y'$ with $2^K\mid y'$ and $y'\equiv z$
modulo $q$ are one class modulo $P=2^Kq$. Once
$2^{\delta h}\ge2^KC^2$, $J$ has at least $P$ integers, so some $P$
consecutive integers of $J$ contain $z$, and one of them is such a
$y'$. Then $y'=z\,(1+\epsilon)$ with
$|\epsilon|\le P/z\le2^KC\,z^{\alpha-1}$, and $y'$ has the
coefficient of $z$:

$$
W(y'-1)=(1+\epsilon)^{-\sigma}\,W(z-1).\tag{3}
$$

*The sequence.* Let $y_0$ be a multiple of $2^K$, and let $y_{i+1}$
be the $y'$ of the reset at $z_i=\Gamma y_i$. Take $y_0$ so large
that $2^KC\,y_0^{\alpha-1}\le\min(\tfrac12,1-\Gamma_1/\Gamma)$,
that its shell is past $h_0$ and past the condition of the reset,
and that $\Gamma y_0>m_0$. Then by induction
$y_i\ge\Gamma_1^{\,i}y_0$ and
$|\epsilon_i|\le2^KC\,y_0^{\alpha-1}\,\Gamma_1^{(\alpha-1)i}$, a
geometric sequence because $\alpha<1$; let $\Sigma$ be its sum. As
$|\ln(1+\epsilon)|\le2|\epsilon|$ for $|\epsilon|\le\tfrac12$, (2)
and (3) give

$$
e^{-2\Sigma}\,\Gamma^iy_0\le y_i\le e^{2\Sigma}\,\Gamma^iy_0,\qquad
W(y_i-1)\ \ge\ e^{-2|\sigma|\Sigma}\,W(y_0-1)\,r^{-i}.
$$

*The mass.* Let $J_i$ be the interval of $y_i$, in the shell $h_i$.
At least $\lfloor2^{\delta h_i}/C^2\rfloor$ integers $u$ of $J_i$
are in the class of $y_i$ modulo $q_{J_i}$, and each has
$W(u-1)\ge2^{-|\sigma|}W(y_i-1)$, because $u/y_i$ lies between
$\tfrac12$ and 2. Since $2^{h_i}>y_i/2$, the shell $h_i$ carries at
least a fixed positive multiple of $y_i^{\,\delta}\,r^{-i}$, hence
of $(\Gamma^\delta/r)^i$. The shells $h_i$ tend to infinity and
$W$ has a finite sum, so these masses tend to 0. So
$r>\Gamma^\delta$.

*The second case.* With $J$ the whole shell and $q_h/2^h\to0$, the
reset has $|\epsilon|\le2^Kq_h/2^h$, which tends to 0. From a large
$y_0$ again $y_{i+1}\ge\Gamma_1y_i$, and $\epsilon_i\to0$. If
$r<1$, then by (2) and (3)
$W(y_{i+1}-1)\ge(1+\epsilon_i)^{-\sigma}\,W(y_i-1)/r$, with a
factor above a fixed number greater than 1 for large $i$. But
$W(n)\to0$.

**Three extensions in the report.**

- *Binary digits.* Let the coefficient in $J$ also read the class
  of $y$ modulo $2^{b_J}$, with $2^{b_J}\le C\,2^{\tau h}$ and
  $\alpha+\tau<\beta$. Then $r>(3/2)^{K(\beta-\alpha-\tau)}$. For
  the argument take an integer $a\ge0$ with $2^a\ge C$, put
  $D(h)=K+a+\lceil\tau(h+K+1)\rceil$, and keep every $y_i$ a
  multiple of $2^{D(h)}$, with $h$ its shell. Then $z_i$ lies in a
  shell $h'\le h+K$ and is divisible by $2^{D(h)-K}$, which
  $2^{b_{J'}}$ divides, for its interval $J'$. Reset to a multiple
  of $2^{D(h')}$ in the class of $z_i$ modulo $q_{J'}$: it has the
  whole class of $z_i$, the spacing is at most a fixed multiple of
  $2^{(\alpha+\tau)h'}$, and the class has at least
  $\lfloor2^{(\beta-\alpha-\tau)h'}/C^3\rfloor$ members in $J'$. So
  a fixed number of binary digits of $n+1$ costs nothing in the
  exponent.
  [[theory/g0_cycles/L118_joint_local_blindness/_index|By L118 (A) (tier 0) the class of $n$ modulo $2^j$ is the same datum as the parities of its first $j$ terms]].
- *Weights that change with the clock.* Let $W_0,W_1,\dots$ be as
  in the statement, each with its own intervals, moduli and
  coefficients, with the same $K$, $\lambda$, $C$, $h_0$ and
  $m_0$, bounded exponents $\sigma_i$ and bounded sums, and let
  (1) hold with $W_i$ on the left and
  $r\,W_{i+1}$ on the right. Then $r\ge(3/2)^{K\delta}$: the reset
  is made in the cells of $W_{i+1}$, and the shell $h_i$ carries,
  under $W_i$, at least a fixed multiple of $(\Gamma^\delta/r)^i$.
  The inequality is strict when the sums of the $W_i$ over
  $n\ge N$ tend to 0 uniformly in $i$.
- *Weights with little variation inside a cell.* Drop the power.
  If the ratio of two values of $W$ in one cell of the shell $h$ is
  at most $2^{a_h}$ with $a_h/h\to0$, then
  $r\ge(3/2)^{K(\beta-\alpha-\tau)}$. The report's argument takes
  runs of odd steps whose length grows in proportion to the shell,
  so that the losses $a_h$ at the shells met add up to little
  against the last shell. It was followed for this page and not
  derived.

**What the bound does not exclude.** Inequality (2) alone, the row
of the starts with $K$ odd steps, can hold with $r=\Gamma$ exactly.
The quantity $\log_2y+\log_2(\tfrac32)\,v_2(y)$ does not change at
an odd step, so the weight

$$
W(y-1)=\frac1{y\,\bigl(1+\log_2y+\log_2(\tfrac32)\,v_2(y)\bigr)^2}
$$

has $W(z-1)=W(y-1)/\Gamma$ in (2). Its sum over the shell $h$ is at
most $(1+h)^{-2}$, and its values in one shell differ by bounded
factors. And the weights $y^{-1-\eta}$, $\eta>0$, have the ratio
$\Gamma^{1+\eta}$ in (2). Neither is claimed to have (1).

**What it adds to Proposition 6.** Proposition 6 is about sets of
masses that are closed under any move of weight inside a cell: its
conclusion is $\theta\ge1$, for $\lambda=\tfrac14$ and the total
mass. Here the object is one weight function with a prescribed form
inside each cell, a coefficient times a power of $n+1$, and the
inequality is asked at each large end point, for any $\lambda>0$.
The conclusion is a bound above 1, with an exponent read from the
sizes of the cells. The cells are of another kind: an interval of a
shell, so that the weight may read about $(1-\beta)h$ leading
binary digits of $n+1$, and a class modulo an odd number up to
$2^{\alpha h}$. The two arguments share one step: inside a cell
there is an integer whose next $K$ steps are odd.

**What it says, and what it does not.**

- **A weight of this form is no proof of decay.** No summable
  weight that is a coefficient of the cell times a power of $n+1$
  has (1) with $r\le1$ at every large end point, whatever the
  coefficients, as long as the intervals are longer than the odd
  moduli by a power of $2^h$.
- **Not the true masses.** With $\lambda=\tfrac14$ the weights
  $W_i(m)=D_{Ki}(m+1)$ of the next section have (1) with equality
  at $r=1$, by the definition of the transfer, and their sums
  $S_{Ki}$ are bounded. They are not of the form of the statement:
  $z^2D_1(z)=\tfrac94+z^2/(4(2z-1)^2)$ at the multiples of 3, which
  is no coefficient of a class times a power. So nothing is said of
  the decay of $S_j$.
- **Not finer cells.** Nothing is said when the odd moduli are as
  large as the intervals, $\alpha\ge\beta$, or for a system of
  several weights with signs.
  [[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The report "tests that carry powers of n + 1" on the page of reported obstructions is about such systems]].

**Standing.** *Report.* From a working text. A second reader judged
that the statement stands, with its strict inequality, and that the
three extensions and the two examples are correct as stated above.
With a program in exact arithmetic it checked 1,134 resets, at both
ends of an interval; all 65,536 words of 16 parities against their
classes; 12 sequences of 90 resets up to the shell 941, with one
weight or with weights that change; 72 whole rows of (1); and, for
the third extension, 65 resets and 3,460 odd steps up to the shell
2280. It notes that one row need not bind when the shell is cut:
with one coefficient for the class 0 modulo 9 on the whole shell 8,
the row at $m=404$, whose odd parent is 269, gives $r>\tfrac94$ for
$\sigma=2$; with the shell cut in two halves it need not. The
statement, its second case and the first two extensions were
derived for this page. A program computed again the $K$ odd steps
from the multiples of $2^K$ for $K\le8$, the row at 404, which
with $W=w_0$ and $\lambda=\tfrac14$ is
$\tfrac94+\tfrac14(405/809)^2=2.3126...$ times $W(404)$, and 60
resets at $K=2$, $q=9$ from $y_0=256$, where the $|\epsilon_i|$ add
up to $0.0030...$

## The masses at the two parents of a merge

For integers $z\ge2$ and $d\ge0$ put

$$
D_d(z)=\sum_{n\ge1,\ T^d(n)=z-1}w_d(n),
$$

the weight, at the clock $d$, of the starts that are at $z-1$ after
$d$ steps, as on the page of reported obstructions. So
$S_d=\sum_{z\ge2}D_d(z)$, and every $D_d(z)$ is positive, by the
start $P^d(z)-1$. For an even $v\ge2$ the integer $3v/2-1$ has the
odd parent $v-1$ and the even parent $3v-2$: in the coordinate $y$
the parents of $3v/2$ are $F(3v/2)=v$ and $P(3v/2)=3v-1$. So

$$
D_{d+1}(3v/2)=D_d(v)+\tfrac14\,D_d(3v-1),
$$

and the even parent carries the share $\varrho/(4+\varrho)$ of the
mass at the merge, where $\varrho=D_d(3v-1)/D_d(v)$.

**Statement.** Let $a,k\ge1$ and $d\ge64\cdot3^k$ be integers.
Every set of $2^a3^d$ consecutive integers that are at least 2
contains two integers $v_-\ne v_+$, both divisible by $2^a3^k$, with

$$
\frac{D_d(3v_--1)}{D_d(v_-)}<2^{-d/3},\qquad
\frac{D_d(3v_+-1)}{D_d(v_+)}>2^{d/3}.
$$

So the even parent carries less than $1/(1+4\cdot2^{d/3})$ of the
mass at the merge of $v_-$, and more than $1/(1+4\cdot2^{-d/3})$ at
the merge of $v_+$.

The two merges have the same residues: $v_\pm\equiv0$ and
$3v_\pm-1\equiv-1$ modulo $2^a3^k$. And $|v_+-v_-|<2^a3^d$, so for
fixed $a$, $k$ and $d$ the two are, far out, as near to each other
in ratio as wanted. So the share of the even parent at a merge is
not fixed, up to a factor $2^{o(d)}$, by the classes of the two
parents modulo $2^a3^k$ and by their size up to a factor near 1.

*Argument.* A **path** of depth $d$ from $z$ applies $d$ of the maps
$P$ and $F$ in turn, $F$ at multiples of 3 only. Its **cost** $e$
is the number of its maps $P$. Its end is $u=n+1$ for a start $n$
with $T^d(n)=z-1$ and $E_d(n)=e$, and each such start is the end of
one path. Put $B_d(z)=(3/2)^{2d}/z^2$.

*Sizes.* $P$ multiplies by $2-1/z$, which lies in
$[\tfrac32,2)$, and $F$ by $\tfrac23$. So the end of a path of cost
$e$ lies between $(2/3)^d(9/4)^e\,z$ and $(2/3)^d\,3^e\,z$, and its
term $4^{-e}u^{-2}$ between $36^{-e}B_d(z)$ and
$(4/81)^eB_d(z)$.

*Counts.* At most $2^e$ starts have one end point, one depth and
the cost $e$.
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|This is the bound $M_s\le2^s$ of clause (c) of L13536 (tier 0)]].
Directly: along the orbit of $u$, the number $2^iy_i/3^{a_i}$,
with $y_i$ the term after $i$ steps and $a_i$ the odd steps among
them, does not change at an odd step and grows by $2^i/3^{a_i}$ at
an even one. The even step with $l$ even steps before it is at a
time $i$ with $a_i=i-l$, and $2^i/3^{i-l}\le2^l$. So
$2^dz/3^{d-e}-u$ lies in $[0,2^e-1]$. Hence, if every path of
depth $d$ from $z$ has a cost of at least $e_0\ge0$,

$$
D_d(z)\ \le\ B_d(z)\sum_{e\ge e_0}\Bigl(\frac8{81}\Bigr)^e
\ \le\ \frac{81}{73}\Bigl(\frac8{81}\Bigr)^{e_0}B_d(z).\tag{4}
$$

*Centres.* Let $c$ be a rational whose denominator is a power of 2,
and let $z\equiv c$ modulo $3^d$: $z-c$ is $3^d$ times such a
rational. Apply to $c$ the maps of a path from $z$. After $j$ of
them, $f$ of them $F$, the two values differ by $2^j3^{-f}(z-c)$,
which is 3 times such a rational as long as $j\le d-1$. So at each
of the $d$ steps, 3 divides the value from $z$ exactly when it
divides the numerator of the value from $c$: the centre allows the
same path. If a value from $c$ is a nonzero integer, so are the
later ones, because $2v-1$ is odd; $F$ multiplies its absolute
value by $\tfrac23$ and $P$ by at most 3, since
$|2v-1|\le2|v|+1\le3|v|$. So if the value from $c$ is a nonzero
integer $v$ at some step, and $e'$ maps $P$ and $f'$ maps $F$
follow, then

$$
1\ \le\ |v|\;3^{e'}\,(2/3)^{f'} .\tag{5}
$$

*The small ratio.* Let $v_-$ be the multiple of $2^a3^d$ of the
set. $F^d(v_-)$ is a path of cost 0, so $D_d(v_-)\ge B_d(v_-)$. And
$3v_--1\equiv-1$ modulo $3^d$. By (5) at the centre $-1$, a path
from $3v_--1$ of cost $e$ has $(3/2)^{d-e}\le3^e$, so $d-e<3e$
because $(3/2)^3>3$, and $e>d/4$. By (4), and
$v_-/(3v_--1)\le\tfrac25$,

$$
\frac{D_d(3v_--1)}{D_d(v_-)}\ \le\ \frac{81}{73}\cdot\frac4{25}\cdot
\Bigl(\frac8{81}\Bigr)^{d/4}<2^{-3d/4}.
$$

*The large ratio.* Put $s=2\cdot3^k-1$, $c_*=1-2^{-s}$ and
$x=(c_*+1)/3=(2^{s+1}-1)/(3\cdot2^s)$. As $2^{s+1}=4^{3^k}$ is 1
modulo $3^{k+1}$, the numerator $(2^{s+1}-1)/3$ of $x$ is an odd
multiple of $3^k$; it is positive and less than $3^d$. Let $v_+$ be
the integer of the set with $v_+\equiv0$ modulo $2^a$ and
$v_+\equiv x$ modulo $3^d$. It is a multiple of $2^a3^k$, and it is
not $v_-$.

For the even parent, $3v_+-1\equiv c_*$ modulo $3^d$, and
$P^j(c_*)=1-2^{j-s}$, so $P^s(c_*)=0$. Hence
$P^s(3v_+-1)=2^s(3v_+-1-c_*)$ is a positive multiple of $3^d$, and
$F$ applies to it $d-s$ times. That path has the cost $s$, so
$D_d(3v_+-1)\ge36^{-s}B_d(3v_+-1)$.

For the odd parent, the first $s$ maps of a path from $v_+$ are
maps that the centre $x$ allows, and they take $x$ to a negative
integer $v>-2^s$. Each map halves the denominator, so the value
after $s$ maps is an integer. Both maps keep the numbers below 1,
and the negative part of a value at most doubles and adds 1, so
that integer lies in $[-(2^s-1),0]$. It is not 0. Going back from 0
to $x$ by the inverse maps $y\mapsto(y+1)/2$ and $y\mapsto3y/2$,
the first must be $(y+1)/2$, because $3y/2$ keeps 0 and the other
$s-1$ maps would leave a denominator of at most $2^{s-1}$. From
$\tfrac12$ on, both inverse maps increase and are at least
$(y+1)/2$, so the value after the $s$ of them is at least $c_*$.
But $x<c_*$, because $c_*>\tfrac12$. So by (5) the remaining
$d-s$ maps, $e'$ of them $P$, have
$(3/2)^{d-s-e'}\le2^s\,3^{e'}$; as $(3/2)^2>2$, this gives
$d-s-e'<2s+3e'$ and $e'>(d-3s)/4$. By (4), and
$v_+/(3v_+-1)>\tfrac13$,

$$
\frac{D_d(3v_+-1)}{D_d(v_+)}\ \ge\ \frac{73}{729}\;36^{-s}\,
\Bigl(\frac{81}8\Bigr)^{(d-3s)/4}>2^{\,3d/4-33s/4-4}>2^{d/3},
$$

the last because $s\le d/32-1$.

**Two further bounds of the report.** Both follow from the same
steps and were derived for this page.

- *The starts are large.* If $z\equiv p/2^b$ modulo $3^d$ with an
  integer $0\le p\le2^b$, then $2^bz-p$ is a positive multiple of
  $3^d$, and a step multiplies $y$ by at most $\tfrac32$, so every
  start that is at $z-1$ after $d$ steps has
  $n+1\ge(2/3)^d\,3^d/2^b=2^{d-b}$. So the starts that carry
  $D_d(v_-)$ are at least $2^d-1$, and those that carry
  $D_d(v_+)$ and $D_d(3v_\pm-1)$ are at least $2^{d-s}-1$, where
  $d-s\ge31d/32$.
- *All the neighbours of one end point.* For integers $m\ge1$ and
  $d\ge5m$ put $z=2^m3^d$. Then the sum of $D_d(z+l)$ over the
  integers $l$ with $0<|l|\le2^m$ is at most
  $5\cdot2^{-d/4}\,D_d(z)$. For $D_d(z)\ge B_d(z)$ by the path
  $F^d$, and at $z+l$ the centre $l$ is an integer that stays
  nonzero, so (5) gives a cost above $(d-2m)/4$, and (4) and
  $z+l\ge\tfrac23z$ give the bound
  $\tfrac{729}{146}\,2^m\,(8/81)^{(d-2m)/4}$ for the sum of the
  $2^{m+1}$ ratios. And $D_d(z)\le\tfrac{81}{73}\,4^{-d-m}$, while
  the start 1 alone gives $S_d\ge2^{-d-2}$: this end point carries
  at most $\tfrac{324}{73}\,2^{-d-2m}$ of the whole mass.

**What it adds to Proposition 6.** Proposition 6 moves weight
inside a cell and reads no true mass. Here the masses are the true
ones, $D_d$, and the statement is that two merges with the same
residues modulo $2^a3^k$, as near in ratio as wanted, have ratios
of the masses at their two parents that differ by a factor above
$4^{d/3}$. It is the same lesson in a pointwise form: residues and
size do not fix what an end point carries.

**What it says, and what it does not.**

- **No comparison of the two parents.** A proof that bounds the
  mass at an even parent by a factor $2^{o(d)}$ times the mass at
  its sibling, or the reverse, from their residues modulo a fixed
  $2^a3^k$ and their size, is closed on the positive integers.
- **It is not the share of Proposition 2.** The share $c_j$ of the
  page on the class is by the class of the start, that is, by the
  first step. The share here is by the last step, at one end
  point. Nothing here bounds $c_j$ or its mean.
- **The end points are far from the weight.** By the first of the
  two further bounds, the starts behind these four end points have
  more than $31d/32$ binary digits at the clock $d$. By
  Proposition 4 of the page on the class, a proof of (LF) through
  these weights is a bound on the starts of at most $\beta j$
  digits at the clock $j$, for some $\beta>0$. So the statement
  does not show that the shares differ on that population, and no
  floor and no failure of a floor follows.
- **$k\ge1$ is used.** At $k=0$, $x=c_*=\tfrac12$ and $P(x)=0$, and
  the bound on the odd parent fails: the second reader gives
  $v=(1+3^{65})/2$, where the starts $3\cdot2^{64}-1$ and
  $9\cdot2^{64}-1$ are at $v-1$ and at $3v-2$ after 65 steps, each
  with one even step.

**Standing.** *Report.* From a working text. A second reader judged
that the statement stands, in both directions, and that the two
further bounds are correct. It fixed the reading of "the same
residues and nearly the same size": that holds between the two
merges, not inside one, where the parents differ modulo 2 and by a
factor near 3. It compared the paths with the orbits at every
$2\le z\le40$ and $d\le8$, listed all 5,970 starts at $z=1023$,
$d=30$, and enclosed the two ratios, by a second bound that does
not use the count $2^e$, at five triples $(a,k,d)$ from
$(1,1,192)$ to $(97,4,10001)$: at $(1,1,192)$ the ratios are below
$2^{-151}$ and at least $2^{121}$. The argument was derived for
this page. A program compared the paths with the orbits again at
$z\le40$, $d\le8$, with the sizes, the counts and the identity at
a merge; found $v_-=2\cdot3^{192}$ and
$v_+=(21+43\cdot3^{192})/32$ in the set from 2 at $a=k=1$,
$d=192$, with $x=\tfrac{21}{32}$ and
$P^5(3v_+-1)=129\cdot3^{192}$; and summed whole trees below the
range of the statement, at $a=k=1$: the two ratios are
$2^{-65.08...}$ and $2^{32.03...}$ at $d=24$, and
$2^{-97.96...}$ and $2^{52.71...}$ at $d=36$.

## What this page does not give

- **No floor, and no bound on $S_j$.** The first report closes one
  form of weight; the second closes one comparison.
- **Nothing on the true masses in the first report**, and nothing
  on the starts that are short against the clock in the second.
- **No review.** The statements were judged by a second reader and
  worked out again by the author of this page. No record of a
  review is filed.
