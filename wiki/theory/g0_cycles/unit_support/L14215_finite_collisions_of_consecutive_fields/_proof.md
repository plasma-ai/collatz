---
name: theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_proof
desc: |
  Take separate gcds of the Pell indices in the two fields.
  The middle sites give the same divisor on both sides.
  Bound the reduced indices and the gap by two real linear
  forms in logarithms. Use L10642 at gap one.
tags: []
sources: []
created: 2026-12-22T23:09:17Z
updated: 2026-12-22T23:09:17Z
---

***

For [[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_index|L14215]],
write $x,y,z$ for $x,Sx,S^2x$ and $3x+1=cy$, $c=2^a$.
Use primes for a second triple. We first reduce a collision to an
equality of two positive integers. This part is elementary. For the
bounds we use Matveev's additive Corollary 2.3 and, at $c=2$, the
integer forms and certificate from L10642. All logarithms are natural.

## What one field determines

We use the normalization in
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|the Pell argument of L14036]].
We detail which steps hold when $3\mid x$. Write $t=3x$ and
$t(t+1)=d v^2$ with $d$ squarefree and $v>0$. This product lies
strictly between $t^2$ and $(t+1)^2$, so $d>1$. Equal fields give
equal $d$, since the ratio of two positive nonsquares defining the
same quadratic field is a rational square.

The number $2t+1+2v\sqrt d$ is a unit of norm one in
$\mathbb Z[\sqrt d]$. The least such unit $\epsilon>1$ exists by
discreteness of the integer half-trace $(u+u^{-1})/2$ for these
units. Dividing by a power of $\epsilon$ into $[1,\epsilon)$ shows
that every unit of norm one above one is a power of $\epsilon$.
For the half-traces $u_i$ of $\epsilon^i$,
$$
 u_0=1,\qquad u_{i+2}=2u_1u_{i+1}-u_i,\qquad u_{2i}=2u_i^2-1 .
$$
Thus $u_{2i}$ is odd and $u_{2i+1}$ has the parity of $u_1$.
Our half-traces $6x+1$ are $3\bmod4$. If $u_1$ is odd, every
even index gives $1\bmod4$. If $u_1$ is even, odd indices give
even half-traces and multiples of four give $1\bmod4$. Taking
$\eta=\epsilon$ in the first case and $\eta=\epsilon^2$ in the
second, all occurrences use positive odd indices of $\eta$.
No condition modulo three has entered.

Use the factor polynomials of
[[theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_index|L10643]].
For $\lambda>1$ of norm one with integer half-trace $A$, let
$T_k(A)=(\lambda^k+\lambda^{-k})/2$. For $k=2h+1$ put
$$
 \begin{aligned}
 U_{-1}(A)&=0,\quad U_0(A)=1,\quad
 U_{h+1}(A)=2A U_h(A)-U_{h-1}(A),\\
 W_k(A)&=U_h(A)+U_{h-1}(A)
       =\lambda^{-h}\sum_{i=0}^{2h}\lambda^i,\\
 V_k(A)&=U_h(A)-U_{h-1}(A)
       =\lambda^{-h}\sum_{i=0}^{2h}(-\lambda)^i .
 \end{aligned}
$$
The sums follow by the recurrence. Both are positive by geometric
summation. Pairing opposite exponents gives even integers
$\pm2T_i(A)$ around the middle term $\pm1$, so both factors
are odd. Squaring the geometric sums gives the identities
$$
 T_k(A)-1=(A-1)W_k(A)^2,\qquad
 T_k(A)+1=(A+1)V_k(A)^2.                                  \tag{1}
$$
These hold at every odd index, including multiples of three.

Apply (1) with $\lambda=\eta$. The two left sides are $6x$ and
$2cy$. The second has valuation $a+1$ at two since $y$ is odd.
The field therefore fixes the full gap $a$ and the two rational
square classes $[x],[y]$. Applying this twice shows that $P(x)$
determines $R(x)$.

Conversely, $y,z$ are prime to three. Two positive integers prime
to three in the same rational square class agree modulo three,
since their ratio is the square of a rational unit at three.
Thus $[y],[z]$ determine the parities of the two gaps by
$2^a y\equiv2^{a(y)}z\equiv1\bmod3$. The first radicand is
$3x\,2^a y$ and the second is $3y\,2^{a(y)}z$. Their classes
are fixed by $R(x)$, proving the converse.

## The same divisor in two equations

Suppose $x<x'$ and $P(x)=P(x')$. The first gaps coincide, so
$y<y'$. In each field separately take the two normalized indices
$n,n'$, set $e=\gcd(n,n')$, and now use $\lambda=\eta^e$ in (1).
The reduced lengths $k=n/e,k'=n'/e$ are coprime and odd.
The two fields can give different values of $e$.

For either sign, the corresponding factors at $k,k'$ are coprime.
Indeed, if a prime divided both integers, reduce the coefficients
of $\mathbb Z[\sqrt d]$ modulo that prime and send $\sqrt d$ to a
square root of $d$ over the algebraic closure of the residue field.
The unit $\lambda$ stays invertible. The two geometric sums for the
same base $\lambda$ or $-\lambda$ vanish. Multiplying by the base
minus one shows that its order divides both lengths, so the base
equals one. Both lengths would vanish in the residue field,
contradicting coprimality. This also covers ramified primes.

Let $A$ denote the half-trace after this reduction for the field
at $x$, and $C$ the corresponding half-trace for the field at $y$.
For the larger occurrence use $J$ in the first field and $j$ in
the second. By (1),
$$
 2cy'=(A+1)V_J(A)^2,\qquad 6y'=(C-1)W_j(C)^2 .
$$
The smaller occurrence gives the same equations with its own
indices. Taking gcds on each side in each field gives, for
$g=\gcd(y,y')$,
$$
 A+1=2cg,\qquad C-1=6g.                                   \tag{2}
$$
The odd trace polynomial $T_J$ fixes each of $0,1,-1$, as follows
from its recurrence. Thus $A\equiv T_J(A)=6x'+1\equiv1\bmod3$.
In particular $cg\equiv1\bmod3$, $cg\ge4$, and $g$ is odd and
prime to three.

Since $y'>g$, the larger occurrence gives
$$
 W_j(6g+1)=V_J(2cg-1)=t_0>1,\qquad y'=g t_0^2,             \tag{3}
$$
with $j,J\ge3$ odd. The coprimalities used above say nothing
about $\gcd(j,J)$. Reduction of (3) modulo three gives
$j\equiv1\bmod3$ from $W_j(1)=j$ and $V_J(1)=1$.
There is no corresponding restriction on $J$ from this test.

Conversely, take $g\ge1$ odd, $c=2^a$ with $a\ge1$ and
$cg\equiv1\bmod3$. Given the equality of factors in (3), put
$$
 x_0=(cg-1)/3,\qquad x_1=(cg t_0^2-1)/3 .
$$
Since $t_0=V_J(2cg-1)\equiv1\bmod3$ and $t_0$ is odd, both
starts are positive odd integers with successors $g,g t_0^2$.
Equation (1) gives
$$
 \frac{x_1}{x_0}=W_J(2cg-1)^2,\qquad
 \frac{3g t_0^2+1}{3g+1}=V_j(6g+1)^2 .
$$
The ratios of the corresponding radicands are squares, so these
two starts collide. The construction does not require $x_0$ to
be the smaller member of the original collision.

## A lower bound on the indices

Put $N=\max(j,J)$, $G=\ln g$, $H=a+2G+10$. We need $N\ge g$,
automatic if $g=1$. Otherwise $g\ge5$. We use the equal-core
comparison in
[[theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_proof|L10643's index lower bounds]]
and check it for odd indices without any condition modulo three.
Modulo $2g$ the two arguments of (3) are $1,-1$. Since
$W_j(1)=j$ and $V_J(-1)=(-1)^{(J-1)/2}J$, we get
$$
 j\equiv(-1)^{(J-1)/2}J\pmod{2g}.                         \tag{4}
$$
If $c=2$, then $W_J(6g+1)>V_J(4g-1)$, so $j<J$.
Indeed $W_J$ increases with the half-trace and with odd index
by its symmetric sum, and $W_J>V_J$ at the same argument for
$J>1$. If $c\ge4$ and $h=(j-1)/2$ then
$$
 V_j(2cg-1)\ge(16g-3)^h>(12g+3)^h\ge W_j(6g+1).
$$
For the outer bounds, both sequences indexed by $h$ satisfy
the $U$ recurrence. They start at one with next terms $2A-1$
for $V$ and $2A+1$ for $W$. At $A>1$ the successive ratios are
at least $2A-1$ for $V$ by induction and at most $2A+1$ for $W$.
Thus $j\ne J$. The difference in (4) is a nonzero multiple of
$2g$ of magnitude at most $2N$, proving $N\ge g$.

## Two bounds for real logarithms

We use the first and last logarithm comparisons of L10643 directly
at equal cores. We restate the input in the weaker form needed
here. For $n=3,4$ in a real number field of degree $D$ take $n$ positive
numbers $\gamma_i\ne1$ and integers $b_i$ with
$\Lambda=\sum_i b_i\ln\gamma_i\ne0$. If
$$
 A_i\ge\max\{D h(\gamma_i),|\ln\gamma_i|,0.16\},\qquad
 B_*\ge\max_i |b_i|,
$$
then
$$
 \ln|\Lambda|>
 -2^{6n+20} D^2\Big(\prod_i A_i\Big)
 (1+\ln D)(1+\ln B_*).                                   \tag{5}
$$
This uses the second constant in the minimum in
[[../library/matveev_2000_linear_forms/_index|Matveev, Corollary 2.3]],
printed page 1219, (2.4), (2.6) and the $B^*$ option of (1.4).
It requires no independence of the logarithms. The absolute
logarithmic height $h$ from Section 5 gives $\ln\max(p,q)$ for
a reduced positive rational $p/q$. A real quadratic unit $u>1$
of norm one has height $(\ln u)/2$ since its other conjugate is
$u^{-1}$ and the finite places contribute zero.

### The two units

Let $\alpha,\beta>1$ have half-traces $6g+1,2cg-1$ respectively,
each given by $A+\sqrt{A^2-1}$ at its half-trace $A$. Put
$u=\alpha^j$, $v=\beta^J$ and $\rho=c/3$. By (1) and (3),
$$
 12g t_0^2=u+u^{-1}-2,\qquad 4cg t_0^2=v+v^{-1}+2.
$$
Hence $\rho(u+u^{-1}-2)=v+v^{-1}+2$. For $\lambda_0=\rho u/v$,
$$
 \sqrt{\lambda_0}=\frac{1+1/v}{1-1/u}>1,\qquad
 \lambda_0<1+\frac{2(1+\rho)}{v}+\frac1{v^2}
            <\exp\!\left(\frac{2(1+\rho)}{v}\right).
$$
The last inequality follows from the quadratic term of the
exponential. Thus even if the two units coincide,
$$
 0<L=j\ln\alpha-J\ln\beta+\ln(c/3)
   <2(1+\rho)\beta^{-J}<2c\beta^{-J}<\frac1{cg}.           \tag{6}
$$
Indeed $J\ge3$ and $\beta>4cg-3>3cg$ since $cg\ge4$.

Both unit logarithms lie between one and $H$, by
$12g<\alpha<14g$, $3cg<\beta<4cg$. Use (5) with $n=3$ in
$\mathbb Q(\alpha,\beta)$ of degree at most four. Take
$$
 (A_1,A_2,A_3)=(2H,2H,4(a+2)),\qquad B_*=N.
$$
The third height is $\ln\max(c,3)<a+2$. Since $1+\ln4<3$ and
$768\cdot2^{38}<10^{15}$, we obtain
$$
 \ln L>-10^{15}H^2(a+2)(1+\ln N).
$$
Comparing with (6), using $\ln(2c)<H$ and $a+2<H$, gives
$J\ln\beta<2\cdot10^{15}H^3(1+\ln N)$.
Then $j\ln\alpha=J\ln\beta-\ln(c/3)+L$ yields
$$
 N<3\cdot10^{15}H^3(1+\ln N),\qquad
 G\le\ln N<80+6\ln H.                                    \tag{7}
$$
For the second bound, $z/(1+\ln z)$ increases for $z>1$ and
exceeds $K$ at $z=(2K)^2$ for $K\ge1$, since
$4K>1+2\ln(2K)$. Use $K=3\cdot10^{15}H^3$ and
$\ln(6\cdot10^{15})<40$.

### Retaining only the first unit

Since $\beta>4cg-3$ and $\ln(1+t)<t$ for $t>0$, we have
$$
 0<e_\beta=\ln(4cg/\beta)<\frac3{4cg-3}<\frac1{cg}.
$$
Subtracting $J e_\beta$ from $L$ gives
$$
 L_1=j\ln\alpha-J\ln g+\big(a-(a+2)J\big)\ln2-\ln3,
 \qquad 0<|L_1|<\frac{2N}{cg}.                            \tag{8}
$$
Indeed, vanishing would make $\alpha^j$ rational despite its
distinct conjugate $\alpha^{-j}$. For $g=1$ omit the $\ln g$
term entirely.

Apply (5) in $\mathbb Q(\alpha)$, of degree two, with parameters
$G+3,2G,2,3$, deleting $2G$ when $g=1$. These suffice since
$\ln\alpha<G+3$ and $g>1$ implies $g\ge5$. Their product is
at most $12(G+3)(G+1)$ in both cases. The coefficients have
absolute value at most $HN$ and
$1+\ln(HN)<81+7\ln H$ by (7). With $1+\ln2<2$ and
$96\cdot2^{44}\cdot81<10^{18}$ we get
$$
 \ln|L_1|>-10^{18}(G+3)(G+1)(1+\ln H).
$$
Together with (8) this bounds $a\ln2+G$ by
$\ln(2N)+10^{18}(G+3)(G+1)(1+\ln H)$. Thus by (7) and
$\ln2>1/2$,
$$
 a<2\cdot10^{19}(G+3)(G+1)(1+\ln H).
$$
Now $G+3<83(1+\ln H)$ and $G+1<81(1+\ln H)$, so
$$
 H<2\cdot10^{23}(1+\ln H)^3.
$$
The ratio $H/(1+\ln H)^3$ increases above $e^2$ and at
$10^{30}$ exceeds $10^{30}/71^3>2\cdot10^{23}$.
Here $\ln(10^{30})<70$ follows from $(27/10)^7>1000$
and $e>27/10$. Consequently
$$
 H<10^{30},\qquad \ln N<500,\qquad N<10^{109},             \tag{9}
$$
where the last bound reinserts $\ln N<500$ into (7).
Finally $4cy'=v+v^{-1}+2<4v$, so
$\ln x'<\ln(cy')<J\ln\beta<NH<10^{139}$.
This bounds both inputs, without requiring the smaller middle
site to equal $g$.

## Why the gap-one proof applies

Suppose $c=2$. Then $g\equiv5\bmod6$, and the index comparison
gives $1<j<J$ and $J\ge g$. We use two intermediate results of
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_proof|the proof of L10642]].
Its statement restricts both indices modulo three. The following
checks explain why its argument covers the present indices.

### Large divisors

Put $R_0=V_j(6g+1)$ and $S_0=W_J(4g-1)$. By (1),
$$
 (3g+1)R_0^2-3g t_0^2=1,\qquad 2g t_0^2-(2g-1)S_0^2=1.
$$
These positive integer coordinates suffice for L10642, (6) to
(8). For every integer $m\ge0$ that lemma supplies three
independent integer linear forms in $(t_0,R_0,S_0)$, each of
absolute value below
$$
 60 t_0 E^{-m}+Q^{m+1}/t_0,\qquad
 Q=2500(g+1),\qquad E=3(g-1/2)^2/50 .
$$
The lemma uses the conic equations alone at this step.
We have $t_0^2>\beta^J/(8g)>g^{g-1}$ since $\beta>6g$.
For $g\ge100000$, $E>2Q$ and $Q<g^2$. Choose $m$ maximal with
$4Q^{m+1}\le t_0$, possible by the bound for $t_0$. Then
$t_0<4Q^{m+2}<g^{2m+5}$, so $m>(g-11)/4$.
Throughout this range
$$
 2^{(g-11)/4}>g^5>960Q^2 .
$$
The first inequality holds at $100000$ and the log ratio increases
since $(\ln2)/4>5/g$. The second follows from $Q<g^2$.
Thus each form has absolute value below $240Q^2/2^m+1/4<1/2$.
All three vanish, contradicting independence.

### Small divisors

For $5\le g<100000$ with $g\equiv5\bmod6$ we have
$3<\ln\beta<\ln\alpha<16$. In (6) use
$L<(10/3)\beta^{-J}$. Take $n=3$, $D\le4$, parameters
$32,32,8$ and $B_*=J$ in (5). As in L10642 this gives
$$
 3J<2+C_0(1+\ln J),\qquad C_0=2^{38}\cdot16\cdot32^2\cdot8\cdot3
 <10^{18}.
$$
Thus $J<10^{22}$ by comparison at $10^{22}$ using
$\ln(10^{22})<66$, then monotonicity of the difference.

Write $\kappa=\ln\alpha/\ln\beta$, $\nu=\ln(2/3)/\ln\beta$
and let $\|\cdot\|$ denote distance to an integer. For any positive
integer $q$, the triangle inequality gives
$$
 \|q\nu\|-10^{22}\|q\kappa\|
 \le \|q(\nu+j\kappa)\|
 \le qL/\ln\beta < 4q\beta^{-J}.
$$
For each of the 16,666 possible $g$, the
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence/_index|certificate of L10642]]
finds a $q$ and a positive lower bound $\epsilon$ for the left
side using outward integer enclosures. It gives an integer $b$
with $(8g-3)^b\epsilon>4q$ and $b\le16$. As $\beta>8g-3$,
this forces $J<b\le16$. The reduction uses only $j<J<10^{22}$,
so it includes $3\mid J$. The same certificate's final recurrence
loops also include these indices.

For a direct check after the cutoff, both recurrence coefficients
$2(6g+1),2(4g-1)$ are $-2\bmod8$. Since
$U_h(-1)=(-1)^h(h+1)$, we have
$$
 W_j(6g+1)\equiv(-1)^{(j-1)/2},\qquad
 V_J(4g-1)\equiv(-1)^{(J-1)/2}J\in\{1,5\}\pmod8 .
$$
Thus $j\equiv1\bmod4$, and (3) modulo three gives
$j\equiv1\bmod12$. The only possible $1<j<J<16$ are $13,15$.
By (4) we need $2g\mid28$, impossible for $g=5,11$, the only
admissible $g\le J$. This rules out gap one.

## Counting labels

Since $e<3$, every start in a collision is below $3^{10^{139}}$.
Computing the two squarefree parts for each odd start below
this integer would therefore determine $B$. Among $K$ consecutive
distinct sites every pair and triple from the first $K-2$ positions
uses only those sites. Discarding at most $B$ starts leaves all
these labels distinct. Pair equality is equivalent to triple
equality, and there are at most $F^2$ pairs and $H_s^3$ triples.
On a least period the sites are distinct and both labels wrap
around, so no positions are lost at the end.
