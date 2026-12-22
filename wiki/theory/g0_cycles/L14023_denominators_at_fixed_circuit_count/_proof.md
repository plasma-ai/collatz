---
name: theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof
desc: |
  Separate the odd and even run directions on each translate.
  Count surviving roots by the gaps between nonzero Fourier values.
tags: []
sources: []
created: 2026-12-16T20:32:28Z
updated: 2026-12-16T20:32:28Z
---

# theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|..]]

***

## 1. What has to survive specialization

Use the [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|card's notation]] and natural logs.
Cut before the first odd run. At circuit $i$ put
$u_i=(2/3)^{k_i}$, $v_i=2^{\ell_i}$ and
$P_i=\prod_{j<i}u_jv_j$. Write
$$
 f=P_{m+1}-1,\qquad g=\sum_{i=1}^m P_i(1-u_i).
$$
Running this circuit backwards takes $x$ to $u_i v_i x-(1-u_i)$.
Thus $f=\Delta/3^K$, $g=\rho/3^K$ and the fixed point is $g/f$.
Both 2 and 3 are prime to $\Delta$. The gcd height outside
$S=\{\infty,2,3\}$ is therefore exactly
$\log\gcd(|\Delta|,\rho)$. Changing the cut by a circuit gives
$$
 u_1 v_1 g_{\rm rot}=g+(1-u_1) f .
$$
The cuts generate the same ideal in the Laurent ring.
This identity persists on restriction and after dividing both
generators by the same common factor. Collecting these cuts
does not give independent gcd conditions.

Work separately for each sign and, when claiming the primitive
bound, retain only primitive words. Start on the full split torus
of the $2m$ variables. Consider any translate $H$ of a connected
subtorus containing infinitely many retained points. Base it at
one of them, with parameters $n_0,K_0$ and
$\lambda_0=2^{n_0}3^{-K_0}$. After division by the base point the
subtorus is given by monomial equations with right side 1.
The characters trivial on it form a saturated sublattice
(a character with finite image on a connected group is trivial).
Extending a basis to an integral basis gives monomial coordinates
with monomial inverse. The total product is nonconstant, since
fixing it fixes $n,K$ and leaves only finitely many words.
A further integral basis change gives
$$
 f|_H=\lambda_0 z_1^r-1,\qquad r\ge1 .
$$
Here $r$ is the gcd of the entries of the exponent vector. The
$z_i$ of each word are rational $S$-units, with
$z_1=2^{(n-n_0)/r}3^{-(K-K_0)/r}$ positive and both exponents
integral. Their logarithmic heights are bounded by $C_H M$,
where $M=\max(n\log 2,K\log 3)$.

Clear negative powers in $g|_H$ by a monomial. Take the gcd of
this polynomial and $2^{n_0}z_1^r-3^{K_0}$ over the rationals,
normalized to a primitive integral polynomial $D(z_1)$ of degree
$d$. All its roots are simple. We shall prove
$$
 1-d/r\ \ge\ \max\{1/\gcd(n,K),c\}                         \tag{1}
$$
for every retained point here, with $c$ as on the card.

### From (1) to the numerical gcd

Dividing by $D$ leaves two fixed coprime polynomials over
$\mathbb Q$. By Gauss's lemma their coefficients are integral
outside $S$. The common factor contributes at most
$$
 \log |B^d D(A/B)|\le d\log\max(A,B)+O_H(1)
 \le (d/r)M+O_H(1)
$$
to the gcd height, where $z_1=A/B$ in lowest terms. The displayed
integer is nonzero because the conductor is nonzero. The last
bound follows from the explicit exponents of $z_1$, since any
negative differences $n-n_0,K-K_0$ are bounded below on $H$.
Degree zero is allowed.

Apply [[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin, Theorem 3.2]]
to the cofactors on the coordinate torus with this $S$ over
$\mathbb Q$. With tolerance $\eta/(1+C_H)$, their outside-$S$
contribution is at most $\eta M$ except on finitely many
translates of proper algebraic subgroups. Split these into
connected components. Each component meeting the word set can
again be based at a rational word point. Its image in $H$ has
strictly smaller dimension. On it restart with the **original**
$f,g$, so no loss from the parent is accumulated. Finite point
sets are absorbed into the constant. The resulting tree is finite.

By [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
$|n\log 2-K\log 3|$ is bounded below by an inverse power of
$n$ for large $n$ (bounded $K$ is immediate). Thus
$\log|\Delta|=M+O(\log(n+1))$, by factoring out $e^M$.
Subtract the gcd estimate from $\log|\Delta|$ and take
$0<\eta<\varepsilon/2$. The logarithmic error costs at most
another $\varepsilon\log|\Delta|/2+O_\varepsilon(1)$.
This proves the assertion given (1).

## 2. A curve on every translate

Take the ratio of two retained points of $H$. The valuations
at 2 and the negatives of those at 3 give the vectors
$(\delta k_i,\delta\ell_i)_i$ and $(\delta k_i,0)_i$.
Both annihilate the characters defining the subtorus. So do
their difference and any integral vector obtained by removing
a common divisor. Raising a single variable to these exponents
therefore parametrizes curves through the identity in the subtorus.

For $\Delta>0$ the total even count is unbounded on the retained
set, since it exceeds $K\log_2(3/2)$. For $\Delta<0$ the total
odd count is unbounded since $n<K\log_2 3$. In the relevant list
of run lengths choose two coordinatewise ordered vectors of
different totals. To do so, take increasing totals and successively
extract nondecreasing subsequences in each coordinate. Divide the
nonnegative difference by the gcd of its entries to obtain $b_i$
with gcd 1. Put $B_i=\sum_{j\le i}b_j$, $B_0=0$, $t=B_m$.
From the base point vary only the $v_i$ by factors $y^{b_i}$
on the positive side, only the $u_i$ by these factors on the
negative side. Along the curve $f=\lambda_0 y^t-1$, so $r\mid t$
and $z_1=y^{t/r}$.

Set $s=\lambda_0^{-1/t}$ and $\omega=\exp(2\pi i/t)$. Evaluate
$g$ at $y=s\omega^j$ for $j$ modulo $t$. On $f=0$ the sum for
$g$ also equals $\sum_i P_i u_i(v_i-1)$ by telescoping. Using
the original expression for positive sign and this second
expression for negative sign gives a sequence
$$
 G(j)=\sum_i A_i \xi_i^j,\qquad
 (A_i,\xi_i)=
 \begin{cases}
 (P_i(1-u_i)s^{B_{i-1}},\,\omega^{B_{i-1}})&(\Delta>0),\\
 (P_i u_i(v_i-1)s^{B_i},\,\omega^{B_i})&(\Delta<0).
 \end{cases}                                                   \tag{2}
$$
All entries on the right use the base word. The amplitudes are
positive. The frequencies include 1 and generate the $t$-th
roots, by consecutive differences and the gcd of the increments.

Every root of $D$ accounts for $t/r$ zeros, since clearing a
monomial does not affect these evaluations. Write $h$ for the
number of nonzero values of $G$ and $l$ for the number of
distinct frequencies, merging equal ones. Then
$$
 1-d/r\ \ge h/t\ \ge 1/l\ \ge 1/m .                          \tag{3}
$$
Indeed $l$ consecutive zeros are impossible by the invertible
Vandermonde matrix, so successive nonzeros have distance at most
$l$. Also $G(0)>0$, so the positive root of the binomial survives.
If its rational irreducible factor has degree $e$, its absolute
constant-to-leading coefficient ratio is $\lambda_0^{-e/r}$,
because all roots have the same modulus. Rationality forces
$r\mid n_0e,K_0e$. Hence
$$
 1-d/r\ge e/r\ge1/\gcd(r,n_0,K_0)\ge1/\gcd(n,K),
$$
by the exponents of $z_1$. This proves (1) for arbitrary words.

## 3. When only one value survives

From here on take the base word primitive. Write $n,K$ in the
amplitude calculations for its totals $n_0,K_0$ and $L=n-K$.
The number $l$ equals the number of positive increments $b_i$,
since the partial sums go once around the circle. If $h=1$,
Fourier inversion implies $t=l$ and all merged amplitudes are
equal. Hence every positive increment is 1. We need to exclude
this in two situations, all $m>1$ increments positive, or
exactly one zero with $m\ge4$. For positive sign the second
argument works also at $m=3$.

Group consecutive circuits of like frequency in (2), ending a
group at a positive increment for positive sign and starting
one there for negative sign. We may rotate to a group boundary.
Indeed at product 1 each moved contribution is divided by the
same outgoing factor, shifting the frequency indices together
and scaling all amplitudes by a common positive factor.

Index the $t$ groups cyclically from 0. Let $K_j,L_j$ be their
odd and even counts, $n_j=K_j+L_j$ and $\lambda_j=2^{n_j}/3^{K_j}$.
Let $C_j$ denote the contribution using just the group's circuits
in the relevant expression of (2), with the prefix restarted and
the curve parameter set to 1. The actual group amplitude is
$C_j$ times the product of the earlier $\lambda_i$, times $s^j$
or $s^{j+1}$ according to sign. Thus equality implies
$$
 \lambda_j s C_{j+1}/C_j=1                                  \tag{4}
$$
including the wrap since $s^t\prod_j\lambda_j=1$.

**Positive sign.** Here $C_j=S_j/3^{K_j}$ for the group's affine
numerator $S_j$, prime to 6 by the first and last odd summands.
Raise (4) to $t$ and compare at 2 and 3. This gives $n_j=n/t$
and $K_{j+1}=K/t$. Hence all $S_j$ agree. With length and count
fixed, the numerator recovers the word. Take its 2-valuation
for the first odd position, subtract that summand and repeat.
All groups would be identical, contradicting primitivity when
$t>1$.

**Negative sign, all single.** Now
$C_j=(2/3)^{K_j}(2^{L_j}-1)$. Comparing at 2 in (4) gives
$L_j+K_{j+1}=n/t$. On substitution, with
$H(x)=\log_3(2^x-1)$,
$$
 H(L_{j+1})=H(L_j)-L_j+L/t .
$$
Since $H'(x)>\log_3 2>1/2$, the absolute difference between
two distinct arguments' images under $H(x)-x$ is strictly
smaller than under $H(x)$. Apply this to adjacent lengths and
sum around the circle. All lengths agree, forcing equal odd
counts too, again impossible.

**An elementary ratio.** If $0<x<y$ are integers and
$(2^y-1)/(2^x-1)=3^c$ for integral $c$, then
$(x,y,c)=(1,2,1)$ or $(3,6,2)$. Indeed $x\mid y$. For an odd
prime $p\mid y/x$ the geometric sum of length $p$ in $2^x$
would be a power of 3. Modulo 3 this requires $2^x=1\bmod 3$
and $p=3$. But the sum is then 3 modulo 9 and greater than 3.
Thus $y/x$ is a power of 2 and $2^x+1=3^a$. For odd $a$ reduce
modulo 8, and for even $a$ factor $3^a-1$ into two powers of
2 differing by 2. This gives $x=1,3$. In both cases $2^{2x}+1$
is divisible by 5, so $y=2x$.

**Negative sign, one double group.** Take $t=m-1\ge3$.
Let the odd lengths in group $j$ be $p_j,c_j$, with $c_j=0$
except $c_0=c>0$. Write $l',h'$ for the even lengths in group
0. Direct summation gives $C_j=2^{p_j}R_j/3^{K_j}$ where
$$
 R_j=2^{L_j}-1\quad(j\ne0),\qquad
 R_0=(2^{l'}-1)3^c+2^{l'+c}(2^{h'}-1).
$$
All $R_j$ are odd. Comparing at 2 and substituting in (4) gives
$$
 p_{j+1}=n/t-L_j-c_j,\qquad
 R_{j+1}/R_j=3^{A-L_j-c_j+c_{j+1}},\qquad A=L/t.
$$
Here $A$ is integral by rationality of the ratio. In particular
$$
 R_0/3^c=(2^{L_{t-1}}-1)3^{A-L_{t-1}}<2^{L_0}-1             \tag{5}
$$
by the explicit formula for $R_0$.

If all single groups have even length $d'$, two consecutive
singles force $A=d'$, so $L_0=d'$, contrary to (5). Otherwise
the ratio calculation restricts the single lengths to $\{1,2\}$
or $\{3,6\}$. A transition $x\to y$ of adjacent singles requires
$A=x+H(y)-H(x)$.

* A change $1\to2$ forces $A=2$. Only $2\to2$ can also occur,
  so the first single has length 1 and the rest 2. Then
  $L_0=3$ and $R_0/3^c=3$. The formula forces $l'=1,h'=2$
  and $3(2/3)^c=1$, impossible. A change $2\to1$ gives $A=1$
  and $L_0=0$.
* A change $3\to6$ gives $A=5$ and $6\to3$ gives $A=4$.
  No further transition is possible in either case, so there
  are exactly two singles. For $A=4$ one gets $L_0=3$ and
  $R_0/3^c=21$, violating (5). For $A=5$ one gets $L_0=6$
  and $R_0/3^c=21$. Now
  $22=2^{l'}(1+(2/3)^c(2^{h'}-1))$. Comparing at 2 gives
  $l'=1,h'=5$, leaving $10=31(2/3)^c$, impossible.

This finishes the one-value exclusions needed below.

## 4. Two or three circuits

For $m=2$ a zero requires equal amplitudes and opposite phases,
so $t$ is even and both increments are positive. For positive
sign, $A_1=A_2$ implies $3^{k_1}-2^{k_1}=3^{k_2}-2^{k_2}$
by raising to $t$ and comparing away from 2 and 3. These integers
are prime to 6 and strictly increasing with the odd length.
Thus $k_1=k_2$ and $u_1 v_1 s^{b_1}=1$. The 3-valuation gives
$b_1/t=1/2$ and the 2-valuation gives $\ell_1=\ell_2$.

For negative sign the same equality reads
$$
 s^{b_1}=\frac{v_2-1}{v_2(v_1-1)u_1}.
$$
Consequently $(v_2-1)/(v_1-1)=3^a$ for an integer $a$.
Rotate so $a\ge0$. The valuations give
$n b_1/t=\ell_2+k_1$ and $K b_1/t=k_1+a$.
For $a=0$ the even lengths agree and subtraction gives
$b_1/t=1/2$, forcing the odd lengths equal. Otherwise the ratio
calculation of Section 3 gives $b_1/t=(\ell_2-a)/L$ equal to
$1/3$ or $4/9$. As $\gcd(b_1,t)=1$ this contradicts even $t$.
Thus on both signs primitive words have no zeros here.

For $m=3$ divide out the first phase. A zero solves
$A_1+A_2\omega^{ej}+A_3\omega^{fj}=0$, where $\gcd(e,f,t)=1$
by the increments. The phase pair determines $j$ and the second
summand lies on two circles of radii $A_2,A_3$ about $0,-A_1$.
There are at most two zeros. A collinear solution is unique by
tangency, hence occurs at $j=t/2$ by conjugation and positivity
at 0. For a noncollinear solution all three circular gaps must
be strictly less than half a turn.

At $t=3$ this forces equilateral directions, $b_i=1$ for all
$i$, and equal amplitudes, excluded by Section 3. This suffices
for negative sign since for $t\ge4$ two zeros cost at most half,
and $t=1,2$ are clear.

For positive sign the target is at most $t/4$ zeros. At $t=2$
the increments are $1,1,0$ up to rotation. A zero would give
$h=1$ and is excluded by the positive merger argument. At $t=4$
three strict gaps cannot sum to four quarters, and at $t=6$
they must each be two sixths. The latter forces equal amplitudes.
For positive sign this forces all $k_i$ equal by the same
comparison away from 2 and 3 as for two circuits. Then
$u_i v_i s^{b_i}=1$ cyclically. Comparing at 3 gives
$b_i/t=1/3$ and at 2 gives all $\ell_i$ equal, impossible.
Thus at most one zero occurs at either length.

At $t=5,7$ restrict $g$ to the curve before substituting $y$.
It has rational coefficients. If $s$ is irrational then
$y^t-\lambda_0^{-1}$ is irreducible by the constant-term
argument of Section 2 since $t$ is prime. If $s$ is rational,
all roots except $s$ are conjugate by the prime cyclotomic
polynomial (Eisenstein after translation). Vanishing would
therefore force either $G(0)=0$ or more than two zeros. For
$t\ge8$ the two-circle bound suffices. This proves (1) for
all three-circuit words with the indicated primitive coefficients.

## 5. Four or more circuits

Merge equal frequencies in (2), retaining the notation $A_i,\xi_i$
for the $l$ distinct terms. For $a=2,3$ and $l\ge 2a-1$ we have
$$
 t\le(l-a)h+2^{a-1}.                                        \tag{6}
$$
Indeed let $P(X)=\prod_i(X-\xi_i)$. At each start $j$ of $l-a$
consecutive zeros there is a polynomial $Q_j$ of degree at most
$a-1$ with
$$
 Q_j(\xi_i)=A_i\xi_i^j P'(\xi_i).
$$
The vectors $(\xi_i^b/P'(\xi_i))_i$ for $0\le b<a$ span the
kernel of the first $l-a$ Vandermonde rows. They are independent
and interpolation of powers of degree at most $l-2$ gives the
required zero sums by comparing the coefficient of $X^{l-1}$.

The absolute values at all $l$ points are fixed. Thus the
polynomials $Q_j(X)X^{a-1}\overline{Q_j(1/\bar X)}$ coincide
by interpolation in degree $2a-2$. There are at most $2^{a-1}$
choices of $Q_j$. To see this, homogenize each factor to
degree $a-1$. For each pair of distinct reciprocal conjugate
roots, including zero and infinity, let the common product
have multiplicity $e$ at each. Splitting the multiplicity gives
$e+1\le 2^e$ choices. The sum of these $e$ is at most $a-1$.
Roots on the unit circle have forced half multiplicity. The
prescribed nonzero value at 1 fixes the scalar. Identical $Q_j$
give identical starts modulo $t$ since the frequencies generate.
A gap of distance $b$ between nonzeros contributes
$\max(0,b-l+a)$ starts. Summing gives (6).

If $l\le m-2$, (3) suffices. For $l=m-1,m$ we have $h\ge2$
by Section 3. For $l=m-1$ use (6) with $a=2$ to get
$t\le(m-2)h$. Take $l=m$ from now on.

* For $h\ge4$, (6) with $a=3$ gives $t\le(m-2)h$ when
  $m\ge5$. For $m=4$ take $a=2$ to get $t\le5h/2$.
* For $h=2$ the support is $\{0,t/2\}$ by conjugation.
  Inversion gives a coefficient constant on each parity of
  exponent. Both parities occur since the frequencies include
  1 and generate. Hence $t=m$.
* For $h=3$ the support is $\{0,j,-j\}$. If $\omega^j$ has
  order $v\ge3$, the inverse coefficients are values of a
  Laurent polynomial with powers $-1,0,1$ on the $v$-th roots,
  repeated $t/v$ times. At most two roots vanish. At least
  two survive, since the frequency 1 occurs and a single
  residue class of exponents, necessarily 0 modulo $v$, cannot
  generate. Thus $m\ge(t/v)\max(2,v-2)$ and $t\le2m$.
  This gives $h/t\ge3/8$ at $m=4$ and $h/t\ge1/(m-2)$ at
  $m\ge6$. At $m=5$ equality $t=10$ would require $v=4$,
  impossible since $v\mid t$. Hence $t\le9$ there.

This proves (1) in the remaining cases.

## 6. Sharpness

Repeat $10^k$ or $1^k0$ exactly $m$ times and let $k$ tend
to infinity. Repetition preserves the fixed point. The first
single-circuit numerator is 1. The second is $3^k-2^k$, coprime
to $2^{k+1}-3^k$ since their sum is $2^k$. Thus $\log q$ is
the log absolute conductor of one copy. The log absolute
conductor for all copies is asymptotic to $m$ times this.
This proves sharpness of $1/m$ on either sign. For primitive
$m=1,2$ the trivial upper bound $q\le|\Delta|$ matches (1).
For instance append one $10$ to either growing circuit for
$m=2$.

For three circuits list the pairs of odd and even lengths.
Both examples are primitive by their unique longest odd run.

* Take $(2,A-1),(1,2A-2),(1,A-1)$ for $A\ge2$ and write
  $X=2^A$. Summing the odd contributions gives
  $\Delta=X^4-81$ and $\rho=(X+3)(X^2-3X+15)$.
  The second factor has gcd dividing 5 with $X-3$ (substitute
  3 and exclude 3), and gcd dividing 13 with $X^2+9$ (subtract
  and substitute 2). Hence
  $(X-3)(X^2+9)/65\le q\le(X-3)(X^2+9)$.
* Take $(1,4),(a,3),(a+3,1)$ for $a\ge5$. Put $U=3^{a+2}$ and
  $V=2^{a+6}$. Here $\Delta=V^2-U^2<0$ and
  $\rho=(U+V)(11U-V/2)$. The remaining gcd of $U-V$ with
  $11U-V/2$ divides $21U$ by doubling and subtracting, and
  is prime to 3. Thus $(U-V)/7\le q\le U-V$.

The logarithmic ratios tend to $3/4$ and $1/2$, respectively.
