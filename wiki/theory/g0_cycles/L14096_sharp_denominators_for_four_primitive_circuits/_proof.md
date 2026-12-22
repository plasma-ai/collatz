---
name: theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits/_proof
desc: |
  Count the zeros of four positive terms along curves through
  the retained words. Separate paired cancellations from minimal
  sums for positive conductor. For negative conductor bound the
  number of pairs of zeros at two short distances.
tags: []
sources: []
created: 2026-12-18T02:00:48Z
updated: 2026-12-18T02:00:48Z
---

# theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits/_proof

[[theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits/_index|..]]

***

Use the notation of the statement and natural logarithms.

## 1. Common factors on a translate

Follow [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Sections 1 and 2]].
Fix the sign and retain only the primitive words of that sign.
Write $S=\{\infty,2,3\}$ and $M=\max(n\log 2,K\log 3)$.
At a word point of the eight-dimensional torus put
$$
 u_i=(2/3)^{k_i},\qquad v_i=2^{\ell_i},\qquad
 P_i=\prod_{a<i}u_av_a,\qquad
 f=P_5-1,\qquad g=\sum_{i=1}^4 P_i(1-u_i).
$$
Then $f=\Delta/3^K$ and $g=\rho/3^K$. Since $\Delta$ is
prime to six, the sum over primes $p>3$ of the smaller of the
two valuations times $\log p$ is $\log\gcd(|\Delta|,\rho)$.

Start with the full torus. On any translate $H$ of a connected
subtorus containing infinitely many retained points, take one of
them as base with totals $n_*,K_*$ and put
$\lambda_*=2^{n_*}3^{-K_*}$. After division by that point the
defining characters form a saturated lattice by connectedness.
Extend a basis to an integral basis and use monomial coordinates
on the subtorus. The total product varies, since fixing it fixes
both totals and leaves finitely many words. Taking its primitive
direction as the first character gives
$$
 f|_H=\lambda_*z_1^r-1,\qquad r\ge1,\qquad
 z_1=2^{(n-n_*)/r}3^{-(K-K_*)/r}
$$
at a word point. All coordinates are positive rational $S$-units
of logarithmic height at most $C_H M$, so both displayed
exponents are integers.

Clear negative powers in $g|_H$ by a monomial. Its polynomial
gcd over $\mathbb Q$ with $2^{n_*}z_1^r-3^{K_*}$ is a polynomial
in $z_1$ alone. Take its primitive integral representative $D$
of degree $d\ge0$. All roots are simple.
It suffices on each such $H$ to prove
$$
             1-d/r\ge\max\{1/\gcd(n,K),c\}
$$
at every retained point.

Indeed for $z_1=A/B$ in lowest terms the common factor costs
at most
$$
 \log|B^dD(A/B)|\le d\log\max(A,B)+O_H(1)
                  \le (d/r)M+O_H(1).
$$
The integer is nonzero since $\Delta\ne0$. The last bound uses
$n-n_*\ge-n_*$ and $K-K_*\ge-K_*$. Clearing monomials costs
nothing outside $S$. By Gauss's lemma the two coprime cofactors
are integral there. Apply
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin, Theorem 3.2]]
over $\mathbb Q$ with tolerance $\eta/(1+C_H)$. They cost at
most $\eta M$ outside finitely many translates of proper
algebraic subgroups in the coordinate torus.

Split these exceptions into connected components. On each with
infinitely many retained points, take a new retained word as base
and repeat with the original $f,g$. The dimension drops at each
step and the branching is finite. Only the last translate used
for a point contributes to its bound. Absorbing finite sets into
the constant, the proposed degree estimate gives
$$
 \log\gcd(|\Delta|,\rho)
 \le \big(1-\max\{1/\gcd(n,K),c\}+\eta\big)M+O_\eta(1).
$$
By [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
applied to $n/K$, $|n\log 2-K\log 3|\gg K^{-13.3}$. Hence
$\log|\Delta|=M+O(\log(n+1))$. Subtract the gcd bound from
$\log|\Delta|$ and take $0<\eta<\varepsilon/2$ to obtain the
claimed estimate.

### A curve through the base word

For the ratio of two retained points on $H$, the valuation at
two and the negative valuation at three give respectively
$(\delta k_i,\delta\ell_i)_i$ and $(\delta k_i,0)_i$.
Both vectors annihilate every defining character. Taking their
difference isolates the even coordinates.

For $\Delta>0$ the even total is unbounded since
$n-K>K\log_2(3/2)$. For $\Delta<0$ the odd total is unbounded
since $n<K\log_2 3$. In the relevant four lengths take a
sequence of increasing totals and extract a nondecreasing
subsequence in each coordinate in turn. The difference of two
such vectors, divided by the gcd of its entries, gives
$\beta_i\ge0$ with gcd one. The resulting direction still
annihilates the defining characters. From the base word multiply
only $v_i$ by $y^{\beta_i}$ for positive sign, only $u_i$ by
$y^{\beta_i}$ for negative sign. This curve lies in $H$ and
passes through the base at $y=1$.

Put $B_i=\sum_{a\le i}\beta_a$, $B_0=0$ and $t=B_4$.
On the curve $f=\lambda_*y^t-1$, so $r\mid t$ and
$z_1=y^{t/r}$. Write $s=\lambda_*^{-1/t}>0$ and
$\omega=\exp(2\pi i/t)$. For $j\bmod t$ let $G(j)$ be $g$
at $y=s\omega^j$. On $f=0$ telescoping gives
$g=\sum_i P_i u_i(v_i-1)$. Thus, using base values on the right,
$$
 G(j)=
 \begin{cases}
 \displaystyle\sum_i P_i(1-u_i)(s\omega^j)^{B_{i-1}}&\Delta>0,\\
 \displaystyle\sum_i P_i u_i(v_i-1)(s\omega^j)^{B_i}&\Delta<0 .
 \end{cases}
$$
Each root of $D$ has $t/r$ distinct preimages among these
$y$ under $z_1=y^{t/r}$. At all of them $g$ vanishes since
the clearing monomial is nonzero. Thus if $h$ counts the
nonzero values of $G$, then $t-h\ge dt/r$ and $1-d/r\ge h/t$.

Also $G(0)>0$, so the positive root of the binomial lies in
an irreducible factor outside $D$. If its degree is $e$, the
absolute ratio of constant to leading coefficient is
$\lambda_*^{-e/r}$ since all roots have the same modulus.
Rationality forces $r\mid n_*e$ and $r\mid K_*e$. Thus
$$
 1-d/r\ge e/r\ge 1/\gcd(r,n_*,K_*)\ge 1/\gcd(n,K)
$$
by integrality of the exponents in $z_1$. It remains to prove
$h/t\ge c$ for the indicated sign.

### Ordered groups

Use $n,K$ for the base totals in the curve calculation. Group
the circuits as in
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Section 3]].
End a group at each positive increment for $\Delta>0$ and start
one there for $\Delta<0$. Since the partial sums go around the
circle once, this merges precisely the coincident frequencies,
including coincidences across the cut. We may cut at a group boundary.
Indeed $u_1v_1g_{\rm rot}=g+(1-u_1)f$, so on $f=0$ rotation
scales all amplitudes by the same positive factor and translates
all exponents together.

Index the $l\le4$ groups in cyclic order starting at frequency
one. This is the first group after the cut for positive sign
and the last group before it for negative sign. Write
$$
 G(j)=\sum_{i=0}^{l-1}A_i\xi_i^j,\qquad
 \xi_i=\omega^{e_i},\qquad 0=e_0<\cdots<e_{l-1}<e_l=t .
$$
Here $A_i=c_i s^{e_i}$ with $c_i$ positive rational since
$s^t=3^K/2^n$. For negative sign the group at frequency
one has original exponent $t$. Its factor $s^t$ remains in
$c_0$ when we write $e_0=0$.
The gaps $b_i=e_{i+1}-e_i$ are the positive
increments $\beta_a$ in cyclic order, hence have gcd one.
The gap $b_i$ comes from group $i$ for positive sign and
group $i+1$ for negative sign, with group indices read
modulo $l$. The frequencies generate
all $t$-th roots. The support contains zero and is closed under
negation since $G(-j)=\overline{G(j)}$. We have $h/t\ge1/l$,
since $l$ consecutive zeros would force all coefficients to
vanish by the Vandermonde determinant.

Write $K_i,L_i$ for the odd and even counts of group $i$,
$n_i=K_i+L_i$ and $\lambda_i=2^{n_i}/3^{K_i}$. Let $C_i$
be the sum for that group in the displayed formula for $G$,
with the prefix product restarted at one and $y=1$. Then
$$
       A_{i+1}/A_i=\lambda_i s^{b_i} C_{i+1}/C_i .
$$
This holds across the cut since $s^t\prod_i\lambda_i=1$.
For positive sign $C_i=S_i/3^{K_i}$ with $S_i$ the affine
numerator of the group read from its first circuit. For a
single circuit of lengths $k_i,\ell_i$ the two local factors are
$(3^{k_i}-2^{k_i})/3^{k_i}$ for positive sign and
$(2/3)^{k_i}(2^{\ell_i}-1)$ for negative sign.

## 2. Positive conductor

Take $\Delta>0$. We show that at most $t/4$ of the values
$G(j)$ vanish. Keep the ordered groups above, with $n,K$
the totals of the primitive base word.

### Equal amplitudes

Substitution of $C_i=S_i/3^{K_i}$ gives
$$
 \frac{A_{i+1}}{A_i}
   =2^{n_i}3^{-K_{i+1}}s^{b_i}\frac{S_{i+1}}{S_i},
$$
including the wrap since $s^t2^n3^{-K}=1$. Each $S_i$ is
prime to six by its first and last odd summands. For a single
circuit of odd count $k$ it equals $D_k=3^k-2^k$, strictly
increasing in $k$.

If two amplitudes agree, multiply the ratios along the arc
from the first to the second and raise to the power $t$.
Comparison away from 2 and 3 gives equal endpoint numerators.
If the arc has total increment $b$, comparison at 2 and 3
gives respectively
$$
 \sum_{\text{steps }i\to i+1}n_i=nb/t,\qquad
 \sum_{\text{steps }i\to i+1}K_{i+1}=Kb/t .
$$
In particular if $l=t>1$ and all amplitudes agree, all groups
have equal length, odd count and numerator. The numerator
recovers the first odd position by its 2-valuation. Subtract
that term and repeat to recover all odd positions. The groups
would be identical, contrary to primitivity. This is the
positive sign argument of
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Section 3]].

One group gives no zeros. For two groups $e_1$ is prime to
$t$, so cancellation requires equal amplitudes and gives at
most one zero, only for even $t$. The case $t=2$ is excluded
by the preceding argument. We may assume $l=3$ or $4$.

### Orders at a minimal zero

Call a zero minimal if no nonempty proper subsum vanishes.
At such a zero put $\zeta=\omega^j$ and $m=\operatorname{ord}(\zeta)$.
We first show $s^2\in\mathbb Q$ and $s\in\mathbb Q(\zeta)$.

Over $\mathbb Q(\omega)$ adjoining $s$ gives the splitting
field of $X^t-3^K/2^n$. Its automorphisms multiply $s$ by
the members of a subgroup of the $t$-th roots of unity, say
of order $a$. Apply all of them to the zero sum. Fourier
inversion gives zero separately in each exponent class
modulo $a$. By minimality all exponents lie in one class,
so $a=1$ by the gcd condition. Hence $s\in\mathbb Q(\omega)$.
Complex conjugation commutes with all automorphisms of this
field. All conjugates of $s$ are therefore real, and have the
same modulus. This gives $s^2\in\mathbb Q$. If $s$ is
irrational then $t$ is even and both exponent parities occur.
Unless $s\in\mathbb Q(\zeta)$, separating the rational and
$s$ parts over $\mathbb Q(\zeta)$ would give two vanishing
subsums, again impossible.

Write $s$ as a positive rational times $\sqrt\delta$ with
$\delta$ squarefree. Since $s^t=3^K/2^n$, the possibilities
for $\delta$ are $1,2,3,6$.
Put $f=1,8,12,24$, respectively. Then $f\mid m$. Indeed
$\sqrt2$ and $\sqrt3$ are twice the cosines of $2\pi/8$ and
$2\pi/12$, so their product belongs to the field at 24.
None of these three radicals belongs to the field at a proper
divisor of its indicated order. The real subfields at 4 and 6
are rational, and those at 8 and 12 are $\mathbb Q(\sqrt2)$
and $\mathbb Q(\sqrt3)$, respectively. Now use
$$
 \mathbb Q(\zeta_f)\cap\mathbb Q(\zeta_m)
       =\mathbb Q(\zeta_{\gcd(f,m)}),
$$
where $\zeta_u$ denotes a primitive $u$-th root. Indeed the
compositum is generated by $\zeta_{\operatorname{lcm}(f,m)}$,
so the intersection has degree
$$
 \frac{\varphi(f)\varphi(m)}{\varphi(\operatorname{lcm}(f,m))}
       =\varphi(\gcd(f,m)).
$$

We have $m\mid\operatorname{lcm}(6,f)$. Otherwise take a
prime $p$ with larger valuation in $m$ than in this lcm.
Then $f\mid m/p$, so $s\in\mathbb Q(\zeta^p)$. If $p^2\mid m$
the degree of $\zeta$ over this field is $p$. Grouping by
exponent modulo $p$ forces each class to vanish separately.
Otherwise $p\ge5$. Write $\zeta$ as a primitive $p$-th root
times an $(m/p)$-th root. The former has degree $p-1$ over
$\mathbb Q(\zeta^p)$, so a relation on its $p$ powers has
all coefficients equal. At most four classes occur. A missing
class forces every coefficient to vanish. Both cases contradict
minimality since at least two classes occur by the gcd condition.

As $G(0)>0$, the remaining possibilities are

| $\delta$ | $m$ |
| --- | --- |
| 1 | 2, 3, 6 |
| 2 | 8, 24 |
| 3 | 12 |
| 6 | 24 |

### When two pairs cancel

A nonminimal zero requires four single circuits and two
cancelling pairs. Each pair has equal amplitudes.
Write $k_i=K_i$. If the amplitudes alternate
$A,B,A,B$, allowing $A=B$, opposite odd counts agree by the
strict increase of $D_k$. Every two successive odd counts
therefore sum to $K/2$. The arc identities give successive
two-step sums $t/2$ for the increments and $n/2$ for the
lengths. Subtraction gives equal opposite lengths, making the
word a square.

Otherwise rotate to $A,A,B,B$ with $A\ne B$. Now $k_0=k_1$
and $k_2=k_3$. The arc identities give $b_0+b_2=t/2$.
At a paired zero,
$$
             jb_0\equiv jb_2\equiv t/2\pmod t .
$$
Adding gives even $j$. Write $o=t/\gcd(t,b_0)$. The first
congruence requires even $o$ and $j\equiv o/2\bmod o$.
Thus $4\mid o$, leaving at most $t/4$ paired zeros.

There can be no other zeros in this case. For even $j$ the
two numbers $1+\zeta^{b_0}$ and $1+\zeta^{b_2}$ are conjugate
since $\zeta^{t/2}=1$. The unequal weights force both to
vanish at any zero. For odd $j$ the order of $\zeta$ is
divisible by four. A minimal zero would require irrational
$s$ by the table. Since $s^2$ is rational, equality within
each pair forces $b_0,b_2$ even. Then $4\mid o$ gives $8\mid t$,
and $b_1+b_3=t/2$ and gcd one force $b_1$ odd. Cancellation
of the two nonzero pair sums would give
$$
 \frac{1+\zeta^{b_0}}
      {\zeta^{b_0+b_1}(1+\zeta^{b_2})}=-B/A .
$$
Equating the quotient to its conjugate gives
$\zeta^{t/2+2b_1}=1$, impossible since the exponent is
two modulo four.

### When all zeros are minimal

Zeros at both $\zeta$ and $-\zeta$ require even $t$, so both
exponent parities occur. Adding and subtracting would give
zero separately on each parity, contrary to minimality.
For irrational $s$ all allowed orders are divisible by four,
so negation preserves each order. At most half its primitive
roots contribute, giving at most two zeros at 8, two at 12
and four at 24. Only 8 and 24 can occur together, requiring
$24\mid t$. These counts are at most $t/4$.

For rational $s$ the orders 3 and 6 cannot coexist. Each
would supply its conjugate, giving two opposite roots.
There are at most three zeros in total, enough for $t\ge12$.
For $3\le t<12$ with $3\nmid t$ only order 2 is possible.
At $t=9$ only order 3 is possible, giving at most two zeros.
At $t=3$ a conjugate pair would leave only $G(0)$ nonzero.
Fourier inversion then gives $l=t$ with all amplitudes equal,
already excluded. It remains to treat $t=6$.

### Six positions

Here $N=n/6$ and $C=K/6$ are integers by comparing at 2
and 3 in $s^6=3^K/2^n$ with $s$ rational. We must exclude
zeros of orders 3 and 6.
At order 3 put $\xi=\zeta$ and take all signs positive.
At order 6 put $\xi=-\zeta$ and give the term at exponent
$e$ sign $(-1)^e$. In both cases $\xi$ is a primitive cube
root. The signed totals of the amplitudes in the three
exponent classes modulo three must agree by
$1+\xi+\xi^2=0$. A missing class would force the others
to vanish separately, contrary to minimality and generation.

With three groups there is one term in each class. At order
6 this forces all exponents to have the same parity, contrary
to generation. At order 3 the amplitudes agree, giving
common $S_i$ and $K_{i+1}=Cb_i$. The two single circuits have
the same odd count $k$. For the group with two circuits and odd count
$u$, the internal even gap shifts the second run to later
positions, so $D_k=S_i>D_u$. Hence $u<k$. Two increments
are equal and larger than the third. They cannot sum with
it to six, since the smaller increment would be even and
at least two.

With four groups rotate the doubled class to positions
$0,3$. The other positions are one each from $\{1,4\}$ and
$\{2,5\}$. Rotation by three exchanges the choices in both
sets, leaving two cases. In these cases index $A_i,k_i,n_i$
by **exponent**, where $k_i$ is the odd count.

**Positions $0,1,3,5$.** Both orders give $A_1=A_5$.
The arc from 5 to 1 gives $k_1=k_5$ and $k_0+k_1=2C$,
so $k_3=4C-k_1$. The 3-valuations of $A_0/A_1,1,A_3/A_1$
are respectively $k_1-C,0,k_1-2C$ by the adjacent ratios.
The last is the unique minimum since $k_0>0$. This rules out
both $A_0+A_3=A_1$ at order 3 and $A_3=A_0+A_1$ at order 6.

**Positions $0,1,2,3$.** At order 6 the singleton totals
have opposite signs. At order 3 we need $A_1=A_2=A_0+A_3$.
Hence $k_1=k_2=C$. Put $k=k_3$, so $k_0=4C-k$.
Divide by $A_1$ and multiply by $D_C$ to get
$$
 D_C=2^{N-n_0}D_{4C-k}+2^{n_2-N}3^{C-k}D_k .
$$
At three the second summand must have nonnegative valuation,
so $1\le k\le C$. As $D_{4C-k}\ge D_{3C}>D_C$, positivity
forces $N-n_0<0$. Both summands must then have the same
2-valuation, say $-a$. Thus
$$
 2^a D_C=D_{4C-k}+3^{C-k}D_k
        =3^{C-k}(3^{3C}+D_k)-2^{4C-k}.
$$
Now $2^a>D_{3C}/D_C=9^C+6^C+4^C$ and $4C-k\ge3$.
Thus $3^{3C}+D_k$ vanishes modulo eight. For $k=1$ or
$k\ge3$ both summands are 1 or 3 modulo eight. For $k=2$
we get $C$ odd since $D_2=5$. But $5\mid D_j$ exactly when
$j$ is even, as $3\equiv-2\bmod5$. Both terms
$D_{4C-2},3^{C-2}D_2$ are divisible by five and $2^aD_C$
is prime to five. This finishes the zero count and gives
$h/t\ge3/4$.

### Sharpness for positive conductor

Take all four odd runs of length one and successive total
circuit lengths $A,A+1,A,A-1$ for integral $A\ge3$. The
unique longest circuit gives primitivity. Put $X=2^A$.
The odd positions $0,A,2A+1,3A+1$ give
$$
 \rho=27+9X+6X^2+2X^3=(X+3)(9+2X^2),\qquad
 \Delta=(X+3)(X-3)(X^2+9)>0 .
$$
The gcds of $9+2X^2$ with $X-3$ and $X^2+9$ divide 27
and 9 respectively, and $3\nmid\Delta$. Thus
$q=(X-3)(X^2+9)$. Here $\gcd(n,K)=4$ and
$\log q/\log\Delta\to3/4$ as $A\to\infty$.

## 3. Negative conductor

Take $\Delta<0$. We show $h/t\ge1/2$. Use $n,K$ for the
totals of the base word and put $L=n-K$. Write $S$ for
the support of $G$ on $\mathbb Z/t$ and $Z$ for its
complement. We have $0\in S$ and $S=-S$. For $l=1$ there
are no zeros. For $l=2$ there is at most one since the
second frequency has order $t\ge2$.

### Three frequencies

There are at most two zeros. In a sum
$A_0+A_1\xi_1^j+A_2\xi_2^j=0$ the second term lies on the
circles of radii $A_1,A_2$ about $0,-A_0$. It determines
the third term, and the phases determine $j$ by generation.
This suffices for $t\ge4$.

For $t=3$ we give the argument for one double group in
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Section 3]].
If $h=1$, inversion gives three equal weights. The three
positive increments are all 1. Cut after the double group
so it has index 0. Let $p_i$ be the first odd length and
$p'_i$ the second, with $p'_0=p'>0$ and $p'_1=p'_2=0$.
Write $u,v$ for the two even lengths in group 0.

The local contribution with the prefix restarted and the curve
parameter set to 1 is $C_i=(2/3)^{p_i}W_i$, where
$$
 W_0=2^u-1+2^u(2/3)^{p'}(2^v-1),\qquad
 W_i=2^{L_i}-1\quad(i=1,2).
$$
All $W_i$ have valuation zero at 2. With $s^3=3^K/2^n$,
equal weights give
$$
 1=s\,2^{p_i+p'_i+L_i}3^{-p_i-p'_i}C_{i+1}/C_i .
$$
Cube and compare at 2, then substitute to obtain
$$
 p_{i+1}=n/3-L_i-p'_i,\qquad W_{i+1}/W_i=3^{E-L_i},
 \qquad E=L/3 .
$$
The ratio is rational, so $E$ is integral. Also
$W_0<2^{L_0}-1$ and $v_2(W_0+1)=u$.

Put $x=L_1$, $y=L_2$. If $x=y$ then $E=x$, $L_0=x$ and
$W_0=2^x-1$, a contradiction. Otherwise the larger of
$2^x-1,2^y-1$ divided by the smaller is a power of 3.
Write $a<b$ for the two lengths in increasing order. Then
$a\mid b$ by $\gcd(2^a-1,2^b-1)=2^{\gcd(a,b)}-1$.
An odd prime $p\mid b/a$ would give a geometric sum
of $p$ terms in $2^a$ which is a power of 3. Reduction modulo
3 forces $2^a=1\bmod3$ and $p=3$. The sum is then 3 modulo
9 and greater than 3. Thus $b/a$ is a power of two, and
$2^a+1=3^d$. For odd $d$ reduction modulo 8 gives $a=1$.
For even $d$ the factors $3^{d/2}\pm1$ are powers of two
differing by two, giving $a=3$. In both cases $5\mid2^{2a}+1$,
so $b=2a$.

Now $E=x+\log_3((2^y-1)/(2^x-1))$, $L_0=3E-x-y$ and
$W_0=(2^y-1)3^{E-y}$.

* For $(x,y)=(1,2)$ one gets $E=2$, $W_0=3$. Then $u=2$,
  whereas $W_0>2^u-1$. For $(2,1)$ one gets $L_0=0$.
* For $(6,3)$ one gets $L_0=3$, $W_0=21$, exceeding $2^{L_0}-1$.
  For $(3,6)$ one gets $L_0=6$, $W_0=21$, hence $u=1$, $v=5$.
  This requires $10=31(2/3)^{p'}$, impossible.

### Four frequencies

First suppose $t$ is even and $S$ contains only even residues.
Fourier inversion then pairs antipodal frequencies $\xi,-\xi$
at equal weight, by the exponent shift $e\mapsto e+t/2$.
All four increments are positive, so the frequencies occur
in circuit order around the circle. Thus
$A_{i+2}=A_i$ and two successive increments sum to $t/2$.

Write $k_i,\ell_i$ for the odd and even lengths of circuit $i$,
with indices modulo four. The negative-sign local factor is
$(2/3)^{k_i}(2^{\ell_i}-1)$. Using $s^t=3^K/2^n$, also for
ratios across the cut, gives
$$
 1=\frac{A_{i+2}}{A_i}
  =s^{t/2}
    \frac{2^{\ell_i+\ell_{i+1}+k_{i+1}+k_{i+2}}}
         {3^{k_{i+1}+k_{i+2}}}
    \frac{2^{\ell_{i+2}}-1}{2^{\ell_i}-1}.
$$
Square and compare at 2. The exponent of 2 in the middle
factor is $n/2$. Substituting this in the ratio gives, for
$H(x)=\log_3(2^x-1)$,
$$
 D_i=H(\ell_{i+2})-H(\ell_i)=L/2-\ell_i-\ell_{i+1},
 \qquad D_{i+1}=D_i-(\ell_{i+2}-\ell_i).
$$
Since $H'(x)>\log_3 2>1/2$ for $x>0$, the subtracted
difference has the sign of $D_i$ and magnitude strictly less
than $2|D_i|$ when $D_i\ne0$. Hence $|D_i|$ strictly decreases
until zero, which propagates. Cyclicity forces all $D_i=0$.
Opposite even lengths agree, and the comparison at 2 then
gives equal opposite odd lengths. This would make the word
a square.

Thus for even $t$ both parities meet $S$. If $h=1$ then
inversion gives $t=l=4$, already excluded. If $h=2$ then
$S=\{0,t/2\}$ by conjugation. The inverse coefficients are
constant on each parity of exponent. Both parities occur by
generation and the presence of frequency 1, so $t=l=4$ and
the bound holds.

### Two distances between zeros

For $a=1,2$ let $N_a$ count the $j$ with $j,j+a\in Z$.
We show $N_a\le2$. Suppose first that the nodes
$z_i=\xi_i^a$ are distinct. Put $F(X)=\prod_i(X-z_i)$.
As in [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Section 5]],
the two zero sums give a polynomial $Q_j$ of degree at most
one with
$$
 Q_j(z_i)=A_i\xi_i^j F'(z_i).
$$
Indeed the vectors $(1/F'(z_i))_i$ and $(z_i/F'(z_i))_i$
span the kernel of the two rows $1,z_i$, by interpolating
$1,X,X^2$ and comparing cubic coefficients.

Write $Q_j(X)=u+vX$. On the unit circle
$|Q_j(X)|^2=|u|^2+|v|^2+\bar u vX+u\bar v/X$. Its values
at the nodes are fixed, so all three coefficients are fixed
by interpolation after multiplication by $X$. This determines
$|u|^2,|v|^2$ up to order by their sum and product. Also
$Q_j(1)$ is fixed and nonzero since the unique node 1 comes
from $\xi_i=1$. Thus $u\overline{Q_j(1)}=|u|^2+u\bar v$
determines $u$ for each order, and $v$ follows. Equal
polynomials give equal dates modulo $t$ by generation with
the original frequencies.

Only squaring at even $t$ can merge nodes. Take $G(2j)$
and $G(2j+1)$ separately. Neither vanishes identically.
With at most two active nodes there are no consecutive zeros
by Vandermonde. With three active nodes all distinct squares
are used. They include 1 and generate the roots of order $t/2$.
At the start of a consecutive zero pair the vector of the
three summands lies in a one-dimensional kernel. The coordinate
at 1 is fixed and nonzero on this parity, so the vector is
fixed. Generation gives at most one start per parity. This
proves the bound also in the collision case.

Put $w=|Z|$. If $w=0$ we are done. Of the cyclic gaps
between consecutive zeros exactly $N_1$ have length one
and at most $N_2$ have length two. Thus
$$
 t\ge3w-2N_1-N_2\ge3w-6,\qquad 3h\ge2t-6 .
$$
If $h\ge3$ and $t\ge2h+1$, this forces $h\le4$. For $h=4$
only $t=9$ remains, impossible since $0\in S=-S$ gives odd
$h$ at odd $t$. For $h=3$ only $t=7$ remains. Then
$S=\{0,j,-j\}$ and inversion evaluates a nonzero Laurent
polynomial of powers $-1,0,1$ on all seven roots since
$\omega^j$ has order seven. At most two evaluations vanish,
giving at least five frequencies. This contradiction proves
$h/t\ge1/2$.

### Sharpness for negative conductor

For $a\ge4$ take the four pairs of odd and even lengths
$$
 (a+2,1),\qquad (2,4),\qquad (a,2),\qquad (2,1).
$$
The longest odd run is unique. Put $U=3^{a+3}$, $V=2^{a+7}$
and $R=U/V$. Here $K=2a+6$, $n=2a+14$ and
$\Delta=V^2-U^2<0$ since $3^7>2^{11}$ and $R$ increases.

In the coordinate $z=x+1$ a circuit $(k,\ell)$ sends $z$
to $3^k2^{-k-\ell}z+1-2^{-\ell}$. The first two circuits
together send $z$ to $(3R/4)z+129/128$, the last two to
$(4R/3)z+43/32$. Hence the lap sends $z$ to
$$
 R^2 z+\frac{43}{32}(R+1).
$$
The fixed point is $43V/(32(V-U))$. Subtracting one preserves
its reduced denominator. Since $V/32$ is a power of two and
$U-V$ is odd,
$$
 q=\frac{U-V}{\gcd(U-V,43)} .
$$
As $V/U\to0$ this gives $\log q/\log|\Delta|\to1/2$,
even along $a\equiv1\bmod4$ where $\gcd(n,K)=8$.
