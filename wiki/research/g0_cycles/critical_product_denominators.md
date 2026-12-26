---
name: research/g0_cycles/critical_product_denominators
desc: |
  A proposed logarithmic gain in L14456(1) for primitive critical
  products of neighboring Christoffel words, using signed relations
  among several rotations.
tags: []
sources: []
created: 2026-12-26T00:08:17Z
updated: 2026-12-26T00:08:17Z
---

# research/g0_cycles/critical_product_denominators

[[research/g0_cycles/_index|..]]

***

## A proposed lower bound for the reduced denominator

The logarithmic gap in
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456(1)]]
concerns primitive products at the critical weight. The
[critical products draft](https://github.com/rbajaj5/critical-collatz-products/blob/147c7d7731da29330d42c405ed49625aab2a4ad4/Critical-Products.pdf)
proposes the following improvement. Its key step replaces a
difference of two cuts by a signed relation among several cuts.
The relation bounds the rank of a matrix of prefix counts. The
resulting recurrence would require fewer Fourier frequencies than
the period of the counts permits.

Put $\lambda=\log_3 2$. A lower Christoffel word of reduced slope
$j/m\in[0,1]$ has $\lfloor tj/m\rfloor$ ones in its first $t$ positions. The
upper word is the reversal. Take two lower words $a,b$ or two upper words
with lengths and weights $(\ell_a,k_a),(\ell_b,k_b)$ satisfying
$$
 |\ell_a k_b-\ell_b k_a|=1,\qquad k_a/\ell_a,\ k_b/\ell_b<\lambda.
$$
Let $w$ be a primitive concatenation using both blocks, of length $n$ and
weight $k=\lfloor n\lambda\rfloor$. Primitive means that the binary word is
not a proper power. Index bits from zero and set
$$
 N=\sum_{i:w_i=1}2^i3^{\sum_{j>i}w_j},\qquad D=2^n-3^k,\qquad q=D/\gcd(N,D).
$$
The proposed bound holds for all sufficiently large $n$, with an absolute
implied constant.
$$
 \boxed{\displaystyle\log_2 q\gg\sqrt n\,\frac{(\ln n)^{3/2}}{\ln\ln n}.}
$$
Here $q$ is the reduced denominator of the positive rational start $N/D$ for
branches $x/2$ and $(3x+1)/2$. The same-sign condition of L14456 implies the
two slope inequalities because the combined slope is below $\lambda$.

The gain over $\sqrt n\ln n$ is a factor of
$\sqrt{\ln n}/\ln\ln n$. The examples in L14456(1) have
$\log_2 q\ll\sqrt n(\ln n)^3/(\ln\ln n)^2$.

[Muralidhara Subbarao, Report I](https://github.com/muralisubbarao2/Collatzs-Conjecture-PlasmaAI-results-extended/blob/f898b0768b14ac7eac11c514b0347a1e08967399/Ram-Collatz-Plasma-I-Signed-Cycles.pdf)
excludes integer returns for mixed same-side products in Theorem 1.1
and gives a longest-block estimate for lower words in Theorem 6.1.
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]]
strengthens that estimate in both conventions. The proposed bound
here uses the full period under the narrower hypotheses above.

## What a small denominator would force

Write $J,K$ for the multiplicities of $a,b$, relabeling so that
$J\ell_a\ge n/2$.
Put $\rho=K/J$, $x=\ell_a\lambda-k_a$, $y=\ell_b\lambda-k_b$. Then
$$
 0<\delta=n\lambda-k=Jx+Ky<1,\qquad
 n\delta>JK|\ell_a y-\ell_b x|=JK .
$$
In particular $D=(1-3^{-\delta})2^n\ge(2\delta/3)2^n>2^n/(2n)$.

### Two facts from the exchange argument

Index the $a$ blocks cyclically. Let $g_i$ count the $b$ blocks between $a_i$
and $a_{i+1}$. Write $b_{i,p}=g_i+\cdots+g_{i+p-1}$, with $b_{i,0}=0$. At the
cut starting with $a_i$, form
$$
 A_i=\sum_{p=0}^{J-1}
  2^{p\ell_a+b_{i,p}\ell_b}\,3^{k-(p+1)k_a-b_{i,p}k_b}.
$$
Each exponent records the length before an $a$ block or the weight after it.
By
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|the two-cut calculation in L14456]],
$G=\gcd(N,D)$ divides every $A_i$ and distinct cuts give distinct values. To
recall the argument, for $V=(D,N)$ the concatenation identity gives
$V(r_i)=A_i V(a)+B_i V(b)$ at the rotation $r_i$. The exchange determinant is
a signed product of powers of two and three. Since $G$ is invariant under
rotation and prime to six, it divides both coefficients. Equal $A_i$ would
give equal $B_i$ by the first coordinate, hence identical rotations by the
parity encoding.

The slope condition on every suffix made of full blocks gives
$0<A_i\le J2^n$. Two distinct starts agreeing on full blocks of total length
$L$ therefore give
$$
 G2^L\le J2^n,\qquad \log_2 q\ge L-O(\ln n). \tag{1}
$$
Indeed the common contributions cancel and $G$ is odd.

### The longest gap

For clarity, the spacing estimate in L14456 follows by taking the rarer block
$u$, of length $\ell_u$ and multiplicity $R=\min(J,K)$. Some cyclic spacing
between its starts has bit length $L\ge n/R$. Cut just after the first $u$ in
that spacing. The coefficient of $V(u)$ at this cut is positive, divisible by
$G2^{L-\ell_u}$ and at most $R2^{n-\ell_u}$, since each complete suffix has
slope below $\lambda$. This works also for $R=1$. Hence
$$
 \log_2 q\ge n/\min(J,K)-O(\ln n).
$$

### Parameters for a contradiction

Let $f=(\ln n)^{3/2}/\ln\ln n$, $T=c\sqrt n f$, and fix $0<c<1$. Suppose
$\log_2 q<T/2$. For all sufficiently large $n$ the gap bound and $JK<n$ give
$$
 \min(J,K)\ge n/T,\quad \max(J,K)<T,\quad
 \rho\le T^2/n,\quad \ell_a\ge n/(2T).
$$
Take $h=\lceil T/\ell_a\rceil\le1+2TJ/n$ and $B=\lfloor n^{1/10}\rfloor$.
Then $h<B$ and $16B<J$. The argument will use $h$ initial blocks of type $a$
to control the next $B$.

## A bound on the rank of the prefix data

Call $i$ good if $b_{i,t}\le8t\rho$ at all three lengths $t=h,B,16B$. The
average of $b_{i,t}$ over $i$ is $t\rho$, so at least $5J/8$ starts are good.
On these rows consider the indicator columns
$$
 P_{p,j}(i)=\one_{\{b_{i,p}=j\}},\qquad
 0\le p<h,\quad 0\le j\le \lfloor8h\rho\rfloor.
$$
Their number $M$ satisfies
$$
 M\le h+8h^2\rho\ll 1+T^2/n=1+c^2 f^2. \tag{2}
$$
Indeed $h^2\rho\le2\rho+8T^2 JK/n^2$. Together with $J<T$, $JK<n$ and
$\rho\le T^2/n$ this gives $M\le1+82c^2 f^2$.

### Extending the span of the columns

Every column $P_{p,j}$ with $0\le p\le B$ and arbitrary $j\ge0$ lies in the
rational span of the initial $M$ columns on the good rows.

Choose a basis of integral vectors for the rational left nullspace with each
$\ell^1$ norm at most $(M+1)!$. To do this fix a nonsingular maximal minor of
size $m$ and express each remaining row in the span of its rows. Clearing the
determinant gives at most $m+1$ entries, each bounded by $m!$ by expansion.

For each such relation $v$, the first $h$ terms cancel in $\sum_i v_i A_i$,
since both exponents are fixed by $(p,j)$. Thus $G2^{h\ell_a}$ divides this
sum. Its absolute value is at most $(M+1)!\,J2^n$. But $G>2^{n-T/2}/(2n)$ and
$h\ell_a\ge T$. Since $\ln((M+1)!)=o(T)$, the sum vanishes exactly.

### Recovering the coefficients

On good rows all exponents $E=p\ell_a+j\ell_b$ through $p=B$ are at most
$9B\ell_a$, since $\rho\ell_b\le\ell_a$. Terms at $p\ge16B$ have
$E\ge16B\ell_a$. For $p<16B$ we have $j\le128B\rho$. Two distinct pairs in
this range are separated in $E$ by more than
$U=2+\lceil\log_2((M+1)!)\rceil$. Otherwise put
$\Delta W=\Delta p\,k_a+\Delta j\,k_b$. Then
$$
 |\lambda\Delta E-\Delta W|\le16Bx+128B\rho y\le144B/J<n^{-1/3}.
$$
If $\Delta E=0$, unimodularity forces identical pairs. Otherwise
[Matveev's bound (Theorem 3.1)](https://nyjm.albany.edu/j/2020/26-32v.pdf#page=4)
gives a lower bound $\gg(2+U)^{-C}$ for the same quantity with $C$ absolute,
impossible since $|\Delta W|\le U+1$ and $U$ is polylogarithmic. If
$\Delta W=0$, the lower bound is immediate.

Group equal pairs. Process every $E\le9B\ell_a$ in increasing order,
including terms with $p>B$. Divide by $2^E$ and reduce modulo $2^U$. Later
terms vanish, including the tail at $p\ge16B$ since $7B\ell_a>U$. The power
of three is odd. The remaining coefficient $\sum_i v_iP_{p,j}(i)$ is smaller
than $2^U$ in absolute value and hence zero. Repeating proves the claim by
orthogonality.

## From a short recurrence to periodic colors

Let $C_0=0$ and $C_{i+1}=C_i+g_i$ on the periodic extension of the gap list.
For an indeterminate $z$ the matrix
$$
 (z^{C_{i+t}})_{i\ {\mathrm{good}},\,0\le t\le B}
$$
has rank at most $M$ over $\mathbb Q(z)$. Divide each row by $z^{C_i}$ and
apply the claim to $\sum_j z^j P_{t,j}$. A cyclic interval of $2M+2$ starts
contains at least $M+1$ good ones by averaging. Wrapping around multiplies a
row by $z^K$, which preserves the rank bound.

Choose a nontrivial dependence among these rows and trim only leading and
trailing zeros. It gives a recurrence of order $1\le d\le2M+1$ on a segment
of $B+d+1$ consecutive monomials starting at a good $i_0$. Normalize by
$z^{-C_{i_0}}$ and reindex from zero. Nonzero endpoints extend it to a
two-sided sequence $F_t(z)$ over $\mathbb Q(z)$.

### Why the extension stays monomial

For independent $z,w$ the identities
$$
 F_t(z)F_t(w)=F_t(zw),\qquad F_t(z)F_t(1/z)=1
$$
hold on the segment. Each difference satisfies a reversible recurrence of
order at most $d^2+d$ by tensoring companion matrices and taking direct sums.
Since $B>d^2+d$, both identities hold everywhere. Thus $F_t=z^{e_t}$ with
$e_t\in\mathbb Z$. Indeed a nonzero rational function satisfying the first
identity has no root or pole away from zero and infinity, by varying the
second argument. The second identity excludes zero, and the first forces the
constant multiplier to be one.

Over an algebraic closure of $\mathbb Q(z)$, $F_t$ and its reciprocal are
exponential polynomials by Jordan form. Let $m$ annihilate the torsion of the
finitely generated group of their nonzero characteristic roots. On $t=r+mu$
the bases belong to a free abelian group. The resulting expressions form a
Laurent polynomial ring over the polynomial ring in $u$. Evaluation as
sequences is faithful by independence of polynomial multiples of distinct
exponentials, seen by applying shifts minus the other bases repeatedly. Their
product is one, so each is a scalar times a single Laurent monomial. Hence
$F_{r+mu}=a_r b_r^u$. Comparing $u=0,1$ shows
$$
 e_t=\alpha_r+\beta_r t\quad(t\equiv r\bmod m),\qquad m\alpha_r,m\beta_r\in\mathbb Z .
$$

### The number of frequencies

Color $t$ by $(\alpha_r,\beta_r)$, with least period $P$. For each $\beta$
expand the periodic function $\one_{\{\beta_r=\beta\}}z^{\alpha_r}$ in $P$th
roots of unity. In $F_t$ distinct pairs $(\beta,\zeta)$ give distinct bases
$z^\beta\zeta$, using one fixed $m$th root of $z$. Each base with nonzero
coefficient is a root of the recurrence polynomial, by independence of
distinct exponentials. At most $d$ occur. Distinct $z^\alpha$ are independent
over algebraic numbers, so the union $S$ of Fourier supports of all color
indicators has $|S|\le d$.

## The cost of a long period

Suppose $P\le B^{1/3}$. In the original segment the first $B$ gaps sum to at
most $8B\rho$. If adjacent slopes $\beta_r$ differ, gaps along one
progression modulo $P$ form an arithmetic progression with nonzero integer
step. Its nonnegative terms sum to $\gg(B/P)^2>8B\rho$ for large $n$,
impossible. If all slopes agree, the gaps repeat with period $P$ on the
segment. Starts $i_0$ and $i_0+P$ agree on at least $B-P$ full gaps. This
contradicts (1) since $(B-P)\ell_a\gg T$ with ratio tending to infinity and
$P<J$. Thus $P>B^{1/3}$.

### Counting frequencies of a finite coloring

Regard each color as a standard basis vector and take the discrete Fourier
transform on $\mathbb Z/P\mathbb Z$ coordinate by coordinate. The orders in
$S$ have least common multiple $P$. Since the indicators are rational, $S$ is
invariant under multiplication by units modulo $P$. Write $r=\omega(P)$. If
$r<\ln P/(4\ln\ln P)$, some order contains a prime power greater than
$(\ln P)^4$, giving at least half this many frequencies by conjugation.

Otherwise select the largest $\lceil r/2\rceil$ distinct primes of $P$. Each
has $p-1\ge V=c_0r\ln r$ by the prime number theorem. An order containing
$s\ge2$ selected primes contributes at least $V^s\ge sV^2/2$ frequencies. If
at least $r/4$ selected primes occur in such orders, then $|S|\gg rV^2$.

Otherwise at least $r/4$ selected primes are isolated, meaning no supported
order contains one alongside another selected prime. In prime-power
coordinates let $y$ collect every coordinate outside the isolated set,
including the unselected primes. At fixed $y$ the indicator vector is a
constant plus a sum of functions of individual isolated coordinates. At most
one can vary, since four standard basis vectors forming a parallelogram must
have equal opposite multisets. Let $\delta_p$ be the fraction of $y$ for
which coordinate $p$ varies. Minimality of $P$ gives $\delta_p>0$, and
$\sum_p\delta_p\le1$.

For each such prime, choose a nonzero partial frequency there with a
nonvanishing scalar coefficient function of $y$. Its support fraction is at
most $\delta_p$, so Cauchy–Schwarz and Parseval give at least $1/\delta_p$
frequencies in $y$. By the Chinese remainder theorem, units acting on the
$p$-coordinate alone fix every other coordinate. Conjugation therefore
multiplies this number by at least $p-1$. These sets are disjoint between
isolated primes. Hence $|S|\ge V\sum_p1/\delta_p\ge V(r/4)^2$. In all cases
$$
 2M+1\ge d\ge |S|\gg\frac{(\ln P)^3}{(\ln\ln P)^2}\gg f^2.
$$
This contradicts (2) for sufficiently small fixed $c$, proving the proposed
bound.

## Standing

This reports the argument of the linked draft at revision
[147c7d7](https://github.com/rbajaj5/critical-collatz-products/commit/147c7d7731da29330d42c405ed49625aab2a4ad4).
The source is an AI-assisted draft by rbajaj5 with OpenAI Codex.
The Codex reader preparing this report (GPT-6) read the full
statement and proof and participated in the drafting, so the
reading is not independent. This is a report of that argument.
No verification record is filed and the report has no tier.
The argument uses no computational premise.

## What this leaves open

The argument leaves a logarithmic gap to the primitive examples.
It gives no change to the moment formula in L14456(2) and no
bound of this strength for general parity words. Integer cycles
were already excluded in the stated family.
