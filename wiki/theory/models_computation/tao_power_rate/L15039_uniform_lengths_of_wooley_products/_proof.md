---
name: theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_proof
desc: |
  Choose one starting multiple to avoid exceptions at
  every step, then use the factors saved along the way
  to divide out the multiplier.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §4"
  - "A. Languasco and A. Zaccagnini, Computing the Mertens and Meissel-Mertens constants for sums over arithmetic progressions, Experimental Mathematics 19 (2010), 279–284, equation (1) in arXiv:0906.2132v1"
  - "D. R. Heath-Brown, Arithmetic applications of Kloosterman sums, Nieuw Archief voor Wiskunde (5) 1 (2000), 380–384, equation (4)"
  - "J. Maynard, Primes in arithmetic progressions to large moduli I, Memoirs of the AMS 306 (2025), no. 1542, equation (1.2) of arXiv:2006.06572v2"
created: 2026-12-24T20:39:08Z
updated: 2026-12-24T20:39:08Z
---

# theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_proof

***

For [[theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_index|L15039]]
## A common multiplier

In the notation of the statement, for $S\ge2$ and $m,j\le S$
positive and prime to six we will obtain $K^q m/j$ as a
product of $h$ ratios with nonnegative integers $q,h$ satisfying

$$
q,h\ll_D(\ln S)^3,\qquad K\in W_u\cap W_{u-1}
$$

for one fixed $K$ prime to six and $u\ge2$. The product can
be rational and may be empty at this stage.

Put $\theta=751/1000$. For large primes $p$ any nonzero
class $b\bmod p$ has the form $rs\bmod p$ for integers
$1\le r,s\le p^\theta$ in any prescribed classes modulo $36$.
For each progression $U,V$ the sum of absolute unnormalized
Fourier coefficients modulo $p$ is $O(p\ln p)$ by the
geometric sum bound and the permutation of frequencies by
$36$. Expand the indicators at $(z,b/z)$ for $z\ne0$ in
the prime field. Each complete sum at a nonzero pair of
frequencies is bounded by $2\sqrt p$ by Weil's bound, or is
$-1$ when one frequency is zero. The count is therefore

$$
(p-1)|U||V|/p^2+O(\sqrt p(\ln p)^2)>0
$$

since $2\theta-1>1/2$.

Take $r\equiv1\bmod36$. For $p$ choose $s\equiv7\bmod36$,
$3rs\equiv-1\bmod p$, and put $w=(3rs+1)/(2p)$. For
$1/p$ choose $s\equiv11\bmod36$, $2rs\equiv1\bmod p$,
and put $w=(2rs-1)/(3p)$. These give respectively

$$
p=G(rs)rs/w,\qquad p^{-1}=G(pw)w/(rs).
$$

The first numerator for $w$ is two modulo four, the second
three modulo nine. Thus $r,s,w$ are prime to six. Both
arguments of $G$ exceed $D$ for large $p$, since $3rs+1\ge2p$
in the first case. We have $w\le2p^{2\theta-1}\le p^{51/100}$
for large $p$.

Allow as auxiliary factors the primes from five up to a fixed
threshold for both constructions, and their reciprocals.
Induct on $l$ prime to six to express both $l$ and $1/l$
with at most $C_0(\ln l)^3$ factors including auxiliaries.
The empty product works for one. Concatenate the expressions
for prime factors with multiplicity at composites. At a large
prime the three smaller expressions cost at most

$$
C_0(\ln p)^3(2\theta^3+(51/100)^3),
$$

leaving room for the extra ratio since the parenthesis is
less than one. Enlarge $C_0$ for the initial primes.

Choose a common denominator $b$ of the auxiliary factors
$f$, prime to six. By L15037, for all but $o(Y)$ integers
$t\le Y$ prime to six, all the finitely many integers
$bt,btf$ have representations at their maximum lengths and
one less. Indeed the number of failures for a fixed multiplier
$d=b$ or $bf$ is at most $o(dY)$. Choose a single large
$t$ and put $K=bt$. In the expressions for $m$ and $1/j$
replace each $f$ by a fixed representation of $Kf$. This
proves the common multiplier assertion.

## A sieve uniform in the progression

Let $n$ be large and prime to three. Write $L_2=\ln\ln n$,
$B=\lfloor\ln n\rfloor$ and $S=\lfloor\exp(A L_2^2)\rfloor$,
with $A$ sufficiently large depending only on $D$.
For each $R=1,K$ call an integer $x>B$ prime to three
exceptional if it admits no representation

$$
x=R y G(v)G(w),\qquad 0<4x-9Ry\le B
$$

with $v,w>D$ odd and $y$ positive odd and one modulo three.
In any progression of $T$ terms with positive step
$d\le2nS$ the count of exceptions is

$$
\ll_D T/(\ln n)^{12}+S^{1/10}.
$$

Indeed, for a class $r\bmod 27R$ with $3\nmid r$, take all
odd $5\le b\le B$ with $b\equiv4r-9R\bmod 27R$. For $x>B$
in this class $y=(4x-b)/(9R)$ is integral and has the required
parity and residue. For $P=(\ln n)^3<p\le z=(\ln n)^Z$,
$p$ prime and $b\mid3p+2$, the congruence $4x\equiv b\bmod p$
gives $p\mid Ry$ and the two-factor identity of L15037 applies
since $p>(D+1)B$.

For $p\nmid d$ there are $a_p$ forbidden residues of the
progression index, one per eligible offset dividing $3p+2$,
since $B<p$. Dropping the prime divisors of $d$ costs
$O(B\ln n/P)=o(1)$ in the sum

$$
\mu=\sum_{\substack{P<p\le z\\p\nmid d}}a_p/p
   =(\ln(Z/3)+o(1))\sum_b1/\varphi(b)+o(1).
$$

Each offset selects one reduced class modulo $b$. At
$P\le t\le z$ the sum of absolute errors in the prime counts
through $t$ from $\pi(t)/\varphi(b)$ is $O(t/(\ln t)^2)$
by Bombieri–Vinogradov since $B\le t^{1/3}$. Partial summation
costs $O(1/\ln P)$ and the reciprocal prime sum on $(P,z]$
is $\ln(Z/3)+o(1)$. The sum of $1/\varphi(b)$ is at least
$\sum_b 1/b=L_2/(54R)+O_R(1)$ and is $O(L_2)$ by writing
$b/\varphi(b)$ as the sum of $1/\varphi(l)$ over squarefree
$l\mid b$ and using the convergent product
$\prod_p(1+1/(p(p-1)))$. Choose $\ln(Z/3)>864K$ so
$12 L_2\le\mu\le c_1 L_2$ eventually.

Count terms avoiding the forbidden classes, dropping the
condition on $r$. Truncate inclusion-exclusion at even order
$H=2\lceil c_2 L_2\rceil$. For a subset $J$ of primes the
Chinese remainder theorem gives $T\prod_{p\in J}(a_p/p)$
hits with error at most $\prod_{p\in J}a_p$. Hence the
exception count for $r$ is at most

$$
T\left(e^{-\mu}+\sum_{h>H}\mu^h/h!\right)+O((1+Bz)^{H+1}).
$$

First take $c_2$ sufficiently large in terms of $c_1$ so the
tail is $O(e^{-12L_2})$ by $h!\ge(h/e)^h$. Then take $A$
large enough given $c_2,Z$ to bound the last term by
$O(S^{1/10})$. Sum over the fixed classes.

## One choice for the whole descent

For any $1\le\alpha\le n$ and integer $c$, among $1\le j\le S$
at most $O_D(S/(\ln n)^{12}+S^{3/5})$ values give an
exceptional $\lfloor\alpha j\rfloor+c$. Take an integer
$1\le q'\le Q=\lfloor\sqrt S\rfloor$ with
$|q'\alpha-d|\le 1/Q$ for some integer $d$ by Dirichlet
approximation. Here $1\le d\le 2nS$. For $j=j_0+q'v$ the
difference $\alpha j-dv$ varies monotonically by at most
$S/(q'Q)$. Split each class where the floor changes to get
$O(q'+S/Q)$ progressions in total of step $d$. Their lengths
sum to $S$, proving the bound.

Put $T=\log_a n$, $g=\log_a K-u>0$,
$\rho=(g+1/2)/(2(2+\log_a K))$ and for the desired length $k$
put $M=\lfloor(T-k)/(g+1/2)\rfloor$. Take $R_i=K$ for $i<M$
and one thereafter. Set $\alpha_i=n a^{-2i}K^{-\min(i,M)}$
and let $L$ be the first index with $\alpha_L<1$. Then
$M(2+\log_a K)\le T/2$, so $M<L\ll\ln n$ and
$0<2L+M\log_a K-T\le2$. Exclude all $j$ giving exceptions for
$R_i$ at $\lfloor\alpha_i j\rfloor+c$ for any $i<L$ and integer
$-B\le c\le0$. These $O_D((\ln n)^2)$ tests discard $o(S)$
choices. Take a survivor $j$ prime to six in $[S/2,S]$.

Start at $x_0=nj$ and take $x_{i+1}=y$ in the representation
above. Inductively $0\le E_i=\alpha_i j-x_i\le B$, since
$E_{i+1}=(4E_i+b_i)/(9R_i)$ with $0<b_i=4x_i-9R_ix_{i+1}\le B$.
At each $i<L$, $x_i\ge S/2-B>B$ is prime to three and equals
one of the tested shifts, so the step exists.

Finally $m=x_L$ is prime to six and at most $\alpha_L j<S$.
The identities express $n$ as $2L$ ratios times $K^M m/j$.
Use $q$ copies for $K^q m/j$ in length $h$, with
$q,h\ll_D L_2^6$. Varying the other copies yields all lengths

$$
k_*-s,\quad k_*=2L+h+(M-q)u,\quad 0\le s\le M-q.
$$

Take $C$ large enough that $T-k\ge C L_2^6$ ensures
$q\le M/8$ and $|h-uq|+g+1/2+2\le M/8$. The difference
$k_*-k-M/2$ is the sum of $2L+M\log_a K-T$,
$T-k-M(g+1/2)$ and $h-uq$. Hence $3M/8\le k_*-k\le5M/8$,
strictly within the available width.

No product can be an integer divisible by three. The interval
is nonempty eventually, giving the count and the assertion
about large primes. For each remaining prime other than three
apply the result to $2^e p$ with $e$ large.
