---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers
title: Barriers for certificates on words
desc: Where several ways of certifying that no small integer follows a word give nothing. Grid determinants for the ramps 4j + 5 + b_j with a negative margin of precision over height, on the Thue–Morse bits at Hankel grids of dyadic stride and on every periodic tape at translated grids of stride five or more, with the bound that no grid of linear span separates the levels of the Thue–Morse tape. A family of words that a positive rational of small height follows while every positive integer follower is large, so that a floor read from the word alone fails there. A sparse word on which every polynomial with no integer root has a small margin while a form with a negative integer root has a linear one. On every class, polynomials of higher degree gain at most two bits per degree over the best affine form with no root at a positive follower. Sparse words on which a guard at any prime from a pair of nearby even letters caps the margin near the square root of the length. A report of sparse words on which every form of high margin needs a prime that divides no number 3^o - 2^l or 3^o + 2^l of a block of the word. Heights estimated block by block, with absolute values added or with nonnegative pieces, which cannot certify a linear margin although a cheap form exists. Sparse staircase words on which every approximating row, of any height, has a denominator with as many changes of sign as its excess of order over degree allows. No tape is excluded.
created: 2026-12-02T14:47:31Z
updated: 2026-12-04T04:16:31Z
---

# Barriers for certificates on words

[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) excludes the ramps with run lengths $cj+d+(j\bmod2)$ by a determinant on the grid $i+2j$]],
and
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 (tier 0) excludes the ramps $d+\lceil j/3\rceil$ on the grid $i+3j$]].
This page records places where certificates of that kind give
nothing, with the class of each statement written out: determinants on
named grids whose margin is negative; words that a rational of small
height follows; a guard against integer roots that is stronger than
what is needed; polynomials of higher degree, which gain at most two
bits per degree over affine forms; guards at the primes of pairs of
even letters; heights estimated block by block; and denominators with
few changes of sign. Further statements of the same kind are filed as
reports on four other pages, each with its argument and none
derived here or there:
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_grid_recodings|recodings of the even positions on a bounded number of grids, which lose, and one grid with two terms that wins]];
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_row_limits|what the lattice of affine forms gives for nothing, and where its cheap rows lie, with rows of full contact whose coefficients are large and whose precision is small]];
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|the chain determinant on windows whose hops increase, least starts on ramps, and rows with two contacts on block words with two free tapes]];
and
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_and_nonnegative_rows|rows with a one-sided ratio from determinants of prefix sums, and rows from multipliers with nonnegative coefficients, which on a sparse periodic word exclude no integer from a fixed one on]].
The page excludes no tape and proves nothing about an orbit.

**Standing of what is here.** The statements were found and proved on
2 December 2026 in six works with the outside model
`gpt-6.2-astra`: the statements on grids and the report on the
Thue–Morse reflection in one; the family of Proposition 6 in another;
Propositions 7 to 10 and the report on a prime that no block of the
word shows in a third; Proposition 11, Proposition 12 and
the two reports under it in a fourth; and the
report under "A barrier is about its construction" and the report on
the class of the start in two more. Theorems 1 and 2 and Propositions 3 and 6 to 12 were derived
again by hand for this page by its author, Claude Fable 5.2, and the
proofs below are that derivation; Propositions 6, 9 and 12 are stated
in the author's form, with conditions under which they hold for every
choice of parameters. Propositions 4 and 5 and the passages marked as
reports were read once and are not derived here; each report says how
far it was read. Each work was read on the same day by another session
of the same model, with its own programs, and found correct in the
parts used here. Those readers are independent of the page's author by
model family and not of the works. No record is filed, and nothing on
this page has a tier.

**Standing of the reports on the four other pages.** The first
three restate further arguments: from four of the six works above,
from one more work with the same outside model, and, for the chain
determinant, from two working notes written with the model of
this page's author. The fourth restates two working texts written
with the same outside model, in the form in which a second reader
judged them. None was derived for this page. Each of them says
what stands behind it: the judgment of a second reader on the
write-up, or that no second reader read it, and which figures come
from computations that were not rerun. The paragraph above says of
the reports that they were read once, and that another session read
each of the six works. That is about the reports on this page, and it
does not cover those. They have no tier, and they add nothing to the
tier of any claim.

## The setting

The shortcut map is $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd $x$.
A *ramp* has odd runs of lengths $d_j=4j+5+b_j$ with bits $b_j$, each
followed by one even step. Put $q=3/2$, $t=2/3$, $p_0=0$,
$p_j=d_1+\cdots+d_j=2j^2+7j+B(j)$ with $B(j)=b_1+\cdots+b_j$, and

$$
f=\sum_{a\ge0}2^at^{p_a}\in\mathbb Q_2,\qquad
W_s(U,X)=U^{p_s}X-\sum_{a=0}^s2^aU^{p_s-p_a}.
$$

The 2-adic integer with the word is $32\rho-1$ with $f=-243\rho$, as
on L13539's proof page. For an array of indices $s_{ij}\ge0$,
$0\le i,j<n$, the *grid determinant* is $Z(X)=\det[W_{s_{ij}}(q,X)]$.
Let $P$ be $Z$ divided by the rational number that makes its
coefficients integers with no common factor. Its *margin* is

$$
v_2\bigl(P(f)\bigr)-\log_2\|P\|_1 .
$$

**What a margin is for.** If a positive integer follows enough of the
word, $P$ takes at its coordinate $X$ a nonzero integer value of the
same valuation $V$, so $2^V\le\|P\|_1\,|X|^n$. A margin that grows
faster than $n$ bounds the start from below, and this is how the two
claims above work. With a negative margin the inequality holds for
every start and says nothing. Call that a *losing* determinant.

## Theorem 1: the Thue–Morse bits on Hankel grids of dyadic stride

Let $\tau(j)$ be the parity of the number of ones in the binary
expansion of $j$, and take $b_j=\tau(j)$.

**The class.** $L=2^{2e+1}$ with $e\ge0$; $N=2^m$ with $m\ge1$ such
that $\det[3-\tau(i+j)]_{0\le i,j<N}$ is prime to 3; $n=N+1$; and

$$
s_{ij}=L(i+j+1)-1,\qquad 0\le i,j<n .
$$

[[theory/g1_tower/L3983_cofinal_critical_faces/_index|L3983 (tier 0) shows that infinitely many $m$ qualify, and that $\det[3-\tau(i+j+1)]_{0\le i,j<n}$ is odd for $n\equiv0,3,4,5\pmod6$]].

**Theorem 1.** For every grid of the class with $n\ge32$ the
determinant loses: $P(f)\ne0$ and
$v_2(P(f))-\log_2\|P\|_1<-\tfrac13L^2n^3+\tfrac{37}4Ln^2+9n<0$. Every
positive integer that follows the first $s_{n-1,n-1}+2$ runs gives $P$
a value of the same valuation.

*Proof.* Put $E=\sum_ip_{s_{ii}}$, $J=n\,p_{Ln-1}$ and
$T=\sum_is_{ii}=n(Ln-1)$. Along the grid $p_s$ is a strictly convex
function of $i+j$, so among the sums $\sum_ip_{s_{i\pi(i)}}$ the
identity is the unique largest and the reversal the unique least. So
$2^EZ$ has integer coefficients, its leading coefficient is odd, and
that coefficient has 3-adic valuation exactly $J$.

*The value at $f$.* Put $Y_s=2^{-s}W_s(q,f)=\sum_{r\ge1}2^rt^{p_{s+r}-p_s}$.
The first term is $2t^{4s+9}t^{b_{s+1}}$ and the next has valuation
higher by $1+d_{s+2}$. So $Y_s/(2t^{4s+9})$ is $t^{b_{s+1}}$ plus an
even 2-adic integer, and $3t^{b}=3-b$. On the grid
$s+1=L(i+j+1)$ and $\tau(L(i+j+1))=\tau(i+j+1)$. So the matrix of
these quotients is $[3-\tau(i+j+1)]/3$ modulo 2, whose determinant is
odd because $n=2^m+1$ is 3 or 5 modulo 6. The factors $2t^{4s+9}$
contribute $4T+10n$ to the valuation of every term of the
determinant. Hence

$$
V:=v_2\bigl(2^EZ(f)\bigr)=E+5T+10n. \tag{1}
$$

*The constant term.* At $X=0$,

$$
-2q^{-(4s+5)}\,2^{-s}W_s(q,0)=2q^{-(4s+5)}+q^{b_s}+D_s,\qquad v_3(D_s)\ge1,
$$

since the terms after the first two carry at least $q^{b_s+d_{s-1}}$.
On the grid $s=L(i+j)+(L-1)$ and $L-1$ has $2e+1$ binary ones, so
$b_s=1-\tau(i+j)$ and $2q^{b_s}=3-\tau(i+j)$. The matrix
$[q^{b_s}+D_s]$ is integral at 3 and its minor on the first $N$ rows
and columns is a unit at 3, by the choice of $N$. The matrix
$[2q^{-(4s+5)}]$ has rank one. So the determinant of the sum is the
determinant of the first matrix plus, for each entry of the second,
that entry times its cofactor in the first. The corner entry has
valuation $-(4s_{n-1,n-1}+5)$, lower than every other, and its
cofactor is the unit minor. Restoring the factors,

$$
v_3\bigl(2^EZ(0)\bigr)=4(T-s_{n-1,n-1})+5(n-1)=4L(n-1)^2+n-1=:D. \tag{2}
$$

*The price.* The common factor of the coefficients of $2^EZ$ is odd,
and its power of 3 is at most $3^D$ by (2). So the leading coefficient
of $P$ is divisible by $3^{J-D}$, and $\|P\|_1\ge3^{J-D}$, while
$v_2(P(f))=V$. Since $\tau(2j)+\tau(2j+1)=1$, for even $w$ one has
$p_{w-1}=2w^2+\tfrac72w-5$, so

$$
E=\tfrac23L^2n(4n^2-1)+\tfrac72Ln^2-5n,\qquad J=2L^2n^3+\tfrac72Ln^2-5n .
$$

With $\log_23>3/2$ this gives the stated bound, which is negative once
$Ln\ge64$.

*Finite followers.* Let $u=s_{n-1,n-1}$ and let a positive integer
follow $k\ge u+2$ runs, with coordinate $X$. Then
$v_2(X-f)\ge p_{k-1}+k\ge p_u+5u+11$, so each quotient
$2^{-s}W_s(q,X)/(2t^{4s+9})$ differs from its value at $f$ by an even
number. The determinant of the quotients stays odd and (1) holds at
$X$. ∎

## Theorem 2: periodic bits on translated grids of stride five or more

**The class.** An integer $h\ge5$; bits $b_j$ whose period divides $h$
on the indices $j\ge1$; and the grid

$$
s_{ij}=n+i+hj,\qquad 0\le i,j<n .
$$

The arithmetic ramp $b=0$ is included, and so is a tape of smaller
period sampled at a multiple of it.

**Theorem 2.** For every such $h$ and tape, the determinant on this
grid loses for all large $n$:

$$
v_2(P(f))-\log_2\|P\|_1\le\tfrac23\bigl[h^2+6h+12-(h^2+3h+4)\log_23\bigr]n^3+O_h(n^2),
$$

and the bracket is negative for $h\ge5$. Every positive integer that
follows $k\ge(h+4)n$ runs gives $P$ a value of the same valuation, for
large $n$.

*Proof.* Put $a=n$, $E=\sum_ip_{a+(h+1)i}$ and
$J=\sum_ip_{a+i+h(n-1-i)}$. As in Theorem 1, $2^EZ$ is integral with
an odd leading coefficient of 3-adic valuation $J$.

*The constant term.* Put $H_s=2^{-s}W_s(q,0)=-\sum_{r=0}^s2^{-r}q^{p_s-p_{s-r}}$
and let $D$ be the shift $s\mapsto s-h$. For bits of period dividing
$h$ the term of lag $r$ at $s$ is $q^{4hr}$ times the term of lag $r$
at $s-h$. Replace column $j$ by $\prod_{r=0}^{j-1}(1-q^{4hr}D)$ applied
to it. This adds multiples of earlier columns, and it removes the lags
$r<j$, which are present at every index used because
$a+i\ge n>j$. A surviving term of lag $r\ge j$ taken from the power
$D^l$ has 3-adic valuation at least
$4h\binom l2+4hj(j-l)+p_{a+i}-p_{a+i-j}$, with equality only for
$r=j$; this decreases strictly in $l$ up to $l=j$, where the
coefficient of $D^j$ is a single monomial. So the new entry has
valuation exactly

$$
4h\tbinom j2+p_{a+i}-p_{a+i-j}.
$$

The second differences of $p$ are positive, so the least sum over
permutations is the reversal, uniquely, and

$$
C:=v_3\bigl(2^EZ(0)\bigr)=\sum_{j<n}\Bigl[4h\tbinom j2+p_{a+n-1-j}-p_{a+n-1-2j}\Bigr]=\tfrac23(h+3)n^3+O_h(n^2).
$$

*The value at $f$.* By periodicity
$Y_{a+i+hj}=\sum_{r\ge1}2^rt^{p_r}\,t^{p_{a+i+r}-p_{a+i}-p_r}\,(t^{4hr})^j$,
and the argument of L13539's proof page gives the exact valuation

$$
R=\sum_{r=1}^n\bigl[r+p_{a+(h+1)(n-r)+r}-p_{a+(h+1)(n-r)}\bigr]=\tfrac23(h+5)n^3+O_h(n^2)
$$

of $\det[Y]$, so $v_2(2^EZ(f))=E+\sum_is_{ii}+R$.

*The price.* As before $\|P\|_1\ge3^{J-C}$. Summing the two
assignments, $E=\tfrac23(h^2+5h+7)n^3+O_h(n^2)$ and
$J=\tfrac23(h^2+4h+7)n^3+O_h(n^2)$. So the margin is at most
$E+R-(J-C)\log_23+O_h(n^2)$, which is the stated bound. The ratio
$(h^2+6h+12)/(h^2+3h+4)$ is $67/44<17/11<\log_23$ at $h=5$ and
decreases after. At $h=4$ it is $13/8>\log_23$, so the bound says
nothing there. The statement about followers is the stability
argument of L13539's proof page with the threshold
$2(h^2+5h+8)n^2+O_h(n)$. ∎

**The barrier is about the grid.** The arithmetic ramp is excluded by
claims on file and loses on the grid $n+i+5j$. Theorem 2 is not
evidence that a tape is hard.

## Choosing the grid from the tape

For the bits $b_j=\tau(j)$ the proofs of L13539 and L3335 have no
analogue on a grid whose span is linear in its size. In those proofs
each term of
$Y_s=\sum_r2^rt^{p_{s+r}-p_s}$, the *level* $r$, is a product of a
function of the row and a function of the column.

**Proposition 3.** Let $I$ and $J$ be sets of row and column
positions and suppose that on the indices $i+j$, $i\in I$, $j\in J$,
each of the levels $1,\ldots,m$ of the Thue–Morse tape is such a
product. Then for two rows at distance $u>0$ and two columns at
distance $v>0$,

$$
m<3\,\mathrm{lcm}(u,v)-u-v .
$$

*Proof.* After the factor $2^rt^{2r^2+7r+4(i+j)r}$, which is such a
product, level $r$ is $t^{B(i+j+r)-B(i+j)}$. A matrix of powers of $t$
of rank one has exponents with zero mixed differences. Subtracting
the levels $r-1$ and $r$ gives
$\tau(x)-\tau(x+u)-\tau(x+v)+\tau(x+u+v)=0$ for the $m$ consecutive
values $x=s+1,\ldots,s+m$, where $s$ is the least of the four indices.
Summing over the multiples of $u$ and of $v$ below $l=\mathrm{lcm}(u,v)$
gives $\tau(x)-2\tau(x+l)+\tau(x+2l)=0$ for $m-2l+u+v$ consecutive
$x$. Three bits in arithmetic progression are equal. If
$m\ge3l-u-v$ this holds for $l$ consecutive $x$, and the tape has a
block of length $3l$ and period $l$. The Thue–Morse word has no block
of length $2l+1$ and period $l$. ∎

So $\mathrm{lcm}(u,v)>m/3$ for the least gaps: a grid that separates
$n$ levels has rows or columns far apart.

**Proposition 4 (read once, not derived here).** A linear bound holds
as well, $m<32(u+v+1)$, so a grid of $n$ rows and columns that
separates $m$ levels spans more than $(n-1)(m/32-1)$ indices. An
array $s_{ij}$ that is not a sum of a row part and a column part
gains nothing: if two levels are products after one fixed scaling of
each cell, the array is such a sum.

**Proposition 5 (read once, not derived here).** On a grid
$s_{ij}=R_i+C_j$ of span $W=1+\max s_{ij}-\min s_{ij}$ on the
Thue–Morse tape, if two successive levels are sums of at most $K$
products each, after any fixed nonzero scaling of each cell, then
$2K^2\ge n/(CW^\gamma)$ with an absolute $C$ and
$\gamma=\log_4(16/(3\sqrt3))<1$. The work's proof uses a bound for
the sums $\sum(-1)^{\tau(s)}z^s$ on the unit circle and Forster's
inequality between the rank of a matrix and the operator norm of its
sign pattern.

## What is and is not covered

- **Covered.** On the Thue–Morse bits: the determinants on the grids
  $L(i+j+1)-1$ of Theorem 1; and, by Propositions 3 to 5, every
  argument that needs each level to be a product, or a bounded sum of
  products, on a grid of linear span. On periodic bits: the grids
  $n+i+hj$ with $h\ge5$.
- **Not covered.** Grids that start at the origin, such as $i+hj$ with
  $h\le4$ on the Thue–Morse bits, where no margin is computed here;
  determinants that are used without separating levels; and
  constructions that are not determinants of the $W_s$.
- **Beside the tests on file.**
  [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|The page on irregular sources finds, on the ramp $4+i+t_i$, that the best margin over complete menus of small grids falls from 7 to $-8$ as the size grows from 3 to 5]],
  and leaves larger sizes and index patterns that are not sums outside
  its scope. Theorem 1 is a statement for infinitely many sizes on the
  ramp of slope 4, and Proposition 4 is about such patterns.
- **What remains for the Thue–Morse ramp.**
  [[theory/g1_tower/L3430_primitive_coset_rational_obstruction/_index|L3430 (tier 0) reduces its exclusion to short members of one explicit lattice]];
  that lattice is not a family of grid determinants and nothing here
  bears on it.

**A barrier is about its construction.** The theorems above say that
named determinants lose. They do not say that grids lose.

- On periodic bits the grid $i+hj$ pays at periods one to three
  ([[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 (tier 0)]])
  where the translated grids $n+i+hj$ with $h\ge5$ do not.
- *Report,* not checked here. For another kind of word, with of the
  order of $\log N$ even steps placed so that no recoding of the even
  positions on a bounded number of grids fits a budget of coefficient
  bits, a multiplier with two terms on a single grid can still give
  exact contact through the whole window and a lower bound for the
  start that is linear in $N$. So a barrier for one way of using a
  grid says nothing about another way.
  [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_grid_recodings|The page of reports on recodings on grids gives both halves with their arguments, as reports that a second reader judged and that are not derived]].

## A floor read from the word alone

The letters of this section and the next are their own.

A *follower* of a finite word is a rational number with odd
denominator whose parity word under $T$ begins with the word; its
parity is that of its numerator. The determinants above are
certificates of one kind: a polynomial that every follower of enough
of the word, integer or not, sends to a value of high valuation. A
lower bound that comes from such identities alone holds for the
rational followers too, with the height of the rational in place of
the size of the integer. On the ramps this costs nothing, because the
2-adic number of the word is irrational. It is a barrier wherever a
rational of small height follows the word: there a floor for the
integers has to use that they are integers.

The mechanism is on file.
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44 (tier 0) records the periodic case for the map $3x+1$, $x/2$: a periodic word is followed by one rational, positive when the word contracts, and at no finite depth are the positive integers told apart from it]].
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|Clause (d) of L13507 (tier 0) treats words of blocks $1^d0^{a-d+b_i}$ whose series is rational: a rational in $(-2,0)$ follows, and every positive integer follower $z$ of the first $N$ letters has $(z+2)\,|\Theta|>2^{S_N}$, with $\Theta$ the cleared denominator of the series]].
[[theory/g1_tower/L12071_coherent_positive_affine_prices/_index|L12071 (tier 0) says that certificates with positive coefficients have bounded margins on nested classes exactly when their common source is a positive rational]].
The family below is of this kind. It is recorded because its follower
is positive, because the reduced denominator is known exactly, and for
the statement it was built against, which is reported after it.

**The family.** Take integers $a,b,d\ge1$ with $ad\ge2$, $bd\ge2$ and
$A:=2^{(a+b)d}>B:=3^{ad}$; put $G=2^{ad}$. Take an odd $r\ge3$ and
exponents $1\le u_0<\cdots<u_{r-1}$ with sum $u$, and let $c_j$ be the
coefficient of $\theta^j$ in $\prod_i(1-\theta^{u_i})^{-1}$, the number
of ways to write $j$ as a sum of the $u_i$. The two *cells* are

$$
W_0=1^{ad-1}\,0^{bd-1}\,1\,0,\qquad W_1=1^{ad-1}\,0^{bd-1}\,0\,1,
$$

with 1 for an odd letter and 0 for an even one. Each has $ad$ odd and
$bd$ even letters, so the even letters are the share $b/(a+b)$ of the
word, and the condition $A>B$ says that this share is above
$1-\log_32=0.369\ldots$: the words of this family are not sparse. For
$M$ such that $c_j\le1$ for all $j<M$, the word
is $W_{c_0}W_{c_1}\cdots W_{c_{M-1}}$, of $N=M(a+b)d$ letters. Put

$$
\Delta=\prod_{i<r}\bigl(A^{u_i}-B^{u_i}\bigr),\qquad
\zeta=\frac{5A-6G}{4(A-B)}+\frac{A\,B^{u-1}}{4\Delta},\qquad z=\zeta-1 .
$$

**Proposition 6.** (a) The reduced denominator of $\zeta$ is exactly
$\Delta$, and $\Delta$ is prime to 6 with $1<\Delta<A^u$.

(b) $z$ is positive, its numerator $\nu$ is below $2A^{u+1}$, and $z$
follows the word.

(c) Let $H\le N$ with $2^H\ge2A^{u+1}$. Every positive integer $n$
that follows the first $H$ letters has $\Delta n-\nu\ge2^H$, so
$n>2^H/\Delta>2^HA^{-u}$.

(d) If $d$ is even, $F=2^{a+b}+3^a$ divides $\Delta$.

(e) Let $m\ge2$, $\beta\ge mr+2$, $K=\beta^r$ and $u_i=K+\beta^i$.
Then $c_j\le1$ for $j\le m(1+u)+1$. With $M=m(1+u)$ cells the word has
$N=m(1+u)(a+b)d$ letters, the height of $z$ is below $2^{1+N/m}$, and
every positive integer that follows the word has more than
$N(1-1/m)$ bits.

*Proof.* *The class of a word.* Put $y=x+1$. An odd step is
$y\mapsto3y/2$ and an even step is $y\mapsto(y+1)/2$. So if $x$
follows a word of $N$ letters, $O$ of them odd,

$$
T^N(x)+1=\frac{3^O}{2^N}\Bigl(x+1+\sum(2/3)^{o}\,2^{e}\Bigr), \tag{3}
$$

where the sum is over the even letters and $o$, $e$ count the odd and
the even letters before each. The left side is a 2-adic integer, so
the bracket is divisible by $2^N$. The 2-adic integers that follow the
word are one class modulo $2^N$,
[[theory/g0_cycles/L118_joint_local_blindness/_index|by part (A) of L118 (tier 0)]],
so a rational with odd denominator follows the word exactly when the
bracket is divisible by $2^N$.

*The cells.* Put $\xi=(2/3)^{ad}=G/B$ and $\rho=2^{bd}\xi=A/B$. For a
cell that begins after $o$ odd and $e$ even letters, the sum over its
even letters is $(2/3)^o2^e$ times

$$
\tfrac32\xi\bigl(2^{bd-1}-1\bigr)+\xi\,2^{bd-1}=\tfrac54\rho-\tfrac32\xi
\quad\text{for }W_0,\qquad
\tfrac32\xi\bigl(2^{bd}-1\bigr)=\tfrac54\rho-\tfrac32\xi+\tfrac14\rho
\quad\text{for }W_1 .
$$

Cell $j$ begins after $jad$ odd and $jbd$ even letters, so the bracket
of (3) for the word is $z+1+S_M$ with
$S_M=\sum_{j<M}\rho^j\bigl(\tfrac54\rho-\tfrac32\xi+\tfrac14\rho c_j\bigr)$.

*The rational.* Here $v_2(\rho)=(a+b)d\ge4$ and $v_2(\xi)=ad\ge2$, so
each term of the series over all $j\ge0$ is $\rho^j$ times a 2-adic
integer, and the series converges in $\mathbb Q_2$. Since $r$ is odd,
$\prod_i(1-\rho^{u_i})=-\Delta/B^u$, and the sum of the series is

$$
\frac{\tfrac54\rho-\tfrac32\xi}{1-\rho}+\frac{\rho}{4\prod_i(1-\rho^{u_i})}=-\zeta .
$$

The terms with $j\ge M$ lie in $2^N\mathbb Z_2$. So $\zeta+S_M$ is
divisible by $2^N$, and $z$ follows the word once its denominator is
known to be odd. As a real number $\zeta>1$: its first term exceeds 1
because $4B>6G$, and its second is positive.

*The denominator.* $4\Delta\zeta=(5A-6G)\,\Delta/(A-B)+A\,B^{u-1}$,
and both terms are divisible by 4, so $\Delta\zeta$ is an integer.
$\Delta$ is odd and prime to 3. Let $\ell$ be a prime factor of
$\Delta$. It divides $\Delta/(A-B)$: this is clear if it does not
divide $A-B$, and if it does, it divides each of the $r\ge2$ factors
of $\Delta$. So $\ell$ divides the first term and not the second, and
does not divide $\Delta\zeta$. Also $\Delta>1$: each factor is at
least $A-B$, and $A-B=1$ is impossible because $3^{ad}+1$ is 2 or 4
modulo 8. This is (a). The numerator of $z$ is
$\nu=\Delta\zeta-\Delta<\tfrac54A\Delta+\tfrac14AB^{u-1}<2A^{u+1}$,
which with $\zeta>1$ gives (b).

*The integers.* If a positive integer $n$ follows the first $H$
letters then $n\equiv z$ modulo $2^H$, so $2^H$ divides
$\Delta n-\nu$. This integer is not zero, because $\nu/\Delta$ is in
lowest terms and $\Delta>1$, and it is above $-\nu>-2^H$. So it is at
least $2^H$, which is (c).

*The divisor.* $2^{a+b}\equiv-3^a$ modulo $F$, so $A\equiv(-1)^dB$.
For even $d$ this gives $F\mid A-B$, and $A-B$ divides $\Delta$.

*The exponents.* Let $j=\sum_in_iu_i\le m(1+u)+1$ with integers
$n_i\ge0$. Since $u=rK+(K-1)/(\beta-1)$ and $m\le\beta-1$, one has
$j<(mr+2)K$, so $\sum_in_i\le mr+1<\beta$. Then
$\sum_in_i\beta^i<\beta^r=K$, so $\sum_in_i$ is the quotient of $j$ by
$K$ and the $n_i$ are the digits of the remainder in base $\beta$.
The representation is unique. With $M=m(1+u)$ one has
$u(a+b)d<N/m$, and (a) to (c) with $H=N$ give the rest of (e). ∎

**What the proposition says.**

- A positive rational of height below $2^{1+N/m}$ follows the word.
  So no lower bound above $1+N/m$ bits holds for all followers, and no
  argument that treats rational and integer followers alike gives
  more on these words.
- The integer followers have more than $N(1-1/m)$ bits, and the whole
  input is the linear form $\Delta n-\nu$: it has valuation at least
  $N$ at every follower, height below $2^{2+N/m}$, and no integer
  root. For even $d$ the divisor $F$ shows the last point without the
  factors of $\Delta$, since $\Delta n-\nu\equiv-\nu\not\equiv0$
  modulo $F$.
- [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/integer_only|The page on certificates that are nonzero at integers only has such a form at a chosen source $7/17$, with a word built to fit it]].
  Here the word comes first and the denominator is computed from it.
  The words are a family built for the purpose, one word for each
  choice of parameters; they are not prefixes of one orbit, and
  nothing here selects a form on a word given in advance.

*Report (read once, not derived here).* An outside work proposed to
get a floor for the integers from a statement about the word alone:
for every word whose two clocks stay near a grid of spacing $d$, every
real vector with strictly decreasing coordinates ending in 1 that is
orthogonal to the word's short contact rows has first coordinate at
least $1+2^{-d/5}$. The same work then refuted it with this family,
taking $r=1\,000\,001$, $b/a$ an upper convergent of $\log_2(3/2)$ and
$d$ about $2\cdot10^6\log_2a$. Every contact row of the word, of any
height, has the root $\zeta$; the vector built from the partial sums
of the series of $\zeta$ is orthogonal to all of them; and its first
coordinate is below $1+2^{-d/5}$. With the number of factors growing
like $\log_2d$ the excess falls below $2^{-cd}$ for every fixed $c$.

## A guard that forbids every integer root

A certificate has to be nonzero at the integers in question. One way
to secure that is a guard on the polynomial itself, such as a prime
that divides every coefficient but the constant one, which leaves it
no integer root at all. On sparse words that guard gives up a linear
margin.

For a polynomial $P$ with integer coefficients, $H(P)$ is the sum of
their absolute values, and for a word of $T$ letters $\nu(P)$ is the
largest exponent with $2^{\nu(P)}$ dividing $P(n)$ at every integer
$n$ that follows the word. The *margin* is $\nu(P)-\log_2H(P)$.

**Proposition 7.** Let $s\ge1$ and $k\ge4$, and take the word of
$T=k+s$ letters that consists of the first $k$ letters of $-3$ and
then $s$ even letters. It has $s+2$ even letters.

(a) The integers that follow it are $n=-3+2^kt$ with $t$ in one odd
class modulo $2^s$. The form $n+3$ is positive at every positive
integer and has margin $k-2$.

(b) Every polynomial $P$ of degree $e\ge1$ with $P(-3)\ne0$, and so
every polynomial with no integer root, has
$\nu(P)-\log_2H(P)<e\,(s+3)$.

*Proof.* The orbit of $-3$ is $-3,-4,-2,-1,-1,\ldots$, so its word is
odd, even, even and then odd for ever. Letter $k$ of the word differs
from it, so the followers are $-3$ modulo $2^k$ and not modulo
$2^{k+1}$; the other letters fix $t$ modulo $2^s$. Then
$n+3=2^kt$ has exact common power $2^k$ and height 4. This is (a).

For (b) let $r$ be a follower and write
$P(r+2^Tx)=\sum_{j\le e}D_j\binom xj$. The $D_j$ are differences of
values of $P$ at followers, so $2^{\nu(P)}$ divides each. At
$x=(-3-r)/2^T$, of valuation $-s$, the number $\binom xj$ has
valuation $-js-v_2(j!)\ge-es-v_2(e!)$. So the nonzero integer $P(-3)$
is divisible by $2^{\nu(P)-es-v_2(e!)}$, and it is at most
$3^eH(P)$ in absolute value. Hence
$\nu(P)-\log_2H(P)\le e\,(s+\log_23)+v_2(e!)<e\,(s+3)$. ∎

With $s=\lfloor\sqrt T\rfloor$ the word has fewer than $\sqrt T+3$
even letters, the form $n+3$ has margin $T-s-2$, and a polynomial with
no integer root has margin per degree below $\sqrt T+3$. The root of
$n+3$ is an integer, but not a positive one. So the guard to ask of a
certificate is that it has no root at a positive integer that follows
the word; a root at a negative integer, at zero, or at a positive
integer outside the class of the word costs nothing.

**On file.**
[[theory/g1_tower/L3487_integer_root_free_envelope/_index|L3487 (tier 0) computes the best ratio of precision to height over affine forms with no positive integer root, and shows that it is unbounded unless the source is a positive integer]],
and
[[theory/g2_divergence/L4711_integer_congruence_envelope/_index|L4711 (tier 0) has the same with the criterion that a primitive form $AZ+B$, $A>0$, has no positive integer root exactly when $B\ge0$ or $A>1$]].
[[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379 (tier 0) separates the two guards on a family of lattices: the minimum under a guard at the prime 3 is exponentially larger than the minimum over directions that are nonzero at the positive integer in question, and the small direction has the root $-2$]].
Proposition 7 is the same separation on a word, in every degree. The
comparison in its proof is the one in the proof of
[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (tier 0)]],
used at a rational that is not a root in place of positive
coefficients.

*Report (read once, not derived here).* The outside work that has
this example also computes, on a class $-1+2^aw$ modulo $2^{a+h}$ with
$w$ odd and $a\ge h+2$, the best margin of a primitive affine form
with no integer root: exactly $h$, attained with 3 in the reduced
denominator. And it shows that the shortest vector of the lattice of a
word of $T$ letters gives one of three things: an affine form of
margin at least $T/2-1$ whose root is not an integer; one of the same
margin whose integer root is not a positive follower; or a positive
integer below $2^{1+T/2}$ that follows the word, the only case in
which nothing is gained.

## Degree gives nothing beyond affine forms

With the right guard, a polynomial of higher degree does no better
than the best affine form on the same class, per unit of degree.

Let a word have $T\ge4$ letters, $N=2^T$, and let $m$ be its least
positive follower. Call a polynomial *eligible* if it vanishes at no
positive integer that follows the word, and let $C_*$ be the largest
margin of an eligible affine form with coprime coefficients.

**Proposition 8.** Every eligible polynomial $P$ of degree $e\ge1$ has

$$
\nu(P)-\log_2H(P)<e\,(C_*+2).
$$

*Proof.* The pairs $(a,b)$ with $a+bm\equiv0\pmod N$ form a lattice of
determinant $N$, and the form $a+bX$ of such a pair, divided by the
common factor of its coefficients, has margin at least
$T-\log_2(|a|+|b|)$. The square $|a|+|b|\le R$ has area $2R^2$, so by
Minkowski's theorem there is a nonzero pair $u=(a,b)$ with
$|a|+|b|\le\sqrt{2N}$; here $b\ne0$.

*If $a+bX$ is not eligible,* its root is a positive follower below
$N$, so it is $m$, and $m+1\le\sqrt{2N}$. An eligible $P$ has
$P(m)\ne0$, divisible by $2^{\nu(P)}$ and at most $H(P)\,m^e$, so its
margin is at most $e\log_2m$. Take $b'$ the integer nearest to $N/m$
and $a'=N-mb'$. The form $a'+b'X$ has the root $m-N/b'<m$, so it is
eligible, and $|a'|+b'\le N/m+(m+1)/2<2N/m$. Hence
$C_*>\log_2m-1$.

*If $a+bX$ is eligible,* then $C_*\ge T-\log_2(|a|+|b|)$, and since
$(|a|+|b|)^2\le2N$ this gives $\log_2(|a|+|b|)\le C_*+1$. For an
integer polynomial $S$ let $g(S)$ be the least valuation of the
coefficients of $S(m+NY)$, and $\mathcal M(S)$ its Mahler measure.
Four facts: $g$ is additive on products, by Gauss's lemma;
$g(S)\le\nu(S)\le g(S)+v_2((\deg S)!)$, by the expansion in binomial
coefficients; $\mathcal M$ is multiplicative and
$\mathcal M(S)\le H(S)$; and if $S$ has degree $d$ and
$S(-a/b)\ne0$, then

$$
g(S)-\log_2\mathcal M(S)\le d\log_2(|a|+|b|).
$$

For the last one, $-a/b=m+Nt/b$ with the integer $t=-(a+bm)/N$, so
the nonzero integer $b^dS(-a/b)$ is the homogeneous form of $S(m+NY)$
at $(t,b)$ and is divisible by $2^{g(S)}$; and it equals the leading
coefficient of $S$ times the product of $-(a+bz)$ over the roots $z$,
which is at most $\mathcal M(S)(|a|+|b|)^d$. Let $L$ be $a+bX$ divided
by the common factor of its coefficients. Then $g(L)=\nu(L)$ and
$H(L)\le2\mathcal M(L)$, so $g(L)-\log_2\mathcal M(L)\le C_*+1$.
Write $P=L^kS$ with $S(-a/b)\ne0$. Adding,
$g(P)-\log_2\mathcal M(P)\le e\,(C_*+1)$, and
$\nu(P)\le g(P)+v_2(e!)<g(P)+e$. ∎

So the search for a certificate on one class can stop at degree one:
what a product or a determinant of higher degree can add to the final
margin is at most two bits per degree. It may still be the way an
affine margin is found.
[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (tier 0) proves this for polynomials with nonnegative coefficients against positive affine forms]];
here the coefficients have either sign and the guard is the one of the
last section.

*Report, on another page.*
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_row_limits|The page of reports on the rows of a word has, as a report that is not derived, what the lattice of rows gives for nothing: half the length when the least follower is large, words on which that cannot be improved, and the fact that on a follower of few bits the cheapest rows from every cut agree]].

## Primes from pairs of even letters

A natural source of guards is the pairs of even letters of the word
itself. For two even letters, the later one $j$ places after the
earlier in the list of even letters and with $L$ odd letters between
them, put $K=|3^L-2^{L+j}|$: the stretch between them, repeated,
has a rational follower with this denominator. A prime of $K$ that
divides the leading coefficient of a form and not its constant term
leaves the form no integer root. The next proposition gives sparse
words on which no such prime helps, for all pairs up to a distance
that grows with the length.

**The words.** Fix $L_0\ge4$ and $p\ge2$. One *period* is $p-1$ copies
of an even letter followed by $L_0$ odd letters, and then one copy of
an even letter followed by $L_0+1$ odd letters. It has $A=pL_0+1$ odd
letters and $b=p(L_0+1)+1$ letters. Put $x=2/3$, $\rho=2x^{L_0}<1/2$,
$S=\sum_{i<p}\rho^i$, $D=3^A-2^b$ and $H=3^AS$. The word is $R$
periods, of $T=Rb$ letters.

**Proposition 9.** (a) $D$ is a positive integer prime to 6, $H$ is an
integer prime to $D$ with $H<2\cdot3^A$, and the rational
$n_*=-1-H/D$ follows the word for every $R$.

(b) The form $DX+D+H$ has $\nu=T$ exactly and height below
$4\cdot3^A$. Every positive integer $n$ that follows the word has
$Dn+D+H\ge2^T$.

(c) Every polynomial $P$ of degree $e\ge1$ with $P(n_*)\ne0$ has
$\nu(P)-\log_2H(P)\le e\log_2(D+H)<e\,(2+A\log_23)$.

(d) Let $h\ge1$, let $M$ be the product of the numbers
$|3^{L_0j+t}-2^{(L_0+1)j+t}|$ for $1\le j\le h$ and $t=0,1$, and take
$p=(h+1)\varphi(M)$. Then every pair of even letters at most $h$
places apart has its $K$ among these numbers, and $D$ is prime to
$M$. So a polynomial with no root modulo some power of a prime of $M$
has $P(n_*)\ne0$, and (c) applies to it.

*Proof.* Within a period the even letters carry the terms
$2^i x^{iL_0}=\rho^i$ of the class formula, and the next period begins
after $A$ odd and $p$ even letters, so it carries the factor
$2^px^A=x\rho^p$. The sum over all periods is $S/(1-x\rho^p)=H/D$, and
it converges in $\mathbb Q_2$. So $n_*+1+{}$(the sum over the first
$R$ periods) is divisible by $2^T$, and $n_*$ follows the word by the
identity (3) of this page. $D$ is odd and prime to 3. Modulo $D$,
$x\rho^p=1$ and $(1-\rho)S=1-\rho^p=1-x^{-1}=-1/2$, a unit, so $S$ is
a unit and $H$ is prime to $D$. And $S<2$. This is (a). In (b) the
slope $D$ is odd, so no higher power of 2 divides all values; a
positive follower $n$ gives a positive multiple of $2^T$. For (c),
$D^eP(n_*)$ is a nonzero integer; it is divisible by $2^{\nu(P)}$
because the positive followers tend to $n_*$ in $\mathbb Z_2$; and it
is at most $H(P)(D+H)^e$.

For (d), two even letters $j\le h<p$ places apart have at most one
long gap between them, so $L=L_0j$ or $L_0j+1$. Put $z=3/2$ and
$r=z^{L_0}/2$ in the integers modulo $M$, where 2 and 3 are units. By
Euler's theorem $r^p=1$, so

$$
2^{-b}D=z^A2^{A-b}-1=z\,r^p-1=z-1=\tfrac12 ,
$$

a unit. If $P$ has no root modulo a power of a prime $\ell$ of $M$,
then $P(n_*)\ne0$, because $n_*$ has a residue modulo that power. ∎

**What it says.** Since $\log_2M$ is of the order of $h^2$, the
construction allows $h$ of the order of $\sqrt{\log T}$, with $A$ of
the order of $\sqrt T$ when $R=p$. On these words a guard at any prime
from a pair of even letters up to $h$ places apart caps the margin per
degree at about $\sqrt T$, while the form $DX+D+H$ pays $T$ less about
$\sqrt T$: its denominator has none of those primes. The mechanism is
that of Propositions 6 and 7. A form that pays must vanish at the
rational point that follows the word, and a guard that keeps it from
vanishing there is a guard against the only forms that pay.

*Report (read once, not derived here).* The same outside work has a
second family, $k$ isolated even letters with one to three odd
letters between them, padded with odd letters to $T=k^2$ letters,
whose rational follower has a power of 3 as its denominator. There
the primes of every pair of even letters, at any distance, are capped
at a margin of the order of $\sqrt T$ per degree, and a guard has to
use the prime 3 or the sign of the root. It also has identities for
what a pair of even letters contributes to the denominator of a
truncated product; those were not checked.

*Report (read once, the first step checked).* For the word of
complete periods of one even letter and $L\ge99$ odd letters, the
same work shows that the rows of an approximation on a grid of cells
of $d$ odd letters never vanish at the rational point of the period
when the degree is below $L/\gcd(d,L)$ and enough cells are used: the
sums of the cells satisfy a recurrence whose polynomial
$Z^{L/\gcd(d,L)}-\rho^{d/\gcd(d,L)}$ is irreducible, because its
roots have a 2-adic valuation with that denominator. So every such
row has margin at most $\log_2(2\cdot3^L)$, while the grid with $d$ a
multiple of $L$ gives the form that pays. For a prime $L$ one word
defeats the $L-1$ grids between two multiples of $L$.

*Report: a prime that every form of high margin needs, and that no
block of the word shows.* The statement and its proof were read in
full once and followed step by step; they are not derived here. The
second reader of the work found that the obstruction stands, for the
words it constructs.

There are words of unbounded length $T$, each with exactly $3T/301$
even letters, and primes $\pi>3$, with these properties, where $m$ is
the least positive integer that follows the word.

- **No block shows $\pi$.** For every block of consecutive letters of
  the word, of length $l$ with $o$ odd letters, $\pi$ divides neither
  $3^o-2^l$ nor $3^o+2^l$.
- **Forms without $\pi$ earn almost nothing.** Every pair of integers
  $A$, $B$ with $B>0$, $2^T\mid A+Bm$ and $\pi\nmid B$ has
  $\lvert A\rvert+B\ge2^{T-h_T}$, with $h_T=o(T)$. That holds for every
  $B$ built from 2, 3 and the prime factors of the numbers
  $3^o\pm2^l$ of all the blocks, with any exponents.
- **One form with $\pi$ earns almost everything.** There are integers
  $p<0<q$ with $\pi\mid q$ and $\lvert p\rvert+q\le2^{h_T+1}$ such that
  $qX-p$ has no integer root and its value at every positive follower
  is a positive multiple of $2^T$. So every positive follower is at
  least $2^{T-h_T-1}$.
- **Degree does not help.** If a polynomial $G$ with integer
  coefficients has degree $d\ge1$, leading coefficient prime to $\pi$
  and $2^T\mid G(m)$, then $(T-\log_2H(G))/d\le h_T$, with the same
  $h_T$ for every $d$ and $G$; and a polynomial above that margin is
  divisible by $qX-p$.

*The construction.* The word is made of cells of 301 letters with
three even letters each, in three patterns that stand for the digits
$-1$, 0 and 1. With $Q=2^{301}/3^{298}$ and $U=2^{100}/3^{99}$, a
theorem of Chebotarev gives primes $\pi$ for which the order $P$ of
$Q$ modulo $\pi$ is divisible by any prescribed finite set of primes,
while $Q$ is an $s$-th power modulo $\pi$ and $U$ has order $s$
modulo $s$-th powers, for one fixed prime $s>1806$; so $\varphi(P)/P$
can be made as small as wanted. The digits
are the coefficients of $\prod_{v\mid P}(1-z^{P/v})$ modulo $z^P-1$,
with $v$ over the primes dividing $P$, repeated with period $P$, and
the word has $T=301\lfloor(P-1)/2\rfloor$ letters. Its rational
follower $p/q$ has $\pi\mid q$ and
$h_T=\log_2\max(\lvert p\rvert,q)=O(1+\varphi(P))$. The work replays
two instances letter by letter, the smaller with $\pi=1995421$,
$P=420$ and 62909 letters.

*What it says and does not say.* On these words the primes that the
blocks of the word show are the wrong primes: every form built from
them fails, and the form that pays uses a prime that no block shows.
It is a statement about these words. It gives no bound for every
sparse word, and a certificate that makes new primes by addition is
outside it.

## Heights estimated block by block

Two ways of estimating the height of a form from pieces of the word
lose on sparse words, although a form of small height exists.

**Signed pieces, absolute values added.** Let the word have even
letters at $p_0<\cdots<p_{s-1}$, put $p_s=T$, $U_j=p_j-j$,
$U_{-1}=0$, and $F=\sum_{j<s}2^{p_j}/3^{U_j}$, so that every follower
$m$ has $m+1+F\equiv0$ modulo $N=2^T$. With $F_{<i}$ the partial sums
and $w_i=3^{U_{i-1}}/2^{p_i}$ for $0\le i\le s$, the pairs
$(A_i,B_i)=Nw_i(1+F_{<i},1)$ are integers and $N$ divides
$A_i+B_im$. A *filter* is an integer combination
$(A,B)=\sum_ic_i(A_i,B_i)$. With the integers
$K_j=2^{p_j}\sum_{i\le j}c_iw_i$,

$$
\frac{A+BX}N=\frac BN\,(X+1+F)-\sum_{j<s}\frac{K_j}{3^{U_j}},\qquad
K_j\equiv2^{p_j-T}B\pmod{3^{U_j}}, \tag{4}
$$

and the $K_j$ are free subject to these congruences. Group the even
letters into consecutive blocks $I$, and let $W$ be the largest
distance between successive boundaries, the boundaries being 0, the
place just after the last even letter of each block, and $T$. The
*charge* of the filter is

$$
\frac{(2+F)\,|B|}N+\sum_I\Bigl|\sum_{j\in I}\frac{K_j}{3^{U_j}}\Bigr| .
$$

By (4) it is at least $(|A|+|B|)/N$: it is the bound for the height
that keeps the cancellation inside each block and adds absolute values
across blocks.

**Proposition 10.** If $s\le T/100$ and $T\ge100(W+1)$, every filter
with $B\ne0$ has charge at least $2^{-8(W+1)}$, for every choice of
the blocks.

*Proof.* Put $\theta_j=2^{p_j-T}/3^{U_j}$ modulo 1, with the power of
2 inverted modulo $3^{U_j}$, and $\Theta_I=\sum_{j\in I}\theta_j$. The
block sum is $B\Theta_I$ modulo 1. For $j\le l$,
$3^{U_l-U_j}\theta_l=2^{p_l-p_j}\theta_j$. For a block $I=[a,b]$ put
$H_I=\sum_{j\in I}2^{p_j-p_a}3^{U_b-U_j}$; then
$2^{p_b-p_a}\Theta_I=H_I\theta_b$ and
$3^{U_b-U_a}\Theta_I=H_I\theta_a$. For adjacent blocks $I=[a,b]$ and
$J=[c,e]$, with $\psi_I$, $\psi_J$ the values of $B\Theta_I$,
$B\Theta_J$ in $(-\tfrac12,\tfrac12]$, it follows that

$$
3^{U_e-U_b}H_I\,\psi_J-2^{p_c-p_a}H_J\,\psi_I
$$

is an integer. Each $H_I$ is at most $(W+1)6^W$, so its two
coefficients add up to less than $2(W+1)54^W<2^{8(W+1)}$. Suppose the
charge is below
$2^{-8(W+1)}$. Then $|B|<N$ and every $|\psi_I|<2^{-8(W+1)}$. The
first block ends before the place $W$, so its $\psi$ is a multiple of
$3^{-W}$ and is 0. By the displayed integer, if $\psi_I=0$ then
$\psi_J=0$. So $B\Theta_I$ is an integer on the last block, where the
reduced denominator of $\Theta_I$ is $3^{U_e}/\gcd(3^{U_e},H_I)$ with
$U_e\ge0.99T-W$. This denominator exceeds $2^T$ and divides $B$, a
contradiction. ∎

So blocks of span $o(T)$ cannot certify a linear margin by this
estimate. On the word of $k$ periods of one even letter and 99 odd
letters, the form $DX+D+3^{99}$ with $D=3^{99}-2^{100}$ has height
below $3\cdot3^{99}$ at the full length, as in Proposition 9.

**Nonnegative pieces.** Take the prefixes of the word of $R\ge100$
odd letters and one even letter, repeated, and put $d=R+1$. At the
length $t$ the even letters are at $p_j=R+jd<t$ and carry the terms
$a_j=2^{p_j}/3^{p_j-j}$. Group them into consecutive blocks of at most
$K$ terms. Let $B$ be a positive odd integer, and for each block $I$
let $J_I\ge0$ be an integer congruent to $B\sum_{j\in I}a_j$ modulo
$2^t$; put $J=\sum_IJ_I$. Then $B(n+1)+J$ is divisible by $2^t$ at
every follower $n$.

**Proposition 11.** With $A=3^R$, $C=2^d$, $q=C/A$,
$\lambda=(1-q)/q$ and $\Omega=3+Kd/\log_2\lambda\le3+3K$, and with
$m_*$ the number of blocks,

$$
\frac J{2^t}\ \ge\ A^{-2K}\Bigl(\frac{\log(m_*+1)}{\log\Omega}-1\Bigr),\qquad m_*\ge\frac{\lfloor t/d\rfloor}K .
$$

So $J/2^t$ tends to infinity when $RK=o(\log\log t)$, whatever the
blocks, the multiplier and the choices of the $J_I$.

*Proof.* $a_j=(2^R/A)q^j$ and $q<1/2$. A block sum that begins with
$a_j$ has valuation exactly $p_j$, so the least nonnegative residue of
$B$ times it, divided by $2^t$, is a number $z\ge2^{p_j-t}$, and
$J/2^t$ is at least the sum of these $z$. For adjacent blocks of
$\ell$ and $m$ terms the left sum divided by the right sum is

$$
\frac{(A^\ell-C^\ell)A^m}{C^\ell(A^m-C^m)}=\frac uv\ \ge\ \lambda>1,
$$

with positive integers $u,v\le A^{2K}$. So $vz_{\rm left}-uz_{\rm
right}$ is an integer, and it is 0 when both $z$ are below $A^{-2K}$.
Read the blocks from the end. In a stretch of consecutive blocks with
$z<A^{-2K}$, each $z$ is at least $\lambda$ times the next, and the
last one is at least $2^{-Kd(h+1)}$ if $h$ blocks come after it. So
the stretch has at most $1+Kd(h+1)/\log_2\lambda$ blocks, and passing
one stretch and one block with $z\ge A^{-2K}$ multiplies $h+1$ by at
most $\Omega$. With $c$ blocks of the second kind,
$m_*+1\le\Omega^{c+1}$, and $J/2^t\ge cA^{-2K}$. For $R\ge100$,
$\log_2\lambda\ge R/2$, which gives $\Omega\le3+3K$. ∎

On the same prefix a signed choice of the $J_I$ has total $2^R$ with
$B=3^R-2^d$: with $h_j=2^Rq^j$ one has $Ba_j=h_j-h_{j+1}$, and the
residues of the $h_j$ telescope. The resulting form $B(n+1)+2^R$ has
height about $3^R$ and positive coefficients.
[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (tier 0) bounds the certificates with nonnegative coefficients on a whole class]];
here such a certificate exists and is cheap, and what fails is to
build it from nonnegative pieces of bounded length.

## Rows that change sign often

[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|L13540 (tier 0) turns the linear floor into an estimate on the rows of a word: pairs $(P,Q)$ of integer polynomials with $Q$ of degree at most $k$, $P$ the part of $QF$ of degree at most $k$, and $QF-P$ divisible by $X^M$, where $F$ is the polynomial of the word]].
One way to supply rows with the signs its descent needs would be
denominators $Q$ whose coefficients change sign at most once. Write
$V(Q)$ for the number of changes of sign among the nonzero
coefficients of $Q$. The letters of this section are its own.

**The staircase.** Fix integers $m\ge2$, $R\ge1$ and
$d>(R-1)(m-1)+Rm$, and put $T=md$. The word of length $T$ has $Rm$
even letters: for $0\le i<m$ and $0\le j<R$, the even letter number
$Ri+j$ stands after $di+ji$ odd letters, at the position
$di+ji+Ri+j$. With $A=3^d$ and $v_j=2^{R+j}/3^j$, the polynomial of
L13540 for this word and this $m$ is

$$
F(X)=\sum_{i<m}C_iX^i,\qquad C_i=A\sum_{j<R}2^jv_j^{\,i}.
$$

Indeed the even letter number $Ri+j$ has $di+ji$ odd letters before
it, with $ji<d$, and contributes
$2^{Ri+j+ji}3^{d-ji}X^i=A\,2^jv_j^{\,i}X^i$.

**Proposition 12.** (a) Every row $(P,Q)$ of the staircase of order
$M\le m$ and degree $k<M$, with real coefficients of any size, has
$V(Q)\ge\min(R,\ M-k-1)$. If $M-k-1\le\min(k,R-1)$, some row of that
order and degree has exactly $M-k-1$ changes of sign.

(b) Suppose also $d(\log_23-1)>R+1$, and put

$$
D=\prod_{j<R}\bigl(3^{d+j}-2^{d+R+j}\bigr),\qquad
J=D\sum_{j<R}\frac{2^j3^{d+j}}{3^{d+j}-2^{d+R+j}} .
$$

Then $D$ is odd and positive, $J$ is an integer with $0<J<2^{R+1}D$,
an integer $n$ follows the staircase exactly when
$D(n+1)+J\equiv0\pmod{2^T}$, and every positive integer $n$ that
follows it has

$$
b(n)>T-\bigl(dR+\tfrac12R(R-1)\bigr)\log_23-R-2 .
$$

*In rectangle I of L13540* the orders are $308000\le M\le m=700000$
and $k=\lfloor4M/7\rfloor$. Take $R=3m/7$ and any $d$ that the
staircase allows, $d>(R-1)(m-1)+Rm$; then $d\ge100R$. The
staircase has $Rm\le T/100$ even letters, every row of the rectangle
has at least $M-k-1$ changes of sign, which is more than 130000, and
every positive follower has more than $0.32\,T$ bits. So rows with
few changes of sign are not there to be supplied on every sparse
word, whatever their height.

*Proof.* (a) Put $k'=M-k-1$ and
$\widehat Q(z)=z^kQ(1/z)=\sum_lq_lz^{k-l}$. For $k<t<M$ the
coefficient of $X^t$ in $QF$ is

$$
\sum_{l\le k}q_lC_{t-l}=A\sum_{j<R}2^jv_j^{\,t-k}\,\widehat Q(v_j),
$$

and it is zero. So with the positive weights $w_j=2^jv_j$,

$$
\sum_{j<R}w_j\,\widehat Q(v_j)\,v_j^{\,u}=0\qquad(0\le u<k') :
$$

the vector $(w_j\widehat Q(v_j))_j$ is orthogonal to the values at
the nodes $v_j$ of every polynomial of degree below $k'$. The nodes
are positive and distinct. Suppose the values $\widehat Q(v_j)$ are
not all zero and, read along the nodes in increasing order with the
zeros left out, change sign fewer than $k'$ times. Take a polynomial
with one simple zero strictly between each two consecutive nonzero
values of opposite signs and no other zero, with the sign of the
first nonzero value to the left of its zeros. Its degree is below
$k'$, and at every node its value has the sign of $\widehat Q(v_j)$
unless $\widehat Q(v_j)=0$. So its sum against $w_j\widehat Q(v_j)$
is positive, a contradiction. Hence either $\widehat Q$ vanishes at
all $R$ nodes, or its values change sign at least $k'$ times along
them. In both cases $\widehat Q$ has at least $\min(R,k')$ distinct
positive zeros. By Descartes' rule of signs
$V(\widehat Q)\ge\min(R,k')$, and $V(Q)=V(\widehat Q)$ because the
coefficients are the same in the opposite order.

For the row with equality let $k'\le\min(k,R-1)$, and let $H$ be the
monic polynomial of degree $k'$ that is orthogonal to
$1,z,\dots,z^{k'-1}$ on the nodes with the weights
$2^jv_j^{\,k+1-k'}$. It exists because a nonzero polynomial of degree
below $k'$ does not vanish at $R>k'$ nodes. Then
$\widehat Q(z)=z^{k-k'}H(z)$ satisfies the equations above, so
$Q(X)=X^{k'}H(1/X)$, with $P$ the part of $QF$ of degree at most $k$,
is a row. By the argument just given, applied to $H$, the values of
$H$ change sign at least $k'$ times along the nodes. So $H$ has $k'$
distinct positive zeros, and so has $Q$. A polynomial of degree $k'$
has at most $k'$ changes of sign, so $V(Q)=k'$.

(b) Let $x=(2/3)^d$, so that $v_jx=2^{d+R+j}/3^{d+j}$. By the
hypothesis $0<v_jx<1/2$ for every $j$. So each factor of $D$ is odd
and positive, $J/D=\sum_j2^j/(1-v_jx)$, and $0<J/D<2^{R+1}$. Now
$F(x)/A=\sum_j2^j\sum_{i<m}(v_jx)^i$ differs from $J/D$ by
$\sum_j2^j(v_jx)^m/(1-v_jx)$, whose valuation at 2 is at least
$m(d+R)\ge T$. An integer $n$ follows a word of $T$ letters exactly
when $n+1+\sum2^e(2/3)^u\equiv0\pmod{2^T}$, the sum over the even
letters, with $e$ the number of the letter and $u$ the number of odd
letters before it; here that sum is $F(x)/A$. So $n$ follows the
staircase exactly when $D(n+1)+J\equiv0\pmod{2^T}$. For positive $n$
this number is a positive multiple of $2^T$ and is below
$D(n+1)2^{R+2}$, and $\log_2D<(dR+\tfrac12R(R-1))\log_23$. $\square$

*What is in print.* The reader of the work named the theorem of
Gantmakher and Krein: a nonzero vector orthogonal to a real plane of
dimension $k'$ whose ordered maximal minors are positive has at least
$k'$ changes of sign. The rows $v_j^{\,u}$ form such a plane, so the
theorem gives the first half of (a) directly. It is not in the
library, it was not opened for this page, and the proof above does
not use it.

*Report: one change of sign is too few on any word.* The same work
states that, in rectangle I, a word with at most $T/100$ even letters
that has a row with $V(Q)\le1$ has no positive follower of at most
$T/10000$ bits, for large $T$. Take the first nonzero coefficient of
$Q$ positive. When $Q(x)>0$ the statement is immediate from clause
(a) of L13540: the partial sums of $Q$ at $x$ are then nonnegative,
so $P(x)\ge0$, while a small follower forces $P(x)=-ZQ(x)$ with
$Z>0$. The case $Q(x)\le0$ goes through a chain
of the contact equations to an interval of cells with no even
letter, hence a long run of odd steps. It was read once and is not
derived here.

*Report: precision against height.* The work also states that on the
staircases, for approximants $U/V$ to $F/A$ of bounded degree $e\ge4$
whose denominator has at most one distinct positive zero, the power
of 2 in the value at a positive follower, divided by the logarithm to
base 3 of the height of the reduced value, has upper limit at most
$3/2$, below $\log_23$, and that $3/2$ is attained. It was read once
and is not derived here.

*Two more reports, on another page.*
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_row_limits|The page of reports on the rows of a word has a row of full contact whose coefficients are large and whose precision is small, which a second reader judged and repaired, and a lower bound for the coefficients of denominators chosen term by term, which a second reader judged to stand in its full form and whose short form is refuted]].
Neither is derived there or here.

## Reports on another page

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|A page of reports holds three sections that are not derived: the chain determinant on windows whose hops increase, with an inequality of sizes, its ceiling, a windowed form of the valuation of L3162 and L3165, and windows on which the determinant is zero for every start; least starts on ramps; and block words with two free tapes, on which rows with both contacts share a factor]].

## Two further statements, as reports

Of the next two only the statements were read; their proofs were not.
Each was read in full by another session of the model that wrote it,
which found the theorems correct.

*Report: no further common divisor at a Thue–Morse reflection.* On the
ramp with the Thue–Morse bits take a centre $s=4^\ell-1$, an integer
orbit that realizes the block reflected about it, and let $x_j$ be its
run starts, $m_j=(x_j+1)/2^{d_j}$ and $Y_j=-3^{d_j}m_j-1$. For even
$i>0$ put

$$
W_i=2^{2i^2}\bigl(Y_{s-i}+Y_{s+i}+1\bigr)-3^{2i^2}\bigl(2Y_s+1\bigr).
$$

The statement is that the greatest common divisor of the ten numbers
$W_i,W_{i+2},\ldots,W_{i+18}$, for any ten consecutive even offsets up
to $s$, is exactly $M_s=3^{8s+15}-2^{8s+17}$. So after the division by
$M_s$ that the reflection gives, no second common divisor is there to
be used, on any orbit. The reader of the work added a control: on the
alternating bits at the centre 63 the least integer that realizes the
block has the common divisor $13M_{63}$, so the exactness belongs to
the Thue–Morse bits.

*Report: a guard on the class of the start protects nothing.* For a
modulus $M$ and a class $s$ modulo $M$ that holds positive odd
integers, there are $d$ and $K$, depending on $M$ and $s$ only, such
that every finite path of odd steps without a repeat whose first term
$y$ is prime to 3 can be preceded by exactly $d$ odd steps, with
exponents at most $K$, from a start $n\equiv s\pmod M$ with
$3^{-d}y\le n\le2^{Kd}y$. So a bound proved for the starts of one
class holds for all starts at the cost of a constant number of bits,
and a hypothesis that excludes a fixed class of starts cannot be what
makes a bound true. The form with a modulus $2^{a_r}$ that grows,
with $3^{a_r}=o(r)$, is reported on
[[research/g1_tower/power_saving_count_l13523/_index|the research page on the count of L13523, with the inequality it was written for]].

## Evidence

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers/_index|The checks for this page]]
compute, with exact integers: the three valuations of Theorem 1 at
sizes 3, 5 and 9 with strides 2 and 8; the two valuations of Theorem 2
at stride 5 and sizes 3 and 4 on two tapes; the runs of Proposition 3
for gaps up to 8; Proposition 6 on six sets of parameters, with the
rational and the least integer follower replayed letter by letter;
Proposition 7 on six words, with the margins of the affine forms and
the quadratics of small height compared with the bound; Proposition 8
on all 64 classes modulo $2^6$, for quadratics and cubics of small
height; Proposition 9 on one word of 64 letters, and its clause (d) by
arithmetic modulo $M$ for $h=1,2$; the identities in the proofs of
Propositions 10 and 11 on short words; and Proposition 12 on a
staircase with seven cells of three even letters each, with the
changes of sign of the rows of every order, the row with equality and
the least start replayed letter by letter. The theorems of
Propositions 10 and 11 are about long words and are not reached by
these checks. The reports on the four other pages have no check in
the repository.
