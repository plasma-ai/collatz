---
name: theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof
desc: |
  Delete one step from each selected rise to bound the variation
  of a strip around the odd counts minus their critical trend.
  Apply the local lower bound and remove the length cutoff.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-23T03:37:38Z
---

# theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof

***

Use the segment of
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_index|L14152]].
The case $N=0$ is immediate. Write $J_i$ for the number of odd
inputs before $i$, $s_i=J_i-\lambda i$ and $\theta=\log_2 3$.
Since $\lambda$ is irrational, a block $[u,v)$ exceeds its ceiling
exactly when $s_v-s_u>1$. Its affine slope is $3^{s_v-s_u}$.
Let $\Upsilon$ be the minimum of $\sum_{i<N}|\psi_{i+1}-\psi_i|$
over the compact box $s_i-1\le\psi_i\le s_i$.

## Counting the motion

We use the disjoint selection in `prop_rising_strip_variation`
with the harmonic estimate below. All rising block labels are in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
By the product formula after `def_state_offset_correction`
in `paper/parts/front_matter/conventions_and_engines.tex`,
$$
 \log_2 x_i=\log_2 x+\theta s_i+E_i,\qquad
 0\le E_i\le\frac1{3\ln2}\sum_{j<i}\frac1{x_j}
      \ll \log_2(N+1).
$$
Indeed the $x_j$ are distinct positive integers, so the sum is at
most the $N$th harmonic sum. Take $\psi$ attaining the minimum.
Since $\psi_0\le0$, we have $s_i\le1+\Upsilon$.

Fix integers $q\ge1$ and $r\ge q\lambda$, and put
$\beta=r/q-\lambda$. Let $M_q$ restrict $M$ to lengths at most $q$.
Among eligible rising blocks choose one ending earliest. Delete
its last step and repeat on the part strictly after that step.
Every eligible block remaining at each choice either contains
the deleted step or lies entirely to its right. The chosen blocks
are disjoint and the deletions meet every eligible block. Hence
there are exactly $M_q$ deletions.

Within each remaining piece every interval of length $h\le q$
obeys its ceiling, since any violation contains a minimal one.
Thus its odd count is at most $\lceil rh/q\rceil$. For $h>q$
write $h=aq+d$ with $0\le d<q$. The $a$ full blocks and the
remainder give the same bound $ar+\lceil rd/q\rceil$ since $r$
is an integer. On the piece starting at $u$ take
$$
                  \psi_i=\beta i+\min_{u\le j\le i}(s_j-\beta j).
$$
The difference $s_i-\psi_i$ is the maximum of
$J_i-J_j-r(i-j)/q$ over those $j$. It lies in $[0,1]$ by the count
bound and the choice $j=i$. The same formula works at isolated
sites. Within a piece an increase is at most $\beta$. At a deletion
the new value is $s_{i+1}$, at most $2-\lambda$ above $\psi_i$.
Also $\psi_0=0$. The height formula and $x_N\ge1$ give
$$
          -\psi_N\le1-s_N\le C_0(1+\log_2 x+\log_2(N+1))
$$
for an absolute $C_0$. Twice the total positive
increase minus the net change bounds the minimum variation, so
$$
 \Upsilon\le 2N\beta+2(2-\lambda)M_q
                  +O(1+\log_2 x+\log_2(N+1)).
$$

Take $q=N$ and $r=\lceil q\lambda\rceil$. Then $M_q=M$
and $0\le N\beta<1$. Write $L=2+\log_2 x+M$. Thus
$$
     \Upsilon+\max_{i\le N}\log_2 x_i\ll L+\ln(2N).             \tag{1}
$$

## From the score range to a length bound

For large integers $B$ write $b=\ln B$ and set
$$
 \delta(B)=10^{-4}\min_{1\le j\le\lceil1000b\rceil}\|j\lambda\|,
 \qquad R(B)=A_0\frac{b^4}{(\ln b)^3},\qquad
 l(B)=\lfloor B R(B)\rfloor .
$$
Here $\|\cdot\|$ denotes distance to the nearest integer. The
estimate `lem_irrationality_log3_2` gives $\delta(B)\gg b^{-4.12}$
and the
pigeonhole principle gives $\delta(B)\ll1/b$.

**Range estimate.** There are absolute constants $A_0,B_0>0$ such
that from every positive integer of binary exponent
$B=\lfloor\log_2 x\rfloor\ge B_0$, even allowing repetitions,
$$
       \max_{0\le i\le l(B)}s_i-\min_{0\le i\le l(B)}s_i
          >1+\delta(B).                                      \tag{2}
$$
We prove (2) below. First apply it to the distinct segment.
With (1) in hand, take $B_0$ to be an integer large enough that $l(B)$ is
nondecreasing for $B\ge B_0$. Choose an integer
$H\asymp L+\ln(2N)$ at least $B_0$ and at least the left
side of (1).

Partition the original $N$ steps into blocks of $l(H)$ steps
and at most one shorter remainder. Fewer than $2^{B_0}$ blocks
start below $2^{B_0}$ by distinctness. On every other full block
starting at $u$ use (2) with $B=\lfloor\log_2 x_u\rfloor\le H$.
The first $l(B)$ steps already give range greater than
$1+\delta(H)$, since $\delta$ is nonincreasing and subtracting
$s_u$ preserves the range. For a minimizing $\psi$ the residual
$s_i-\psi_i$ lies in $[0,1]$. Thus between the two extrema
$\psi$ varies by more than $\delta(H)$ in absolute value,
whichever comes first. Summing over disjoint increments gives
$$
 N\le l(H)\left(1+2^{B_0}+\frac{\Upsilon}{\delta(H)}\right)
   \ll H^2\frac{(\ln H)^{8.12}}{(\ln\ln H)^3}.
$$
If $L<\ln(2N)$ the right side is $o(N)$ as $N$ grows, so $N$
is absolutely bounded. Otherwise $H\asymp L$. This proves
the stated bound for large $L$, including the weaker consequence
with power $30$. On bounded ranges of $L\ge2$
the same argument bounds $N$ absolutely and the factor
$L^2(\ln L)^{8.12}/(\ln\ln(2L))^3$ is bounded away from zero.

## A sparse difference

We now prove (2). Fix $A_0$ sufficiently large as specified
below and take $B$ large depending on $A_0$. Write
$\delta=\delta(B)$, $R=R(B)$ and $D=\lfloor BR/2\rfloor$.
Suppose the range is at most $1+\delta$. Since $s_0=0$,
the product bound $x_i\ge x3^{s_i}$ gives $x_i\gg2^B$.
Thus the total logarithmic correction is $O(BR2^{-B})$
and $x_i\asymp2^B$ throughout, without using distinctness.

One rational approximation gives the grid for all the counts.
With $Q=\lceil b^{30}\rceil$, pigeonhole the fractional parts
of $j\lambda$ for $0\le j\le Q$ in $Q$ equal intervals and
reduce the resulting fraction $p/q$. Then
$$
 1\le q\le Q,\qquad q^{-4.12}\ll|q\lambda-p|\le1/Q,
 \qquad q\gg b^7,\qquad 1/q=o(\delta).
$$
Any $q$ consecutive phases $-i\lambda$ modulo one are within
$1/q$ of a translated complete grid of mesh $1/q$. Keep the
first phase fixed and replace the increment by $-p/q$.
Thus every arc of length $a$ contains $aq+O(1)$ phases.

In the first $q$ dates there is a score strictly between
$2\delta$ and $4\delta$ above the minimum over the full interval.
Indeed $s_i\equiv-i\lambda\bmod1$, so the grid gives a phase
there since $q\delta\to\infty$. Its lift relative to the minimum
is unique in $[0,1+\delta]$. Restart there, using
$x_i,J_i,s_i$ for the new states, counts and scores. Keep $B$
unchanged. We have $-4\delta<s_i<1-\delta$ and room for
$D+q$ further steps since $q=o(B)$.

Put $z_i=(2x_i+1)3^{-J_i}$ through $D+q$ and
$d_i=3^p z_{i+q}-z_i$ for $0\le i\le D$.
On both branches $2z_i-z_{i-1}=3^{-J_i}$ for $i\ge1$.
Both $J_i$ and $J_{i+q}-p$ lie in
$(\lambda i-5\delta,\lambda i+1)$, so $J_q=p$ at $i=0$.
Let $a_i$ be the nearest integer to $\lambda i$. If the counts
differ they are $a_i,a_i+1$ in some order and
$|\lambda i-a_i|\le5\delta$. Hence for $1\le i\le D$
$$
 2d_i-d_{i-1}=3^{p-J_{i+q}}-3^{-J_i}=2e_i3^{-a_i-1},
 \qquad e_i\in\{0,1,-1\}.
$$
Multiplying by $3\cdot2^{i-1}$ and summing gives
$$
 \begin{aligned}
 Z+S(2,3)&=3\cdot2^D d_D,\qquad Z=3d_0=6(x_q-x_0),\\
 S(X,Y)&=\sum_{i=1}^D e_i X^iY^{-a_i}.
 \end{aligned}                                              \tag{3}
$$
The term $3\cdot2^D d_D$ has $2$-adic valuation at least $D$.
Also $2^q z_q=z_0+\frac12\sum_{i=1}^q3^{-s_i}=z_0+O(q)$, so
$$
 d_0=(3^p2^{-q}-1)z_0+O(q),\qquad |Z|=2^{B+o(B)} .
$$
Indeed $|3^p2^{-q}-1|\gg|p-q\lambda|\gg q^{-4.12}$ and
$z_0\asymp2^B$. We will contradict this size by recovering
the value $-Z$ from a rational function of small degree.

## Two polynomial approximations

Give $X^iY^j$ weight $\lambda i+j$, so its value at $(2,3)$
is three to that power. For each $m\in\{8B,D\}$ put
$h=\lfloor3m/4\rfloor$. Seek an integral polynomial $A$,
Laurent in $Y$, supported on
$$
              0\le i\le h,\qquad |\lambda i+j|\le20\delta,
$$
such that the coefficients of $AS$ with $h<i<m$ vanish.
All weights in $AS$ have absolute value at most $26\delta$.
Each of these strips permits at most one $j$ per $i$.
By the grid count the number of unknowns is
$$
 40\delta(h+1)+O(m/q+q)=(30+o(1))m\delta .
$$
The number of equations is at most
$52\delta(m-h)+O(m/q+q)=(13+o(1))m\delta$. Here the complete
blocks each cost $O(1)$ in the count, the incomplete block
costs $O(q)$ and $m/q+q=o(m\delta)$ at both lengths.

The matrix entries are $0,\pm1$. On integer vectors with
coordinates from $0$ to $B^{10}$ each output coordinate has
at most $B^{13}$ values since $D=o(B^2)$. As
$10\cdot30>13\cdot13$, two vectors give the same output.
Subtract to obtain $A\ne0$ with coefficients bounded in
absolute value by $B^{10}$. Let $P$ be the truncation of $AS$
through degree $h$ in $X$. Its coefficients have absolute
value at most $B^{12}$, and
$$
                    \operatorname{ord}_X(AS-P)\ge m .
$$
Since $P+ZA=A(S+Z)-(AS-P)$, (3) shows that $(P+ZA)(2,3)$
has $2$-adic valuation at least $m$. All powers of $Y$ have
odd denominator there.
Multiplying by $3^{\lceil\lambda h+1\rceil}$ gives an integer
still divisible by $2^m$. Every monomial before clearing has
bounded real value. Thus this integer has absolute value at
most $2^{B+h+o(B)}<2^m$, since $m-h\ge2B$. It is zero.

Index the two pairs by $1,2$ in order of increasing $m$.
The polynomials $A_1,A_2$ and $P_1 A_2-P_2 A_1$ have
coefficients bounded in absolute value by $B^{25}$ and
weight width at most $92\delta$. Indeed each convolution
uses at most $B^2$ terms per coefficient and its weights
lie between $-46\delta$ and $46\delta$. In any such support
two distinct terms differ in first exponent by more than
$1000b$. Equal first exponents would give weight difference
at least one, and a nonzero gap at most $1000b$ gives at least
$10^4\delta$ by definition of $\delta$. Since
$25\log_2 B<1000b$, the term of least first exponent has
strictly least $2$-adic valuation at $(2,3)$ whenever the
support is nonempty. Thus both $A_i$ survive evaluation and
both $P_i$ do too, since $Z\ne0$. The cross product vanishes
there, so it vanishes identically.

Reduce the common fraction $P_i/A_i=G/F$ in the unique
factorization domain $\mathbb Z[X^{\pm1},Y^{\pm1}]$, including
integer contents. Then $(P_i,A_i)=(D_i G,D_i F)$ with integral
Laurent multipliers $D_i$. Normalize $\operatorname{ord}_X F=0$.
Now $\operatorname{ord}_X D_i=\operatorname{ord}_X A_i\ge0$
and $\operatorname{ord}_X G\ge1$ since $P_i$ is a nonzero
truncation of $A_i S$. The short pair gives
$\deg_X F,\deg_X G\le6B$.

Extreme weights add under multiplication, since irrationality
makes each extreme term unique. Thus $F$ has weight width
at most $40\delta$. Its sole term at first degree zero can be
made constant by shifting $F,G$ by a common power of $Y$.
Since $F$ now contains weight zero, the weights of each $D_i$
lie in $[-20\delta,20\delta]$, so those of $G$ have absolute
value at most $46\delta$. Finally
$D_2(FS-G)=A_2 S-P_2$ has order at least $D$, and
$\operatorname{ord}_X D_2\le 3D/4$. We have proved
$$
 \operatorname{ord}_X(FS-G)\ge D/4,\qquad
 F(0,Y)=c_0\ne0,\qquad \frac{G(2,3)}{F(2,3)}=-Z .             \tag{4}
$$

## A bounded sequence after specialization

Put $X=t^n$, $Y=t$ with $n=B^{12}$. Write $f,g,s$ for the
images of $F,G,S$. A monomial of weight $w$ goes to degree
$(n-\lambda)i+w$. Thus these are ordinary polynomials with no
collisions, $f(0)=c_0$ and $\deg f,\deg g\le7nB$. By (4)
$$
 \operatorname{ord}_t(fs-g)\ge (n-\lambda)D/4-46\delta
        > U=\lfloor nD/5\rfloor .
$$
Consequently the first $U$ Taylor coefficients of $g/f$ lie
in $\{0,1,-1\}$, including the zeros between terms.

**Cancel again.** Write $g/f=g_0/f_0$ in lowest terms over
$\mathbb Q$, with $f_0$ primitive integral of degree $d$.
We have $f_0(0)\ne0$. Subtract the Taylor polynomial through
degree $K-1$ for $K=8nB$, then divide by $t^K$. The tail is
proper with the same reduced denominator. Indeed the new
numerator is $(g_0-f_0 P)/t^K$ for that Taylor polynomial $P$.
It has degree less than $d$ since $\deg g_0<K$, and both
operations preserve coprimality. When $d=0$ there are no roots
of the denominator to consider.

For $d>0$ let $u_j$ be the tail coefficients, $H'=U-K$ the
number known to be $0,\pm1$ and $\ell=H'-d+1$. We use the
Gram determinant argument of L10895 with signed entries.
Since the tail numerator has degree below $d$, the coefficients
of $F_*(t)=t^d f_0(1/t)=\sum_{j=0}^d r_j t^j$ give
$\sum_{j=0}^d r_j u_{i+j}=0$ for all $i\ge0$, with $r_d\ne0$.
The $d$ rows
$$
          (u_i,\ldots,u_{i+\ell-1}),\qquad 0\le i<d,
$$
are independent. Otherwise there are rational $\gamma_0,\ldots,\gamma_m$
with $\gamma_m\ne0$, $m<d$, such that $\sum_{i=0}^m\gamma_i u_{i+j}$
vanishes for $0\le j<\ell$. This sequence obeys the same
forward recurrence and $\ell\ge d$, so it vanishes for all
$j\ge0$. Multiplying the tail series by $\sum_i\gamma_i t^{m-i}$
would leave a polynomial of degree below $m$, contradicting
the minimal denominator degree $d$.

Let $V$ be this data matrix. The coefficient rows of
$t^j F_*$ for $0\le j<\ell-d$ form a matrix $W$ spanning its
orthogonal complement. They stay independent modulo every
prime since $F_*$ is primitive. Thus the maximal minors of
$W$ have gcd one. The complementary maximal minors of $V$
are proportional up to signs to those of $W$. Indeed, after
permuting columns and reducing the rows, the matrices have
the forms $(I,A)$ and $(-A^\top,I)$, where this follows by
expansion along identity columns. Restoring the original
rows gives a common nonzero factor, integral by the gcd and
integrality of $V$. Cauchy–Binet and Hadamard give
$$
            \det(WW^\top)\le\det(VV^\top)\le\ell^d .
$$

Write $\mathcal M(P)$ for the absolute leading coefficient
times the product of $\max(1,|\xi|)$ over roots $\xi$ with
multiplicity. This measure is multiplicative and bounded by
the Euclidean coefficient norm. Indeed replacing $t-\xi$ by
$1-\overline{\xi}t$ for roots inside the unit circle preserves
the modulus there, hence the norm by Parseval, and makes
the constant coefficient have modulus $\mathcal M(P)$.
Orthogonalizing the rows of $W$ in order gives $F_*$ times
monic polynomials. Each row therefore has norm at least
$\mathcal M(F_*)=\mathcal M(f_0)$. We conclude that
$$
 \mathcal M(f_0)^{2(\ell-d)}\le\ell^d,\qquad
 \ln\mathcal M(f_0)\ll\frac bR
     =\frac1{A_0}\left(\frac{\ln b}b\right)^3 .                \tag{5}
$$
The implied constant is absolute since $d\le7nB$,
$\ell-d\sim nBR/10$ and $\ln\ell\sim13b$ for each fixed $A_0$.

## The lower bound for Mahler measure

We give the determinant argument of `lem_rising_measure`
with parameters retaining the iterated logarithm. For a primitive
irreducible integral polynomial $P$ of degree $s\ge1$ with a
nonzero root $\xi$ that is not a root of unity, we need
$$
       \ln\mathcal M(P)\gg
          \left(\frac{\ln\ln(3s)}{\ln(3s)}\right)^3 .          \tag{6}
$$
Take the leading coefficient positive. If it is at least two
the bound follows immediately. In the monic case some conjugate
has modulus greater than one. Otherwise the monic polynomials
on the successive powers of the conjugates would have bounded
integral coefficients, forcing a repetition among the powers of
$\xi$. This also gives (6) for bounded $s$, since only finitely
many monic polynomials of bounded degree have measure at most two.

Only $O(\ln(2s))$ primes $p$ give a collision among the
$p$th powers of the conjugates. Discard $2$ and the primes
dividing $s$. At any other collision $\xi^p$ has fewer than
$s$ conjugates. Thus $e=[\mathbb Q(\xi):\mathbb Q(\xi^p)]>1$
and $e\mid s$, so $e$ is coprime to $p$. The relative norm $v$
of $\xi$ satisfies $v^p=(\xi^p)^e$. Taking $ae+kp=1$ gives a
$p$th root $v^a(\xi^p)^k$ of $\xi^p$ in the smaller field. It differs
from $\xi$, so $\mathbb Q(\xi)$ contains a primitive $p$th
root of unity. For any finite set of such primes this field contains
the roots of unity of order their product. Thus the product
of their $p-1$ is at most $s$, proving the count.

For large $s$ put $u=\lceil2\ln s/\ln\ln s\rceil$. Choose $u^2$
primes without collisions in $(u^2,C_1 u^2\ln u]$ for a large
absolute $C_1$. Indeed $\pi(y)\gg y/\ln y$ and $\ln s=o(u^2)$.
For this prime bound, the $p$-part of $\binom{2m}{m}$ is at
most $2m$ since each $p^j\le2m$ contributes at most one to
the valuation by the factorial formula. Thus
$4^m/(2m+1)\le\binom{2m}{m}\le(2m)^{\pi(2m)}$.

For the conjugates $\xi_i$ put $P_p(t)=\prod_i(t-\xi_i^p)$.
These polynomials are monic integral and irreducible of degree
$s$ since the powered conjugates are distinct. They and $P$
are pairwise distinct by their largest root moduli. Frobenius
on the elementary symmetric functions gives $P_p\equiv P\bmod p$.
Hence $\prod_i P_p(\xi_i)$ is a nonzero integer divisible
by $p^s$, by writing $P_p=P+pH_p$ with $H_p$ integral.

Put $m=s(u+u^2)$. Form the evaluation matrix on the monomials
of degrees $0,\ldots,m-1$ with simple nodes $\xi_i^p$ for all
selected primes, and nodes $\xi_i$ of multiplicity $u$. At a
node of multiplicity $u$ take the derivatives of orders
$0\le h<u$ divided by $h!$. Its determinant up to sign is the
product of differences between distinct nodes raised to the
products of their multiplicities. Indeed list the nodes with
repetitions in row order, increasing $h$ at each repeated node.
Replace each monomial of degree $j$ by the monic product of
$t$ minus each of the first $j$ nodes. The matrix becomes
triangular with the stated product on its diagonal.

Within root sets these differences contribute powers of square
roots of absolute discriminants and between sets they contribute
powers of absolute resultants, all at least one. The pairs
$P,P_p$ alone give the lower bound below. For the upper bound
each row at $z$ of derivative order $h$ has norm at most
$m^{h+1/2}\max(1,|z|)^m$. Hadamard's inequality therefore gives
$$
 \begin{aligned}
  2su^3\ln u
    &\le su\sum_p\ln p\\
    &\le \left(\frac m2+\frac{su(u-1)}2\right)\ln m
       +m\left(u+\sum_p p\right)\ln\mathcal M(P).
 \end{aligned}
$$
The first term on the right is $su^2\ln m\sim su^3\ln u/2$.
The multiplier of $\ln\mathcal M(P)$ is $O(su^6\ln u)$.
This gives $\ln\mathcal M(P)\gg u^{-3}$, proving (6).

Every irreducible factor of $f_0$ has degree at most $7B^{13}$
and nonzero constant term. For $1\le s\le7B^{13}$ the right
side of (6) is $\gg(\ln b/b)^3$ by eventual monotonicity.
All nonzero integral factors have measure at least one. Fixing
$A_0$ sufficiently large, (5) therefore forces every root of
$f_0$ to be a root of unity.

## Recovering factors after cancellation

We must pass from $f_0$ back to $F$. Let $P$ be a nonunit
irreducible factor of $F$ over the rational Laurent ring.
For the resultant calculations translate $P,G$ separately
by monomials so each has minimum exponent zero in each
coordinate. This leaves their torus zeros unchanged. Their
degrees are $O(B)$ since coordinate widths add in products
and the weights and first degrees of $F,G$ bound both widths.
The $X$-width of $P$ is positive, since a factor varying only
in $Y$ would have weight width at least one.

The exponents of $P(t^n,t)$ span at least $n-O(B)$, with
no collisions and $O(B^2)$ terms. A nonzero root has multiplicity
less than the number of terms. Otherwise successive powers of
$t\,d/dt$ would give a Vandermonde system on the distinct
exponents forcing every term to vanish there. Thus there are
$\gg n/B^2=B^{10}$ distinct nonzero roots. At most $O(B^2)$
also annul $G(t^n,t)$, since each is then a zero of
$\operatorname{Res}_X(P,G)$ at $Y=t$. This resultant is
nonzero by coprimality and Gauss's lemma, and has degree
$O(B^2)$ by its Sylvester determinant.

All remaining roots survive in $f_0$. Each has finite order
$r$ with $\sqrt{r/2}\le\varphi(r)\le7nB$, the first inequality
following by factoring $\varphi(r)^2/r$ over prime powers.
Some prime $p\le B$ does not divide $r$, since the product of primes
through $B$ exceeds every fixed power of $B$ by the prime
count above. Conjugating $t$ to $t^p$ shows that $t$ is a
zero of
$$
              \operatorname{Res}_X(P,P(X^p,Y^p)).
$$
The sum of the degrees of the nonzero resultants for $p\le B$
is $O(B^2\sum_{p\le B}p)=O(B^4)$. Thus one vanishes identically.
By irreducibility and Gauss's lemma $P$ divides $P(X^p,Y^p)$
and hence $P(X^q,Y^q)$ for every $q=p^j$.

Let $D_*$ be a complex irreducible factor of $P$. Every
$D_*(\zeta X,\eta Y)$ with $\zeta^q=\eta^q=1$ divides
$P(X^q,Y^q)$. If the support differences of $D_*$ have rank
two, choose two such differences of determinant $a\ne0$.
Any scaling preserving $D_*$ up to a scalar makes both
difference monomials equal to one, so $\zeta^a=\eta^a=1$.
Thus at least $q^2/a^2$ distinct irreducible factors up to
scalars occur in degree $q\deg P$, impossible as $j$ grows.

The support differences have rank one. Complete their primitive
direction to an integer lattice basis. In the corresponding
Laurent coordinates $D_*$ depends up to a unit on just one
monomial $W=X^hY^r$, so by irreducibility it is a unit times
$W-\xi$ for some $\xi\ne0$. Raising coordinates to the $q$th
power maps the entire torus fiber $W=\xi$ onto $W=\xi^q$.
All these fibers lie in the zero set of $P$. Only finitely
many can do so, since each supplies a factor. Thus $\xi$
is a root of unity. This works for every complex factor.

## Evaluation at the original arguments

Return to the normalization in (4). Orient each binomial with
positive first exponent, since the weight width excludes a
factor in $Y$ alone. Including multiplicities, we obtain
$$
 \frac F{c_0}=\prod_j(1-\omega_j X^{h_j}Y^{r_j}),\qquad
 |\omega_j|=1,\qquad \sum_j h_j\le6B .
$$
The constant term fixes the monomial unit. This includes the
empty product. By additivity of weight widths,
$|\lambda h_j+r_j|\le40\delta$, so $h_j>1000\ln B$ for all $j$.
At $(2,3)$ each factor has bounded modulus, at least
$$
             |1-2^{h_j}3^{r_j}|\gg|\lambda h_j+r_j|
                 \gg h_j^{-4.12}.
$$
Retaining each $h_j$ in this estimate gives
$$
 -\ln|F(2,3)/c_0|\ll\sum_j(1+\ln h_j)
        \ll B\frac{\ln\ln B}{\ln B}=o(B),
$$
since $(1+\ln a)/a$ is decreasing for $a>1$.

By (4), $G/c_0$ is the truncation of $(F/c_0)S$ through
degree $6B$ in $X$, since $D/4>6B$ for large $B$. Its sum of
absolute coefficients is at most $D\,2^{6B/(1000\ln B)}$ by
the product above. Every monomial of $G$ has modulus at most
$3^{46\delta}$ at $(2,3)$. Hence
$$
        |G(2,3)/F(2,3)|\le\exp(o(B)),
$$
contradicting $|Z|=2^{B+o(B)}$. This proves (2) and completes
the segment bound.
