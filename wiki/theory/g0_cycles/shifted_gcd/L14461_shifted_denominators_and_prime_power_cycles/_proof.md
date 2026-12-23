---
name: theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/_proof
desc: |
  Bound the first shifted integer at a maximum of the
  exponent discrepancy. Read its low digits from admissible
  prefixes. Bound prime power pairs by Pell indices.
tags: []
sources: []
created: 2026-12-23T04:50:06Z
updated: 2026-12-23T04:50:06Z
---

# theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/_proof

***

We prove [[theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/_index|L14461]]
using L2731 and L2732 for the cycle coordinates, L376 and
L2921 for the length cutoff, and L13889 and L14036 for the
separate prime power test.

## 1. Reduction to a minimum above one

Let $\alpha=\log_2 3$, $\lambda=E-K\alpha>0$ and
$F=(1-2^{-\lambda})^{-1}$. Use the notation of the card.
By L2731, $d$ is an odd positive integer prime to three and
$$
 x_i=2MU_i/d-1,\qquad
 2^{1+b_i}U_{i+1}=3U_i+d(2^{b_i}-1)/M,\qquad b_i=e_i-1
$$
with $U_i$ positive integers of gcd one. For $H=1$,
$G/(2q)=1/d\le1$. Suppose henceforth $H\ge2$ and $d\le2M-1$.

At a minimum $x_i\le1$, $U_i\le d/M<2$ forces $U_i=1$.
Thus $e_i>1$ by the recurrence and $e_i\ge H+1$.
Minimality implies $x_i\le1/(2^{H+1}-3)$, whereas
$x_i=2M/d-1\ge1/(2M-1)$. Equality forces
$x_{i+1}=x_i$ and $e_i=H+1$. The odd numerator and
denominator determine the exact next exponent, so the
word is constant. Conversely this constant word gives
$d=2M-1$.

Otherwise every $x_i>1$ and
$2^E=\prod_i(3+1/x_i)<4^K$. We may reduce to a least
period since repetition preserves $H,G,q,d$ and can only
increase $m$. Assume $m\le30$.

## 2. Two bounds on the first coordinate

By L2732 and $\sum_{j=0}^{29}\alpha^j<1750000$,
$$
 2^{K/1750000}<60F,\qquad F<1+1/(\lambda\ln2).
$$
We claim $K<70000000$. For $K<2^{300}$ Lemma PW in L376
gives $\lambda>1/(57K)$ since $q_{217}>10^{100}$.
Thus $60F<6000K$. At $70000000$ the left side is
$2^{40}>6000K$, and the ratio increases thereafter.

For $K\ge2^{300}$ and $E/K\ge8/5$ we have
$\lambda>K/100$ since $\alpha<317/200$. Otherwise set
$n=2K-E$, $c=2E-3K$. Then $0<c<n/2$ and
$\lambda\ln2=c\ln(4/3)-n\ln(9/8)$, so L2921 gives
$\lambda\ln2>2^{-18433}K^{-14/3}$.
In either case $\log_2(60F)<18440+5\log_2 K$,
less than $K/1750000$ at $2^{300}$ and thereafter.

Rotate at a maximum of $\sum_{i<j}e_i-jE/K$. Then
every prefix, also on cyclic extension, satisfies
$\sum_{i<j}b_i\le j(E/K-1)$. By the run bound of L2732,
the first $L$ unit exponents satisfy $L\ge H$ and
$$
 U_0=2^L c,\qquad c\text{ positive odd},\qquad
 (M/d)U_0<mF/2,\qquad U_0<30F.
$$
If $\lambda\ge1/256$, then $U_0<30+45\cdot256<2^{14}$.
For the other case use
$$
 P=85137581,\qquad Q=53715833,\qquad
 0<Q\alpha-P<501/10^{11}.
$$
The positive integer $QE-PK=Q\lambda+K(Q\alpha-P)$ gives
$\lambda>1/83000000$. Hence $U_0<30+45\cdot83000000<2^{32}$.
In this case $E/K<317/200+1/256<1.59$.
The two lists therefore use
$$
 (B,s)=(14,100),\quad(32,59),\qquad
 0<U_0<2^B,\quad 100\sum_{i<j} b_i\le sj.
$$

## 3. Exact enumeration

Only $2\le H<B$ can occur since $2^H\mid U_0$.
For $H\le10$ recover $U_0/d$ modulo $2^B$ by substitution
backwards. After $j$ letters and total exponent $A$, write
$U_0/d=C+3W U_j/d$, where initially $C=0,W=1/3$.
For the next $b$ the updates are
$$
 C'=C-W(2^b-1)/M,\qquad W'=W2^{1+b}/3.
$$
Use residues throughout. Try multiples of $H$ beginning
at zero subject to $100(A-j+b)\le s(j+1)$.
When $A+b+1\ge B$, $C'$ gives the required residue
since $v_2(W)=A$. For $b\ge B-A$ the residue is constant,
so only the first such multiple need be tried, and it
satisfies the inequality whenever a larger one does.
Otherwise extend the prefix. Each residue times each
odd $1\le d<2M$ prime to three gives at most one start
in $(0,2^B)$.

For $H>10$ enumerate $U_0=2^Lc<2^B$ directly.
Besides $L\ge H$, require $100H\le s(L+1)$ from
the first large exponent. At that step
$U_L=3^Lc$, and
$$
 2^{b_L}(2MU_{L+1}-d)=M3^{L+1}c-d.
$$
Hence $d\equiv-3^{L+1}c\bmod 2^H$. The positive
representative and its translate by $2^H$ exhaust the
range after filtering as before.

From any candidate repeat this block calculation with
$L=v_2(U)$ and $c=U/2^L$. The right side must be
positive and its valuation is exactly $b_L$ since the
parenthesis on the left is odd. Reject if $H\nmid b_L$.
Otherwise division determines the next integer coordinate,
as $M\mid2^{b_L}-1$. Check for a first return after
each of at most thirty blocks. The chosen initial site
follows a large exponent, since the last unit exponent
would contradict maximal discrepancy.

The [calculation](evidence/_index.md) tests $8994$
candidates at fourteen bits and $247095$ at thirty-two.
The latter list has no returns. The first gives only
$$
 (H,d,U_0,w)=(2,5,4,(1,1,3)),\quad
 (3,13,16,(1,1,1,1,4)).
$$
Each word has one large exponent, with $b=H$.
The closing coordinates $4,6,9$ and $16,24,36,54,81$
respectively have gcd one, proving the stated equalities.

For the consumer of L2744 let $\delta\ge2$,
$M'=2^\delta-1$, and $1<q\le M'$ coprime to $6M'$.
Then $q<M'$. Its positive integer rows
$2^{1+\delta k_i}V_{i+1}=3V_i+q(2^{\delta k_i}-1)/M'$
with $\gcd(V_i,q)=1$ give reduced numerators
$n_i=2M'V_i-q$ and $x_i=n_i/q>1$.
Substitution gives the cycle with $e_i=1+\delta k_i$
and $G\ge2M'>2q$, impossible with at most thirty
positive $k_i$. This argument allows $\delta<H$.

## 4. Integer cycles of prime powers

Now take a least period with odd exponents and odd
integer sites $y_i>1$ that are all prime powers.
Every $y_i\equiv2\bmod3$ by the incoming equation,
so each is an odd power of a prime. Consecutive sites
have different primes $p,p'$ by $3y_i+1=2^{e_i}y_{i+1}$.

Each unordered pair $\{p,p'\}$ occurs at most once.
Indeed the squarefree part of $3y_i(3y_i+1)$ is
$D'=6pp'$. The argument in L14036 under
“Two new primes at each index above one” shows that
at any normalized index above one there is a prime
outside $D'$ dividing $3y_i(3y_i+1)$, which is impossible
here. At index one there is at most one row for each
$D'$ by the uniqueness of the normalized unit in that
proof and distinctness of the sites.

Let $r$ count distinct primes congruent to $11$ modulo
$12$ dividing the product of the sites. If $e_i=1$ then $y_i\equiv3\bmod4$, so its
prime is $11$ modulo $12$. At most $(E-K)/2$ indices have
$e_i>1$. Thus at least $2K-E$ ordered positions have
$e_i=e_{i+1}=1$, giving
$$
 (2-\alpha)K-\lambda\le\binom r2.
$$

The descent checks in L13889 give $y_i\ge2^{39}$
as explained in L14036 under “The floor of 17”.
For $e_i\ge3$ we have $y_{i+1}/y_i<19/50$.
Some exponent is one since otherwise every edge decreases.
Charge each reciprocal to the next index of exponent one,
including that index itself. The charge is bounded by
the geometric factor $50/31$. For a fixed prime at
exponent-one sites the distinct odd powers have ratio
at least $11^2$, so their reciprocal sum is at most
$(121/120)2^{-39}$. By the product formula,
$$
 \lambda<\frac1{3\ln2}\sum_i\frac1{y_i}
 \le\frac{50\cdot121}{31\cdot120\cdot3\ln2}r2^{-39}
 <\frac45 r2^{-39}.
$$
If $r\le7800$, the pair inequality gives $K<74000000$
using $\alpha<317/200$. Substitution gives
$0<QE-PK<1$ with the same $P,Q$ as before.
This contradiction proves the prime count.
