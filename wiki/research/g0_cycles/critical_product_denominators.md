---
name: research/g0_cycles/critical_product_denominators
desc: |
  A proposed logarithmic gain in L14456(1) for primitive critical
  products of neighboring Christoffel words, using signed relations
  among several rotations.
tags: []
sources: []
created: 2026-12-26T00:08:17Z
updated: 2026-12-26T07:26:55Z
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
the least period of the coloring permits.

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
implied constant. The estimates below allow $2^{-19}$ for this constant.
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
 G2^L\le J2^n,\qquad \log_2 q\ge L-\log_2(2nJ). \tag{1}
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
 \log_2 q\ge n/R-\log_2(2nR).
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
to control all prefixes through $p=B$.

## A bound on the rank of the prefix data

Call $i$ good if $b_{i,t}\le8t\rho$ at all three lengths $t=h,B,16B$. The
average of $b_{i,t}$ over $i$ is $t\rho$, so at least $5J/8$ starts are good.
On these rows consider the indicator columns
$$
 P_{p,j}(i)=\mathbf{1}_{\{b_{i,p}=j\}},\qquad
 0\le p<h,\quad 0\le j\le \lfloor8h\rho\rfloor.
$$
Their number $M$ satisfies
$$
 M\le h+8h^2\rho\le 1+82c^2 f^2. \tag{2}
$$
Indeed $h\le 1+2TJ/n\le 1+2c^2f^2$ and
$h^2\rho\le 2\rho+8T^2JK/n^2\le10c^2 f^2$.

### Extending the span of the columns

Every column $P_{p,j}$ with $0\le p\le B$ and arbitrary $j\ge0$ lies in the
rational span of the initial $M$ columns on the good rows.

Put $H=(M+1)!$. To obtain a basis of the rational left nullspace, fix a
nonsingular maximal minor of size $s$ and express each remaining row in the
span of its rows. Clearing the determinant gives an integral relation $v$
with at most $s+1$ entries, each bounded in absolute value by $s!$ by
expansion. Thus $\|v\|_1\le H$. Each relation has its own nonzero entry
outside the chosen rows, so these relations are independent and span.

For each such $v$, the first $h$ terms cancel in $Z=\sum_i v_i A_i$,
since both exponents are fixed by $(p,j)$. Every remaining term contains
$2^{h\ell_a}$, and $G$ is odd. Using $G>2^{n-T/2}/(2n)$ and $h\ell_a\ge T$,
$$
 G2^{h\ell_a}\mid Z,\qquad
 \frac{|Z|}{G2^{h\ell_a}}\le 2nJH\,2^{-T/2}=o(1).
$$
Here (2) gives $\ln H=O((\ln n)^3/\ln\ln n)=o(T)$. Thus $Z=0$ exactly.

### Separating the exponents

Write $E=p\ell_a+j\ell_b$ and $W=pk_a+jk_b$ for the length and weight
of a prefix ending just before an $a$ block. For every such prefix,
$$
 0\le\lambda E-W=px+jy\le Jx+Ky=\delta<1.
$$
Thus $W=\lfloor\lambda E\rfloor$. If $\Delta E=0$, the integer
$\Delta W$ is zero as well. The matrix with columns $(\ell_a,k_a)$
and $(\ell_b,k_b)$ has determinant $\pm1$, so the pairs $(p,j)$ agree.

Let $U=2+\lceil\log_2 H\rceil$. On good rows, $p<16B$ implies
$j\le128B\rho$. For two such prefixes, $Jx,Ky<1$ give
$$
 |\lambda\Delta E-\Delta W|
 \le16Bx+128B\rho y\le144B/J
 \le144cf n^{-2/5}=o(n^{-1/3}).
$$
Suppose $0<|\Delta E|\le U$. Then $|\Delta W|\le U+1$. If $\Delta W=0$,
the left side is at least $\lambda$. Otherwise apply
[Matveev's bound (Theorem 3.1)](https://nyjm.albany.edu/j/2020/26-32v.pdf#page=4)
to $\Delta E\ln2-\Delta W\ln3$. The bases $2,3$ are multiplicatively
independent, the field degree is one, and the heights are fixed. Dividing
by $\ln3$ gives a lower bound $\gg(2+U)^{-C}$ with $C$ absolute. Since
$\ln(2+U)=O(\ln\ln n)$, this too contradicts the displayed estimate.
Distinct pairs in this range are therefore separated in $E$ by more than $U$.

### Recovering the coefficients

On good rows, $p\le B$ gives $E\le9B\ell_a$ since $j\le8B\rho$ and
$\rho\ell_b\le\ell_a$. The order of exponents across rows can differ from
the order of prefix indices. Group equal pairs and process **every**
$E\le9B\ell_a$ in increasing order, including those with $p>B$.

Once the smaller coefficients vanish, divide $Z=0$ by $2^E$ and reduce
modulo $2^U$. Larger exponents with $p<16B$ disappear by separation,
even just beyond the cutoff. For $p\ge16B$ the distance is at least
$7B\ell_a>U$. What remains is
$$
 3^{k-k_a-W}\sum_i v_i P_{p,j}(i)\equiv0\pmod{2^U}.
$$
The power of three is odd and the sum has absolute value at most $H<2^U$.
It is therefore zero. Induction gives this for every target column and
every basis relation $v$, proving the span assertion by orthogonality.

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

For large $n$, $2M+2<J$. Choose a nontrivial dependence among the good
rows in this interval. Start at the first nonzero coefficient, at $i_0$,
end at the last, and fill unused positions between them with zeros.
After dividing by $z^{C_{i_0}}$ we have
$$
 \sum_{s=0}^d a_s(z)F_{t+s}(z)=0\quad(0\le t\le B),\qquad
 F_j(z)=z^{C_{i_0+j}-C_{i_0}}\quad(0\le j\le B+d).
$$
Here $1\le d\le2M+1$ since a single row cannot vanish. The two nonzero
endpoints $a_0,a_d$ determine a unique extension to all $t\in\mathbb Z$
over $\mathbb Q(z)$, agreeing on all $B+d+1$ prescribed terms.

### Why the extension stays monomial

Let $A(z)$ be the invertible companion matrix. For independent $z,w$,
the sequences
$$
 F_t(z)F_t(w)-F_t(zw),\qquad F_t(z)F_t(1/z)-1
$$
vanish on the prescribed segment. They are scalar outputs of the matrices
$$
 (A(z)\otimes A(w))\oplus A(zw),\qquad
 (A(z)\otimes A(1/z))\oplus [1],
$$
respectively. The substitutions into $\mathbb Q(z,w)$ are field embeddings,
so both matrices are invertible. By Cayley–Hamilton the two differences
satisfy recurrences with nonzero constant terms of orders at most $d^2+d$
and $d^2+1$. Since $d=O(f^2)$ and $f^4=o(B)$, the consecutive zeros
propagate in both directions.

Fix $t$ and write $R(z)=F_t(z)$. The second identity excludes zero.
For each nonzero algebraic $a$, $R(zw)$ has neither zero nor pole at $z=a$
because $aw$ is transcendental. By $R(zw)=R(z)R(w)$ the same holds for
$R(z)$. Hence $R(z)$ is a scalar times $z^{e_t}$ for some integer $e_t$,
and the first identity forces the scalar to be one.

### Affine exponents on residue classes

The reciprocal $F_t(1/z)$ is recurrent by substituting $1/z$ in the
recurrence. Over $L=\overline{\mathbb Q(z)}$, Jordan form writes both
sequences as sums of terms $p(t)\gamma^t$ with $\gamma\ne0$. Let $m$
annihilate the torsion of the group generated by both sets of bases.
The subgroup of $m$th powers is finitely generated and free abelian.

On $t=r+mu$, write $\gamma^t=\gamma^r(\gamma^m)^u$. For free generators
$\eta_1,\ldots,\eta_s$ of that subgroup, both expressions now come from
$L[u][X_1^{\pm1},\ldots,X_s^{\pm1}]$ by setting $X_i=\eta_i^u$.
This evaluation into sequences is injective. Distinct Laurent monomials
give distinct bases. To isolate one base in a relation, apply the shift
minus each other base more times than the degree of its polynomial.
This kills the other terms while preserving a nonzero leading coefficient
on the chosen one.

The two ring elements therefore multiply to one. Comparing the extreme
powers of each variable shows that a unit is a single Laurent monomial
times a unit of $L[u]$, hence times a scalar. Thus $F_{r+mu}=a_r b_r^u$.
Comparing $u=0,1$ gives
$$
 e_t=\alpha_r+\beta_r t\quad(t\equiv r\bmod m),\qquad
 \beta_r=(e_{r+m}-e_r)/m,\qquad \alpha_r=e_r-r\beta_r.
$$

### The number of frequencies

Color $t$ by the pair $(\alpha_r,\beta_r)$, with least period $P$.
Write $I_{\alpha,\beta}$ for its color indicators and choose one $v$
with $v^m=z$. Since $m\alpha,m\beta$ are integers, Fourier inversion gives
$$
 F_t=\sum_{\beta,\,\zeta^P=1} H_{\beta,\zeta}(v^{m\beta}\zeta)^t,\qquad
 H_{\beta,\zeta}=\sum_\alpha
  \widehat I_{\alpha,\beta}(\zeta)v^{m\alpha}.
$$
The indicator coefficients are algebraic numbers and $v$ is transcendental.
Thus $H_{\beta,\zeta}$ is nonzero whenever any summand is nonzero. Distinct
pairs $(\beta,\zeta)$ give distinct bases. Applying the recurrence and using
independence of exponentials shows that each active base is a root of the
degree-$d$ recurrence polynomial. For the union $S$ of the Fourier supports
of all color indicators this yields
$$
 |S|\le\#\{(\beta,\zeta):H_{\beta,\zeta}\ne0\}\le d. \tag{3}
$$

## The cost of a long period

Suppose $P\le B^{1/3}$. We have $P\beta_r=e_{r+P}-e_r\in\mathbb Z$.
If adjacent slopes differ, the gaps $e_{t+1}-e_t$ on one progression
modulo $P$ have nonzero integer step. At least $\lfloor B/P\rfloor$ of
these gaps occur among the first $B$ gaps of the original segment.
Even for negative step, these distinct nonnegative integers sum to at least
$\binom{\lfloor B/P\rfloor}{2}\gg B^{4/3}$. This exceeds the total
$8B\rho$ allowed at the good start $i_0$ since $\rho\le f^2=o(B^{1/3})$.

If all slopes agree, the gaps repeat after $P$ on the segment. Since
$P<J$, the starts $i_0$ and $i_0+P$ are distinct. They agree on at least
$B-P$ full gaps, contradicting (1) since
$(B-P)\ell_a/T\ge(B-P)/(2c^2f^2)\to\infty$. Hence $P>B^{1/3}$.

### Counting frequencies of a finite coloring

Regard the colors as standard basis vectors. Fourier inversion shows that
the orders in $S$ have least common multiple $P$. Since each indicator
is rational, Galois conjugation gives all $\varphi(d')$ frequencies of
each supported order $d'$.

Write $X=\ln P$ and $r=\omega(P)$. If $r<X/(4\ln X)$, some prime power
dividing $P$ exceeds $X^4$, since otherwise $P\le X^{4r}$. A supported
order containing that prime power gives more than $X^4/2$ frequencies.

Otherwise select the largest $\lceil r/2\rceil$ distinct primes of $P$.
Each has index at least $r/2$ among all primes, so the prime number theorem
gives $p-1\ge V=r\ln r/4$ for large $r$. An order containing $s\ge2$
selected primes contributes at least $V^s\ge sV^2/2$ frequencies. If such
orders cover at least $r/4$ selected primes, summing over distinct orders
gives $|S|\ge rV^2/8$.

### Isolated primes

Otherwise at least $r/4$ selected primes are isolated, meaning no supported
order contains one alongside another selected prime. Write $I$ for this
set. By the Chinese remainder theorem use coordinates
$(x,y)\in(\prod_{p\in I}X_p)\times Y$, where $X_p$ is the full $p$-primary
component and $Y$ collects all other components.

No Fourier term involves two isolated coordinates. Thus for fixed $y$ the
indicator vector is a constant plus a sum of functions of individual $x_p$.
If two could vary, choose two values of each giving four standard basis
vectors with $v_{00}+v_{11}=v_{01}+v_{10}$ and $v_{00}$ different from both
vectors on the right. The coordinate of $v_{00}$ rules this out. Hence the
fractions $\delta_p$ of $y$ for which $x_p$ varies sum to at most one.
Each fraction is positive by minimality of $P$.

For each $p\in I$, Fourier inversion in $x$ and the single-coordinate
decomposition give a color indicator $I_a$ and a nontrivial character
$\chi$ on $X_p$ such that
$$
 H_p(y)=\mathbb E_x I_a(x,y)\overline{\chi(x_p)}\not\equiv0.
$$
It vanishes unless $x_p$ can affect the color at $y$. With normalized
Fourier coefficients on $Y$, Cauchy–Schwarz and Parseval give
$$
 |\widehat H_p(\psi)|^2\le\delta_p\,\mathbb E_y|H_p|^2,\qquad
 \sum_{\psi}|\widehat H_p(\psi)|^2=\mathbb E_y|H_p|^2>0.
$$
Thus at least $1/\delta_p$ characters $\psi$ occur. Each gives a full
coefficient of $I_a$ with character $\chi$ at $p$, trivial characters at
the other isolated primes, and $\psi$ on $Y$. Units acting on $X_p$ alone
fix $\psi$ and conjugate $\chi$ to at least $p-1$ distinct characters,
since its order is a positive power of $p$. These sets are disjoint across
isolated primes. Consequently
$$
 |S|\ge V\sum_{p\in I}1/\delta_p\ge V|I|^2\ge Vr^2/16.
$$

### Closing the bound uniformly

When $r\ge X/(4\ln X)$, both $rV^2/8$ and $Vr^2/16$ are at least
$r^3\ln r/64$ for large $r$. Since $\ln r\ge(\ln X)/2$ in this case,
we obtain $|S|\ge 2^{-13}X^3/(\ln X)^2$. The case of fewer primes gives
the same bound from $X^4/2$.

Now $P>B^{1/3}$ gives $X\ge(\ln n)/32$ eventually. The function
$X^3/(\ln X)^2$ is eventually increasing, so no upper bound on $P$ or
on the torsion exponent $m$ is needed. Together with (2) and (3) this gives
$$
 2^{-28}f^2\le |S|\le d\le 2M+1\le 3+164c^2f^2.
$$
Fix $c=2^{-18}$. Since $164c^2<2^{-28}$ and $f^2\to\infty$, this is
impossible for all sufficiently large $n$. Thus $\log_2 q\ge T/2$
with the stated absolute constant, uniformly in the blocks and the word.
This argument gives no numerical threshold for $n$.

## A limit of the coloring argument

The order of the Fourier bound is sharp for arbitrary finite colorings.
For an integer $h\ge2$, take the first $h$ primes $p_0,\ldots,p_{h-1}$
exceeding $h$ and put $P=h\prod_j p_j$. In Chinese remainder coordinates
$y=t\bmod h$, $x_j=t\bmod p_j$, use the binary color
$A(t)=\mathbf{1}_{\{x_y=0\}}$.

Each nontrivial character of $x_j$ has partial coefficient
$\mathbf{1}_{\{y=j\}}/p_j$, so all $h$ frequencies in $y$ occur with it.
No term involves two $x_j$ coordinates. The supported orders therefore
have least common multiple $P$, and the union of the two indicator
supports satisfies
$$
 h\sum_j(p_j-1)\le |S|\le h\sum_j(p_j-1)+h.
$$
By the prime number theorem, $\sum_j(p_j-1)\asymp h^2\ln h$ and
$\ln P\asymp h\ln h$. Thus $|S|\asymp(\ln P)^3/(\ln\ln P)^2$.
This example concerns the coloring estimate alone. It gives no upper
bound for denominators of critical products.

## Standing

The proposed bound and its proof strategy come from the linked draft at revision
[147c7d7](https://github.com/rbajaj5/critical-collatz-products/commit/147c7d7731da29330d42c405ed49625aab2a4ad4).
The source is an AI-assisted draft by rbajaj5 with OpenAI Codex.
The Codex reader preparing this report (GPT-6) read the full
statement and proof and participated in the drafting, so the
reading is not independent. The explicit constant and the example showing
sharpness for general colorings are additional deductions in this report.
No verification record is filed and the report has no tier.
The argument uses no computational premise.

## What this leaves open

The argument leaves a logarithmic gap to the primitive examples.
It gives no change to the moment formula in L14456(2) and no
bound of this strength for general parity words. Integer cycles
were already excluded in the stated family.
