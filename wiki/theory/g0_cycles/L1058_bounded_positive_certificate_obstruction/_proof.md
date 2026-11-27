---
name: theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_proof
desc: "A compact 2-adic obstruction to bounded positive sums, its realization by contracting blocks, and exact four-term counterexamples."
tags: []
sources: []
created: 2026-10-24T12:57:39Z
updated: 2026-10-24T12:57:39Z
---

# theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_proof

***

## 1. A finite 2-adic obstruction for each positive mass

Fix an integer $t\ge1$ and let

$$
\mathcal C=\{0\}\cup\{(2/3)^d:d=1,2,\ldots\}\subset\mathbb Z_2.
$$

This is a compact set: its only accumulation point is zero. Its $t$-fold
sum is compact too. The integer $t$ is not in that sum. Indeed, a putative
equality is an equality of rational numbers, and each of its $t$ summands
is either zero or at most $2/3$ in the real ordering. Their real sum is
at most $2t/3<t$.

Consequently, for some integer $B_t\ge1$, no choice $u_1,\ldots,u_t$ in
$\mathcal C$ has $\sum u_i\equiv t\pmod{2^{B_t}}$. Otherwise choose
such a tuple for every modulus and take a convergent subsequence in
$\mathcal C^t$; its sum would be $t$ in $\mathbb Z_2$.

This bound is effective by terminating finite search. For each $B$, form

$$
R_B=\{0\}\cup\{2^d3^{-d}\bmod 2^B:1\le d<B\}.
\tag{1}
$$

Every larger $d$ contributes zero. Test whether the $t$-fold residue sumset
contains $t\bmod2^B$, increasing $B$ until it does not. Compactness proves
termination, without providing an efficient uniform formula for $B_t$.

Given $T$, choose $B\ge B_t$ for every $1\le t\le T$ and put
$L=2^{B-1}$. Let $s$ be the integer determined by
$3^{s-1}\le T<3^s$, and set $M=2\cdot3^{s-1}$.

## 2. Local residues of a long block

A block $(k,\ell)$ means the odd-step letters
$(1^{k-1},\ell+1)$. Its starting value $a$ and next block's starting
value $b$ satisfy

$$
2^{k+\ell}b=3^k a+3^k-2^k.
\tag{2}
$$

Every rational orbit value arising from a positive word is a 2-adic and
3-adic unit: its odd numerator and conductor are both prime to 6.
For a point $x$ in this block, let $d\in\{1,\ldots,k\}$ count
the odd steps remaining through the block's last step. Solving that suffix
of (2) gives the exact identity

$$
x+1=(2/3)^d(1+2^\ell b).
\tag{3}
$$

If every $\ell\ge B-1$, then
$x\equiv(2/3)^d-1\pmod{2^B}$. For a positive sum $z$ with total
coefficient mass $t\le T$, repetition of a point is allowed, so (1)
implies

$$
v_2(z)<B.
\tag{4}
$$

If every $\ell$ is a multiple of $M$, then $2^\ell\equiv1\pmod{3^s}$.
Every odd-step letter $e$ thus satisfies $2^{e-1}\equiv1\pmod{3^s}$.
Writing $y=x+1$, the recurrence is

$$
2^e y_{\rm next}=3y+(2^e-2).
$$

After one circuit, the multiplier of the initial $y$ in this congruence
is divisible by 3, while every inhomogeneous term vanishes modulo $3^s$.
Thus $y\equiv0\pmod{3^s}$ at every point. It follows that
$z\equiv-t\pmod{3^s}$ and

$$
v_3(z)=v_3(t), \qquad 1\le t\le T<3^s.
\tag{5}
$$

If in addition every real orbit value exceeds $L$, then (4)--(5) give

$$
H(z)\ge\frac{z}{2^{B-1}3^{v_3(t)}}
>\frac{tL}{2^{B-1}3^{v_3(t)}}\ge1.
\tag{6}
$$

The remaining construction must simultaneously provide the block lengths,
the real lower bound, primitivity, and nonintegrality.

## 3. Realizing the residues with positive contracting blocks

For $(k,\ell)$ with $2^{k+\ell}>3^k$, the affine block map in (2)
is a strict increasing contraction. Its fixed point is

$$
r_1=\frac{3^k-2^k}{2^{k+\ell}-3^k}
=\frac{1-(2/3)^k}{\exp(\lambda)-1},
\qquad \lambda=\ell\log2-k\log(3/2)>0.
\tag{7}
$$

The doubled block $(2k,2\ell)$ has fixed point

$$
r_2=\frac{1-(2/3)^{2k}}{\exp(2\lambda)-1}<r_1.
\tag{8}
$$

For the strict inequality, cancel $3^k-2^k$ to obtain
$r_2/r_1=(3^k+2^k)/(2^{k+\ell}+3^k)<1$.

Choose a positive real $\delta$ sufficiently small that
$\exp(2\delta)-1<1/(2L)$. There are arbitrarily large $k$ and
positive multiples $\ell$ of $M$ for which

$$
\delta/2<\lambda<\delta.
\tag{9}
$$

Here is the elementary approximation input. The number
$\theta=\log(3/2)/(M\log2)$ is irrational, since a rational equality
would imply an equality between a positive power of 3 and a power of 2.
Fractional parts of positive multiples of an irrational number are dense
modulo one. One proof takes the closure of its integer multiples: it is a
closed subgroup of the circle; the pigeonhole principle gives arbitrarily
small nonzero members, whose successive multiples meet every interval.
Thus that closure is the whole circle. Positive multiples have the same
closure, since a sequence of positive multiples tends to zero and hence
approximates every fixed negative multiple after translation. The same
argument applies to every tail, so each open interval is hit at arbitrarily
large indices. Apply it to

$$
1-\frac{\delta}{M\log2}<\{k\theta\}
<1-\frac{\delta}{2M\log2}
$$

and set $\ell=M\lceil k\theta\rceil$. Shrink $\delta$ beforehand
if necessary so this interval lies in $(0,1)$.

Take $k$ sufficiently large that $\ell\ge B-1$,
$(2/3)^{2k}<1/2$, and
$2^k>1/(\exp(\delta/2)-1)$. Equations (7)--(9) give

$$
L<r_2<r_1<2^k.
\tag{10}
$$

For the prescribed $m\ge2$, concatenate $m-1$ copies of $(k,\ell)$
and one copy of $(2k,2\ell)$. The circuit is a strict contraction,
so it has a unique fixed point. Each block map preserves $[r_2,r_1]$;
the presence of both different fixed points puts every block-start value
strictly between its endpoints. Within a block, the intermediate odd
values increase by $x\mapsto(3x+1)/2$. All orbit values therefore exceed
$L$. The whole conductor is positive, and all block even-run lengths
satisfy the congruence and size conditions of Section 2. Equation (6)
proves the asserted absence of bounded positive-sum certificates.

There is exactly one letter $2\ell+1$ and all other letters larger than
one equal $\ell+1$. Hence the word is primitive and has exactly $m$
blocks.

## 4. Nonintegrality and the pair-or-sum boundary

Let $a$ be the first short block's start and $b$ the long block's start.
They are distinct. Otherwise the $m-1$ short blocks would fix their common
value, forcing it to be $r_1$, while the long block would force $r_2$.
Both starts have at least $k-1$ following letters equal to one. Denote
the points after these letters by $a',b'$. Then

$$
3^{k-1}(a-b)=2^{k-1}(a'-b').
$$

Both endpoints are odd 2-adic units, so $v_2(a-b)\ge k$.
Their difference is 3-adically integral as well. From (10),

$$
0<H(a-b)\le\frac{|a-b|}{2^k}<1.
\tag{11}
$$

An integer orbit cannot have this nonzero difference: every nonzero
S-integer has $H\ge1$. Thus the orbit has reduced denominator greater
than one. This also proves explicitly why the construction does not
refute a supplier allowing pair differences as an alternative to positive
sums.

## 5. Explicit four-term witnesses

For $t=4$, (1) excludes 4 at $B=13$. The set $R_{13}$ has 13 elements;
none of its $\binom{16}{4}=1820$ unordered four-sums with repetition is
4 modulo 8192. The evidence recomputes every one. Consequently every
word whose even-run lengths are even and at least 12 satisfies
$v_2(x_i+x_j+x_k+x_l)\le12$ and $v_3(x_i+x_j+x_k+x_l)=0$.
If its minimum exceeds 1024, every such sum has norm greater than one.
This explicit criterion concerns total mass exactly four. The construction
for all masses $1\le t\le T$ uses the stronger congruence modulus in
Section 2.

Take the two blocks

$$
U=(2301,1346),\qquad V=(3631,2124).
$$

Exact integer comparisons give, for both $(k,\ell)$,

$$
0<2^{k+\ell}-3^k,\qquad
1024<\frac{3^k-2^k}{2^{k+\ell}-3^k}<2048.
\tag{12}
$$

For every $m\ge2$, the word $U^{m-1}V$ is primitive and its block
starts lie between these distinct fixed points. Hence its minimum exceeds
1024 and it has no four-term certificate. Its totals are

$$
K=2301m+1330,\qquad A=3647m+2108.
$$

The coefficient determinant is $2301\cdot2108-3647\cdot1330=-2$.
Thus $\gcd(K,A)=1$ for odd $m$, and equals 2 for even $m$ (the totals
then are both even). In particular $m=3$ gives $(K,A)=(8233,13049)$;
the exact comparison $2^{A-1}<3^K<2^A$ puts it in the first positive
cell. Its nonintegrality follows as in (11): two distinct block starts
differ by less than 1024, while they share at least 2300 following ones.
No expansion of this long word is needed for the proof or checker.

A smaller four-term counterword, not subject to the long-block criterion,
has blocks $(9,2),(18,18),(27,12)$. It has $K=54$, $A=86$,

$$
\Delta=19221515452296207490805095,\qquad
\gcd(\rho,\Delta)=5.
$$

Its $\binom{57}{4}=395010$ four-sums have minimum 6-free numerator

$$
34602749839507135849211105>\Delta.
$$

At zero-based indices $(0,4,5,7)$ this minimum is attained by a numerator
$35433215835655307109592171520$, whose 2-adic valuation is 10.
All letters are odd, so no four-sum numerator is divisible by 3.
The evidence derives every rotation directly from the defining sum and
enumerates all index multisets. This proves the finite claim independently
of the smooth-modulus discovery method.

## Controls and verification scope

The argument uses positive rational values to obtain nonvanishing and the
real lower bound. It does not infer integer solutionhood from those
conditions. That assumption is consumed only in (11), where an actual
integer difference cannot have norm below one. The negative $3x+1$
cycles and positive $3x-1$ cycles violate the positive $3x+1$ domain;
the $5x+1$ controls violate its multiplier. Each remains integral and
has no forbidden nonzero certificate. The evidence checks the stated
control cycles directly.

The general construction, compactness step, and density argument are
author-recorded proofs, not independently reviewed. Executable checks
establish the finite residue obstruction, block comparisons, the small
counterexample and the controls. They make no assertion that a finite
sample verifies the universal quantifiers in Sections 1--4.
