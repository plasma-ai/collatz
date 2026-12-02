---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers
title: Three barriers for certificates on words
desc: Where three ways of certifying that no small integer follows a word give nothing. Grid determinants for the ramps 4j + 5 + b_j with a negative margin of precision over height, on the Thue–Morse bits at Hankel grids of dyadic stride and on every periodic tape at translated grids of stride five or more, with the bound that no grid of linear span separates the levels of the Thue–Morse tape. A family of words that a positive rational of small height follows while every positive integer follower is large, so that a floor read from the word alone fails there. A sparse word on which every polynomial with no integer root has a small margin while a form with a negative integer root has a linear one. No tape is excluded.
created: 2026-12-02T14:47:31Z
updated: 2026-12-02T14:47:31Z
---

# Three barriers for certificates on words

[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) excludes the ramps with run lengths $cj+d+(j\bmod2)$ by a determinant on the grid $i+2j$]],
and
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 (tier 0) excludes the ramps $d+\lceil j/3\rceil$ on the grid $i+3j$]].
This page records three places where certificates of that kind give
nothing, with the class of each statement written out: determinants on
named grids whose margin is negative; words that a rational of small
height follows; and a guard against integer roots that is stronger
than what is needed. It excludes no tape and proves nothing about an
orbit.

**Standing of what is here.** The statements were found and proved on
2 December 2026 in three works with the outside model
`gpt-6.2-astra`: the statements on grids in one, the family of
Proposition 6 in another, the word of Proposition 7 in a third.
Theorems 1 and 2 and Propositions 3, 6 and 7 were derived again by
hand for this page by its author, Claude Fable 5.2, and the proofs
below are that derivation; Proposition 6 is stated in the author's
form, with conditions under which it holds for every choice of
parameters. Propositions 4 and 5 and the three passages marked as
reports were read once and are not derived here. Each work was read on
the same day by another session of the same model, with its own
programs, and found correct in the parts used here. Those readers are
independent of the page's author by model family and not of the works.
No record is filed, and nothing on this page has a tier.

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
$bd$ even letters. For $M$ such that $c_j\le1$ for all $j<M$, the word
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
denominator. It bounds the margin per degree of every polynomial with
no integer root by the best margin of an affine form whose root is not
an integer, plus five bits. And it shows that the shortest vector of
the lattice of a word of $T$ letters gives one of three things: an
affine form of margin at least $T/2-1$ whose root is not an integer;
one of the same margin whose integer root is not a positive follower;
or a positive integer below $2^{1+T/2}$ that follows the word, the
only case in which nothing is gained.

## Evidence

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers/_index|The checks for this page]]
compute, with exact integers: the three valuations of Theorem 1 at
sizes 3, 5 and 9 with strides 2 and 8; the two valuations of Theorem 2
at stride 5 and sizes 3 and 4 on two tapes; the runs of Proposition 3
for gaps up to 8; Proposition 6 on six sets of parameters, with the
rational and the least integer follower replayed letter by letter; and
Proposition 7 on six words, with the margins of the affine forms and
the quadratics of small height compared with the bound.
