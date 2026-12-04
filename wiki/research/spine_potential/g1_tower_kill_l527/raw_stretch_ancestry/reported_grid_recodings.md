---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_grid_recodings
title: Reports on recodings on a bounded number of grids
desc: |
  Two reports, not derived here, on words of N letters with of the
  order of log N even letters. On one family, collecting the even
  positions on at most k grids costs more coefficient bits than a
  window allows, and a multiplier on k sparse grids has no contact.
  On a second family no recoding on k grids matches the 2-adic
  valuation alone, and a multiplier with two terms on one grid
  still gives a linear lower bound for the start. A second reader
  judged both.
tags: []
sources: []
created: 2026-12-04T03:04:27Z
updated: 2026-12-04T03:04:27Z
---

# Reports on recodings on a bounded number of grids

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|..]]

***

**This page holds two reports that are not derived here: recodings
of the even positions of a sparse word on a bounded number of grids
lose, and one grid with a multiplier of two terms can still win.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates has the theorems and the propositions that these reports stand beside, the identity (3) and the notation]].
The reports stand beside its paragraph "A barrier is about its
construction". Propositions named by number on this page are those
of that page.

**Standing.** Both reports restate one work with an outside model,
the work behind the report under "A barrier is about its
construction" on the page on barriers. The standing paragraph of
that page names the model. The author of this page is the author of
that page. The arguments are restated here and none is derived. Each
report says what stands behind it. No program in the repository
checks them. They have no tier, and they add nothing to the tier of
any claim.

## Recodings on a bounded number of grids, as reports

The letters of this section are its own.

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) proves its floor for the even steps by putting the few even positions of a window near one grid, and section 7 of its proof page has a sparse set of positions that no one grid fits]].
The two reports of this section are about a bounded number $k$ of
grids at once, on words of $N$ letters with of the order of $\log N$
even letters.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has four reports on a second grid of another kind, for the counts of even letters]];
here every grid is a grid of positions.

**The setting.** Put $x=2/3$ and $\alpha=\log_23$. Let a word of $N$
letters have its even letters at the positions $p_0<p_1<\cdots$,
counted from 0. By the identity (3) of the page on barriers, in the
proof of its Proposition 6, an integer $n$ follows the word exactly
when

$$
n+1+\sum_j3^j\,x^{p_j}
$$

is divisible by $2^N$, as a rational number with odd denominator. A
*window* is a stretch of $M$ consecutive positions. With its even
letters at the relative positions $0\le p_0<\cdots<p_{e-1}<M$, and
their ranks counted inside the window, put

$$
F(X)=\sum_{j<e}3^jX^{p_j}.
$$

A *grid* is an arithmetic progression of integers, of spacing
$d\ge2$. Two ways of using at most $k$ grids are tested.

- **Collecting the sites.** Each even site $p_j$ of the window is
  given a grid $i$ and a point $ad_i$ of it, with any integer $a$. The
  sites with the same grid and the same $a$ are a *cell*. For a
  positive integer $B_i$, the coefficient of the cell is the sum of
  the numbers $B_i\,3^jx^{p_j-ad_i}$ over its sites.
- **A gridded sum.** This is $G(X)=\sum_i\sum_ag_{i,a}X^{z_i+ad_i}$,
  with integers $z_i$ and finitely many nonzero integer coefficients
  of either sign.

When the coefficients on grid $i$ are at most $2^{\beta_i}$ in
absolute value, with $\beta_i\ge0$, the *cost* is

$$
\sum_i\max(1,M/d_i)\,(\beta_i+\log_2M) .
$$

It is the number of grid points in the window times the bits of a
coefficient. The argument of L13534 needs a cost that is a small
multiple of $M$.

**Sites that no $k$ grids fit.**

*Report, not derived here.* A second reader, another session of the
outside model that wrote it, judged this write-up correct as written,
for the tests it names and at the allowances it states. The choice of
the sites is summarized below, and its count of probabilities is not
restated. The two deductions are given in full.

*Statement.* Fix $k\ge1$. For every large multiple $N=7h$ of 7 put
$\ell=2^{50}(k+1)\lceil\log_2N\rceil$. There are a word $W$ of $N$
letters with between $\ell$ and $\ell+2$ even letters, no two of them
adjacent; a positive integer $b<2^h$ that follows the first $h$
letters of $W$ and not all of $W$; and a positive integer $n\ge2^N$
that follows $W$; such that on every window of length $M\ge N/10$:

- **(a)** if the even sites of the window are collected on at most
  $k$ grids, and every coefficient of a cell of grid $i$ is an integer
  of at most $2^{\beta_i}$, then the cost is above $\tfrac{49}{100}M$;
- **(b)** let $D\le M/\alpha$, and let $U$ be a set of integers of
  $[0,D]$ that lies in a union of at most $k$ arithmetic
  progressions, of any phases, whose spacings have
  $\sum_i1/d_i\le1/(1250\,\ell)$. Then in the matrix with the entries
  $[X^{t-u}]F$, for $D<t<M$ and $u\in U$, every column has a row in
  which it holds the only nonzero entry. So the matrix has full
  column rank: no nonzero polynomial $A$ with exponents in $U$ and no
  polynomial $P$ of degree at most $D$ have $FA-P$ divisible by $X^M$.

The windows are long for a reason. Start from $b+1$ and apply the
steps that the word prescribes, in the coordinate of the identity.
The value stays above $2^{h-1}3^{-(\ell+2)}$, because every term of
the identity is positive. So a test that needs a window longer than
the bit length of the value that enters it needs $M>N/10$, for large
$N$. Clauses (a) and (b) therefore cover every window on which the
small start $b$ could be tested by a comparison of that kind. On
those windows the two uses of grids fail their own hypotheses, and so
they do not reject $b$, which leaves the word.

*Argument.* *The sites.* The positions $h-1$ and $N-1$ are reserved.
The other even sites are $\ell$ *selected* sites, at distance at
least $g=\lfloor2^{-50}N/\ell\rfloor$ from each other and from the
reserved positions. Put $\eta=2^{-18}$. A *strip* is an interval of
integers, or the set of the integers whose residues modulo some $d$
lie in one cyclic interval of residues. The selected sites have two
properties.

- **(D)** Let $S$ be an interval of positions, or an interval of
  positions minus at most $k$ strips of moduli at most $2N$. Then the
  number of selected sites in $S$ differs from $\ell\,|S|/N$ by at
  most $\eta\ell$.
- **(P)** Let $\Gamma$ be a union of at most $k$ strips of integers
  of $[-N,N]$, of moduli at most $4N$, that holds at most
  $N/(1250\,\ell)+k$ of any $N$ consecutive integers. Call a selected
  site *bad* for $\Gamma$ when its difference with another even site,
  selected or reserved, lies in $\Gamma$. Then fewer than $\ell/45$
  selected sites are bad.

The source finds such sites by a count of probabilities for $\ell$
independent uniform positions. For one set $S$, (D) fails with
probability at most $2\exp(-2\eta^2\ell)$, and there are at most
$(10N)^{4k+6}$ sets. The distances hold with probability at least
$\exp(-6\cdot2^{-50}\ell)$. For one $\Gamma$, $\ell/45$ bad sites
would give a forest of $\lfloor\ell/91\rfloor$ edges between sites
whose differences lie in $\Gamma$ or in $-\Gamma$; the expected
number of such forests is at most $2^{-\lfloor\ell/91\rfloor}$, and
there are at most $(20N)^{4k+2}$ sets $\Gamma$. Since
$\eta^2\ell\ge2^{14}(k+1)\log_2N$, the failures of (D) and (P) are
together less likely than the distances, so some choice has all
three. The method of conditional expectations makes the choice
explicit. These counts are not restated here.

*The word and the two integers.* The selected sites are even and
every other position is odd, except the two reserved ones. The first
$h-1$ letters fix a class modulo $2^{h-1}$; let $b$ be its member
with $2^{h-1}\le b<2^h$. Letter $h-1$ is the letter that the orbit of
$b$ has there, and letter $N-1$ is the opposite of the letter that
the orbit of $b$ has there. So $b$ follows the first $h$ letters and
not the word. The integers that follow the word are one class modulo
$2^N$, and $n$ is its least member that is at least $2^N$.

*Argument for (a).* In one cell, of spacing $d$ and point $ad$, the
terms
are $3^jx^{r_j}=2^{r_j}3^{\,j-r_j}$ with $r_j=p_j-ad$. The $r_j$
increase strictly with $j$. No two even sites are adjacent, so
$p_j-j$ increases strictly and $j-r_j$ decreases strictly. So the sum
of the cell has the 2-adic valuation $\min_jr_j$ and the 3-adic
valuation $\min_j(j-r_j)$, each attained by one term only. If a
positive integer $B$ makes $B$ times the sum an integer, it therefore
makes every term $B\,3^jx^{r_j}$ an integer. The terms are positive,
so each is at most the coefficient of the cell, and a positive
integer is at least the power of 2 that divides it:

$$
2^{\,v_2(B)+r_j}\le B\,3^jx^{r_j}\le2^{\beta}.
$$

Hence $0\le v_2(B)+r_j\le\beta$. So the sites on grid $i$ lie in one
strip, of at most $\lfloor\beta_i\rfloor+1$ consecutive residues
modulo $d_i$.

Suppose that the cost is at most $\tfrac{49}{100}M$. The strip of
grid $i$ holds at most
$(\lfloor\beta_i\rfloor+1)(M/d_i+1)\le2\max(1,M/d_i)(\beta_i+\log_2M)$
positions of the window, so the strips hold at most
$\tfrac{98}{100}M$ of them. A strip of modulus above $2N$ meets the
window in at most one interval. So the rest of the window is a set of
(D) with at least $M/50\ge N/500$ positions, and by (D) it holds at
least $\ell/500-\eta\ell>0$ selected sites. But every even site of
the window is on a grid, hence in a strip. This is a contradiction.

*Argument for (b).* Fix $u\in U$. Let the progressions that hold $U$
be
$c_i+d_i\mathbb Z$, and let $\Gamma$ be the set of the integers of
$[-N,N]$ in the progressions $c_i-u+d_i\mathbb Z$. Every difference
$u'-u$ with $u'\in U$ lies in $\Gamma$. A progression of spacing $d$
holds at most $N/d+1$ of any $N$ consecutive integers, so $\Gamma$ is
one of the sets of (P). The positions $p$ of the window with
$D<p+u<M$ are an interval of at least $M-D-1$ positions. That is more
than $N/30$ for large $N$, because $1-1/\alpha>9/25$ and
$M\ge N/10$. By (D) the interval holds more than $\ell/40$ selected
sites, and by (P) fewer than $\ell/45$ selected sites are bad for
$\Gamma$. Take a selected site $p$ of the interval that is not bad.
If $p+u=p'+u'$ with $p'$ an even site of the window and $u'\in U$,
then $p-p'=u'-u$ lies in $\Gamma$, so $p'=p$ and $u'=u$. So in the
row $t=p+u$ the column $u$ holds the only nonzero entry, a power
of 3. This gives (b).

*The bound on the spacings in (b).* A window holds at least $\ell/12$
even sites, so $F$ has a coefficient of at least $\ell/8$ bits. The
source charges each grid point of the multiplier for that many bits.
A budget of $M/10^4$ bits then allows
$\sum_i1/d_i\le1/(1250\,\ell)$.

*Three more conclusions.* The source states them for the same word
and the same windows. Their arguments are not restated here.

- For every $D\le M/\alpha$ and every set $U$ of integers of $[0,D]$
  with gaps of at least 2, the sums $u+p_j$ that fall strictly
  between $D$ and $M$ take at least $|U|$ values. This counts the
  equations that the unknowns of a multiplier meet. It is not a
  statement about rank.
- For every integer $1\le B\le2^{g/10}$ and every gridded sum $G$ on
  at most $k$ grids: if $BF(x)-G(x)$ has 2-adic valuation at least
  $M$ and absolute value at most $x^{3M/4}$, the cost of $G$ is above
  $M/8$.
- A form of (b) for values at $x$. Let $U$ have gaps above an
  integer $\lambda\ge2$, on at most $k$ progressions with
  $(2\lambda+1)\sum_i(1/d_i+1/N)\le1/(1250\,\ell)$. Then no nonzero
  integer polynomial $A$ with exponents in $U$ and integer polynomial
  $P$ of degree at most $D$ give a $Q=FA-P$ with all three of these:
  coefficients of total absolute value at most $2^{\lambda-2}$; a
  value $Q(x)$ of 2-adic valuation at least $M$; and
  $|Q(x)|\le2^{\lambda-2}x^M$.

*What it does not give.* The statement is about the two uses of grids
that it names. It does not say that grids fail: the next report ends
with a use of one grid that succeeds on another family of words.
Clause (b) needs supports of small density; two progressions of
spacing 2 hold every exponent and are outside it. The statement gives
no bound for the heights of approximating rows of $F$ that are not
put on grids. It says nothing about the least integer that follows
$W$: the integer $n$ is at least $2^N$ by choice.

**The same for the valuation alone, and one grid that wins.**

*Report, not derived here.* The same second reader judged this
write-up correct as written. The remark at the end is that reader's,
with its proof. The choice of the sites and the passage from one copy
to every window are summarized. The bound for a block and the
deduction for one copy are given in full.

*Statement.* Fix $k\ge1$ and $0<\theta\le1/5$, and put
$L=2^{12}(k+1)$, $\varepsilon=2^{-36}(k+1)^{-3}$ and
$\gamma_k=2^{-120}(k+1)^{-8}$. For every large $N$ there are a word of
$N$ letters with at most $64L\lceil\log_2N\rceil$ even letters, whose
least positive follower $n_N$ is below $2^N$, and a positive integer
of $h=\lfloor\theta N\rfloor-1$ bits that follows its first $h$
letters and not the word, such that on every window of length
$M\ge N/10$, for every integer $1\le B\le N$ and every gridded sum
$G$ on at most $k$ grids with coefficients of at most $2^\beta$ in
absolute value:

$$
v_2\bigl(BF(x)-G(x)\bigr)\ge M\quad\Longrightarrow\quad
\Bigl(\sum_i\max(1,M/d_i)\Bigr)(\beta+\log_2M)>\gamma_kM .
$$

Nothing is assumed on the real size of $BF(x)-G(x)$. With
$\gamma_{\rm el}=\varepsilon/(2^{2k+40}L^2)$ in the place of
$\gamma_k$ the argument is elementary. The value $\gamma_k$ comes from a
published theorem on sums of $S$-units, and then the size from which
$N$ is large enough is not effective. The two reserved positions
$h-1$ and $N-1$, the short start and the two letters there are as in
the first report.

*Argument.* *The sites of one copy.* For a length $N$ take the layers
$j\ge0$ with $N/4^j\ge\lceil\log_2N\rceil$. Layer $j$ is an interval
of $N/(128\cdot2^j)$ positions; the layers follow one another from
the position $N/64$ and end before $N/32$. Each layer is cut into $L$
equal slots, and one site is taken in the middle half of each slot.
So the sites of the layers $0,\dots,j$ are at least $N/(512L\,2^j)$
apart, and the last of them is that far from the end of layer $j$.
The sites are chosen with this property.

- **(N)** For every layer $j$ and every $k$ progressions of real
  numbers with spacings of at least $N/4^j$, some site of the layers
  $0,\dots,j$ is at distance more than $\varepsilon N/4^j$ from all of
  them.

The source again counts probabilities, for sites that are uniform in
their slots. One union of $k$ progressions, thickened by
$2\varepsilon N/4^j$, holds the site of a given slot with probability
below $2^{-11}/(k+1)$, hence all $L(j+1)$ sites with probability
below $(2^{-11}/(k+1))^{L(j+1)}$. A finite net of unions suffices,
and the sum over the net and the layers is below 1. Conditional
expectations make the choice explicit. These counts are not restated
here.

*A bound for a block.* Let $V\ne0$ be a sum of terms $c_ux^u$ with
integer coefficients, exponents $s\le u\le t$ and
$\sum_u|c_u|\le2^H$. Then $3^{t-s}x^{-s}V$ is a nonzero integer of
absolute value at most $3^{t-s}2^H$, and its 2-adic valuation is
$v_2(V)-s$. So

$$
v_2(V)\le s+\alpha(t-s)+H\le s+2(t-s)+H .
$$

Read the terms of a sum in the order of their exponents and cut them
into *blocks*. A block that begins at the exponent $s$ and so far
ends at $t$ takes the next term when its exponent is at most
$s+2(t-s)+H$. If not, the block is closed, with the *threshold*
$s+2(t-s)+H$, and the next term begins a block. By induction a block
of $a$ terms has $t-s\le(2^{a-1}-1)H$. So if the terms come from $r$
classes, and two terms of one class are more than $2^rH$ apart, a
block has at most $r$ terms and its threshold is below $s+2^rH$.

The bound is used twice. Let a sum of such terms have 2-adic
valuation at least $\Pi$, and let $2^H$ bound the total absolute
value of the coefficients of any $r$ terms. A term $c_ux^u$ has
valuation at least $u$. First, if a block has a threshold below $\Pi$
and all the blocks before it have the sum 0, its sum is 0. If not,
its valuation is at most its threshold, every later term has a larger
valuation, and the whole sum has the valuation of the block, which is
below $\Pi$. Second, a block of one term is not 0. So it cannot have a
threshold below $\Pi$ when the blocks before it have the sum 0.

*One copy.* Let the word have the sites of one copy, and let a window
$[v,v+M)$ with $v\le N/128$ and $v+M\ge N/16$ have a gridded sum $G$
with $v_2(BF(x)-G(x))\ge M$ and a cost of at most $c_kM$, where
$c_k=\varepsilon/(2^{k+12}L)$. Put $A=\min(N,d_1,\dots,d_{k'})$ over
the grids of $G$, and let $j$ be least with $4^j\ge N/A$, so that
$A/4<N/4^j\le A$. The cost gives $\beta+\log_2M\le c_kA$: from the
grid of least spacing when that spacing is at most $M$, and from one
coefficient when it is not. So layer $j$ exists, for large $N$. Put
$r=k+1$ and
$H=\beta+6L\lceil\log_2N\rceil+\lceil\log_2(k+2)\rceil+4$. Any $r$
terms of $BF-G$ have coefficients of total absolute value at most
$2^H$, because $B\le N$ and the word has at most
$2L\lceil\log_2N\rceil$ even letters. For large $N$,
$H\le16Lc_kA$, so

$$
2^rH\le\varepsilon A/128<\varepsilon N/4^j .
$$

Use the positions of the word as exponents, by multiplying
$BF(x)-G(x)$ by $x^v$: the valuation is then at least $v+M$. By (N),
used with the progressions of $G$, some even site $p$ of the layers
$0,\dots,j$ is at distance more than $\varepsilon N/4^j$ from every
exponent of $G$. These layers lie in the window, and no even site of
the window comes before them. The other even sites are at least
$N/(512L\,2^j)>\varepsilon N/4^j$ from $p$. So no other term is
within $2^rH$ of $p$. The terms before $p$ are of $r$ classes, the
$k$ grids and the even sites, and two terms of one class are more
than $2^rH$ apart. So every block that begins before $p$ has at most
$r$ terms, closes before $p$, and has a threshold below
$p+2^rH<v+M$, because $p<N/32$, $v+M\ge N/16$ and
$2^rH<\varepsilon N$. By the first use of the bound these blocks have
the sum 0, one after the other. The term of $p$ is then a block of
one term, with a threshold below $v+M$. By the second use this is
impossible. So no such $G$ exists on these windows at the cost
$c_kM$.

*Every window.* The word of the statement holds 32 copies of the
sites of one copy of length $\lfloor N/4\rfloor$, one in each stretch
of $N/32$ positions, placed clear of the two reserved positions.
Every window of length at least $N/10$ holds a whole copy, at
distance at least $N/256$ from both ends of the window. The reading
by blocks is the same, up to the site $p$ of that copy that (N)
gives. A window can begin inside the last layers of an earlier copy,
where the sites are close together. The source merges the even sites
of such an end into one term, whose coefficient has a power of 3 as
denominator, and puts that denominator into the bound for a block. A
block then has at most $k+1$ terms before a merged term and at most
$k$ after it. This gives the allowance $\gamma_{\rm el}$. This part
is not restated in detail.

*The larger allowance.* For blocks of at most $2k+3$ terms the source
replaces the bound for a block by one in which the span $t-s$ enters
with the factor $1+1/(8(2k+3))$ in the place of $\alpha$, at the cost
of a larger multiple of $H$. It takes this from Corollary 2 of
Evertse's paper on sums of $S$-units, used for the integers
$3^{t-s}x^{-s}c_ux^u$ and the places $\infty$, 2 and 3. The constant
of that corollary is not computed, and this is why the size of $N$ is
not effective.
[[../library/evertse_1984_sums_of_s_units/_index|The library holds the paper; its card states Theorem 2, a lower bound for a sum of integers with no vanishing subsum, and records that Corollary 2 and the proofs were not verified]].

*The second reader's remark: one grid, two terms.* The remark is
about the words of this second report with $32\mid N$. Put $T=N/32$.
Let $H_0(X)$ be the polynomial of the first copy, the sum of
$3^jX^{p_j}$ over its even sites, let $E$ be the number of its sites
and $Z=3^EX^T$. The other copies are its translates by multiples of
$T$. The reserved position $r=h-1$ comes after $m\le7$ copies; put
$\xi=1$ if its letter is even and $\xi=0$ if it is odd. On the window
of the first $N-1$ letters,

$$
F=\sum_{c<m}Z^cH_0+\xi\,3^{mE}X^r+3^\xi\sum_{m\le c<32}Z^cH_0 ,
$$

because each copy has $E$ more even letters before it than the copy
before, and one more after an even letter at $r$. Multiply by
$A=1-Z$, a polynomial with two terms on the grid of spacing $T$:

$$
FA-P=-3^\xi Z^{32}H_0,\qquad
P=(1+2\xi Z^m)H_0+\xi\,3^{mE}X^r(1-Z).
$$

The right side of the first equation is divisible by $X^N$: the
contact is exact through the whole window. $A$ and $P$ have degree
below $N/4$, and $A(x)>0$ and $P(x)>0$ for large $N$, since
$Z(x)=3^Ex^T<1$. For an integer $y\ge1$ put
$J_y=3^{N/4}\bigl(P(x)+yA(x)\bigr)$, a positive integer. If $y-1$
follows the first $N-1$ letters, $y+F(x)$ is divisible by $2^{N-1}$,
and

$$
P(x)+yA(x)=A(x)\bigl(y+F(x)\bigr)+3^\xi Z(x)^{32}H_0(x)
$$

is divisible by $2^{N-1}$ too, because $Z(x)^{32}=3^{32E}x^N$. So
$J_y\ge2^{N-1}$. The coefficients of $P$ have a total absolute value
of $2^{O(\log N)}$, for fixed $k$. There are two consequences.

- If $y\le2^h$ then $J_y\le2^{(\alpha/4+1/5)N+O(\log N)}<2^{N-1}$,
  since $\alpha/4+1/5<3/5$ and $h<N/5$. So $y-1$ does not follow the
  first $N-1$ letters. No positive integer of at most $h$ bits
  follows them: the short start is rejected.
- For the least follower $n_N$, the bounds $J_{n_N+1}\ge2^{N-1}$ and
  $A(x)<1$ give $\log_2(n_N+1)\ge(1-\alpha/4)N-O(1)$, and
  $1-\alpha/4>3/5$.

So on these words every recoding of the statement fails, and a
multiplier with two terms on one grid gives a lower bound for the
true start that is linear in $N$. That grid also meets the bound on
the spacings of clause (b) of the first report, for large $N$. The
reader concludes that the first family has the argument for (b) and
none for the statement of this report, and that the second family
has the statement of this report and fails (b). The reader asks
whether one choice of sites can have both. The source does not
answer.
