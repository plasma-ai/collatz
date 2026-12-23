---
name: theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/_proof
desc: |
  Enumerate exact residue classes by two lists of subset sums.
  After shortening a putative failure, a repeated halving word
  in one octave would force both a large power of three in the
  endpoint difference and a smaller upper bound on that difference.
tags: []
sources: []
created: 2026-12-23T03:04:04Z
updated: 2026-12-23T03:04:04Z
---

# theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/_proof

***

Use the [statement's notation](_index.md). Sections 1 and 2
reduce the finite claim to integer arithmetic. For the restriction
at arbitrary length we use the branch order and word count of
[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348(a,c)]]
and a finite calculation of gaps on a circle.

## 1. Which cumulative halving counts are possible?

Let $A_j$ be the total number of halvings in the first $j$ odd
returns, with $A_0=0$. Write $C_j=3^j/2^{A_j}$ and
$f_j=\lfloor\log_2 3^j\rfloor$. Iteration gives
$$
 x_j=C_j\left(x+\frac13\sum_{i=0}^{j-1} C_i^{-1}\right).
 \tag{1}
$$
Put $D_j=2^{f_j+1}$ and
$$
 B_n=\max\left(1,\max_{1\le j\le n+1}
  \left\lfloor\frac{j3^j}{3(D_j-3^j)}\right\rfloor\right).
$$
For $x>B_n$, staying in $[x,8x/3)$ through return $n$ is
equivalent to $1\le C_j<8/3$ throughout.

Suppose just one test passes through $n$. At the first date
$j$ where the other fails, $C_i\ge1$ for all $i<j$, so the
additive term inside the parentheses in (1) is at most $j/3$.
It is positive, leaving two possibilities. If $C_j<1$
but $x_j\ge x$, then $2^{A_j}\ge D_j$, so
$$
 (D_j-3^j)x\le j3^j/3.
$$
If $C_j<8/3$ but $x_j\ge8x/3$, then
$2^{A_j+3}>3^{j+1}$, hence $2^{A_j+3}\ge D_{j+1}$ and
$$
 (D_{j+1}-3^{j+1})x\le j3^{j+1}/3.
$$
Either inequality gives $x\le B_n$.

The coefficient test allows exactly
$$
 A_j=f_j-e_j,\qquad e_0=0,\qquad e_j\in\{0,1\},
 \qquad e_j=1\ \Longrightarrow\ f_{j+1}=f_j+1.
 \tag{2}
$$
In fact $C_j\ge1$ gives $A_j\le f_j$, and $A_j\le f_j-2$
would give $C_j\ge4$. Subtracting one from $f_j$ is allowed
for $j\ge1$ just when $3^j/2^{f_j}<4/3$, equivalent to the
condition in (2). In that case $3^{j-1}<2^{f_j-1}$, so
$f_j-f_{j-1}=2$. Thus even a reduction by one leaves
$A_j>A_{j-1}$, independently of all other choices.

## 2. Exact minimum for a fixed number of returns

Fix a choice in (2). Put $D=2^{A_n}$ and $m=2D$. Multiplying
(1) by $2^{A_j}$ gives the numerator
$$
 U_j=3^jx+\sum_{i<j}3^{j-1-i}2^{A_i}.
$$
The word is realized exactly when $U_n\equiv D\pmod m$.
Necessity follows from oddness of $x_n$. For sufficiency,
$U_{j+1}=3U_j+2^{A_j}$ and $A_{j+1}>A_j$ show backwards
that $U_j\equiv2^{A_j}\pmod{2^{A_j+1}}$ for every $j$,
including $j=0$. Dividing by the prescribed powers of two
therefore gives odd integers with the required transitions.

Each choice has one residue class of starts modulo $m$ since
$3^n$ is invertible. This also proves existence of $M(n)$ for
every $n$ by taking all $e_j=0$ and a representative above
$B_n$. Let $B\ge B_n$ be an integer. For each terminal choice
$A_n$, the least start above $B$ for given internal choices is
$$
 B+1+\left[b+\sum_{0<j<n} e_j\,2^{f_j-1}3^{-j-1}\right]_m,
 \qquad
 b=D-B-1-\sum_{0\le j<n}2^{f_j}3^{-j-1}.
 \tag{3}
$$
Here brackets take the least nonnegative residue and negative
powers denote modular inverses. Multiplication by $3^{-n}$
fixes $D$ modulo $2D$. An internal change from $f_j$ to
$f_j-1$ subtracts half of the corresponding term in the
numerator, giving the positive sign in (3).

The [finite check](evidence/_index.md) verifies $B_{92}\le6700$
and uses $B=6700$ for all rows. It first tests all odd
$3\le x\le B$ by direct iteration. When none pass, for each
allowed $A_n$ split the optional internal indices alternately
between two lists. Form all subset sums on each side modulo
$m$ by adjoining a translate of the current list for each new
weight. Sort the right list. For a left sum $u$ the best
right sum is the first one at or above $[-b-u]_m$, taking
the least right sum plus $m$ if the search runs past the end.
The distance to that successor is exactly the least bracket
in (3) for this $u$. This tests all choices without discarding
any bits. At $n=92$ there are $38$ optional internal indices,
so each list has $2^{19}$ entries.

The table gives the minima and the integers $v$ satisfying
$3^v<M(n)^2\le3^{v+1}$. The check also iterates each displayed
start directly.

| $n$ | $M(n)$ | $v$ |
| ---: | ---: | ---: |
| 1 | 3 | 1 |
| 2 | 7 | 3 |
| 4 | 27 | 5 |
| 6 | 71 | 7 |
| 8 | 859 | 12 |
| 12 | 33627 | 18 |
| 18 | 844871 | 24 |
| 22 | 73271131 | 32 |
| 31 | 63241342887 | 45 |
| 45 | 5533916121982811 | 65 |
| 65 | 135451958077745595613179 | 96 |
| 92 | 321637874265795117872759933291431 | 136 |

The sets of qualifying starts decrease with length. Thus
$M(j)^2\ge M(n)^2>3^v\ge3^j$ for $n\le j\le v$, and these
intervals cover every integer from $1$ through $136$.

## 3. Shortening and distinctness

Suppose $x^2\le3^n$ and all $n+1$ odd sites lie in
$[x,8x/3)$. Take the least $N$ with $3^N\ge x^2$. Then
$$
 137\le N\le n,\qquad 3^{(N-1)/2}<x\le3^{N/2}.
$$
A segment of at least $n-4$ sites loses at most $n-N$ sites
when intersected with $x_0,\ldots,x_N$. If its maximum is
at most twice its minimum, select $N-4$ consecutive remaining
sites. They lie in $[z,2z)$ for their minimum $z$, since an
odd integer cannot be twice another odd integer.

These sites are distinct. Otherwise they contain a full
cycle with minimum $u\ge z$ and maximum $v<2u$. Let $p$ be
its least period and $A$ its total halving count. In
$[u,2u)$, L348(a) applies since $u\ge x>3^{68}$. The only
possible branches use one or two halvings. The first increases
its input and the second decreases it for inputs above one.
Both must occur, so $p\ge2$ and $A\ge3$.

In sorted order the lower inputs use one halving and the
upper inputs two. Each branch preserves order and every image
on the first branch lies above every image on the second.
Thus the permutation is a cyclic shift. It acts transitively
on the sites, hence also on their circularly adjacent pairs.
The pair $(v,u)$ maps to an increasing adjacent pair with gap
$$
 g=S(u)-S(v)=\frac{3(2u-v)+1}{4}.
$$
Only the pair straddling the branch cut maps to $(v,u)$.
Therefore the next $p-2$ steps use a common branch on both
members of the pair. Along the lap starting at $u$ the first
step uses one halving and the last, landing at $u$, uses two.
The gap just before this last step is
$w=3^{p-2}g/2^{A-3}$. The lower and upper members now map
to $v$ and $u$ respectively, so $2u-v=3w/2$. Substitution
gives
$$
 (2^A-3^p)g=2^{A-2}.
$$
Since $g$ is a positive integer, the positive odd factor
$2^A-3^p$ is one. Yet $3^p+1$ is either two or four modulo
eight, impossible for $2^A$.

## 4. The endpoints of two equal words

Set $\ell=\lfloor(N-6)/2\rfloor\ge65$. The $N-4$ sites give
$N-4-\ell\ge\ell+2$ occurrences of words of $\ell$ halving
counts. By L348(c) with floor $z$ at most $\ell+1$ words occur.
Take two equal occurrences, writing their sites as
$y_t<y'_t$ for $0\le t\le\ell$. The common branches preserve
order and decrease the ratio, since
$$
 \frac{y'_{t+1}}{y_{t+1}}=\frac{3y'_t+1}{3y_t+1}
 <\frac{y'_t}{y_t}.
$$

For $0\le t\le52$ reduce $(y_0/z)3^t$ by a power of two
to $r_t\in[1,2)$. On the circle of binary logarithms modulo
one this just translates the points given by $3^t/2^{f_t}$.
Sorting these last fractions and appending $2$ after the
largest gives maximum successive ratio
$$
 G=\frac{531441}{524288}.
$$
This includes the gap back to $1$. Put $H=10001/10000$.
Every closed arc of length $\log_2 G$ contains a point, so
some $r_t$ lies in $[2/(HG),2/H]$. At that date
$$
 1\le\prod_{s<t}\left(1+\frac1{3y_s}\right)
 \le (1-52/(3x))^{-1}<H.
$$
The middle inequality follows by bounding each factor by
$(1-1/(3x))^{-1}$ and using Bernoulli's inequality.
By the odd return formula $y_t/z$ equals $(y_0/z)3^t$
times this product divided by a power of two. Since $r_t$
times the product stays in $[1,2)$, it equals $y_t/z$.
Since $y'_t<2z$, we have
$$
 \frac{y'_\ell}{y_\ell}\le\frac{y'_t}{y_t}<HG<\frac{73}{72},
 \qquad 0<y'_\ell-y_\ell<\frac{8x}{3\cdot72}=\frac{x}{27}.
$$

If $a$ is the common total of the $\ell$ letters, subtraction
gives $2^a(y'_\ell-y_\ell)=3^\ell(y'_0-y_0)$. Thus the
endpoint difference is a nonzero even multiple of $3^\ell$.
But $\ell\ge(N-7)/2$ implies
$$
 y'_\ell-y_\ell\ge2\cdot3^\ell
 \ge\frac{2x}{3^{7/2}}>\frac{x}{27}.
$$
This contradiction excludes every proposed segment, including
when the two occurrences overlap.
