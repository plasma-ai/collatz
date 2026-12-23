---
name: theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof
desc: |
  Vary blocks on two coprime periods. Both geometric sums
  contain the same divisor. Two exchanged bits identify the
  block boundaries and force a factor in the reduced denominator.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), p. 47, Equidistribution Conjecture (4.2a) and (4.2b)."
created: 2026-12-23T07:20:02Z
updated: 2026-12-23T07:20:02Z
---

# theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof

[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|..]]

We prove the [claim](_index.md) with an explicit family.

## 1. Words and rotations

For a word $w$ of length $n$ and weight $k$ use $N(w)$ and
$D=2^n-3^k$ as in the statement. Concatenation gives
$$
 N(uv)=3^{|v|_1}N(u)+2^{|u|}N(v),\qquad
 2^{|u|}N(vu)=3^{|u|_1}N(uv)+D N(u). \tag{1}
$$
The first bit is $N(w)\bmod 2$. Removing it by the first
identity determines the remaining numerator from the weight.
Thus at fixed length and weight $N$ determines the word.

The shortcut map on rationals of odd denominator sends $z$
to $z/2$ for even numerator and $(3z+1)/2$ for odd numerator.
Since $D$ is odd, $N(w)/D$ has the first parity in $w$.
Taking $u$ of length one in (1) shows that a step sends
$N(uv)/D$ to $N(vu)/D$. Iteration gives the prescribed
parities and a return. A primitive word gives least period
$n$, since an earlier return would preserve the parity word
under a nontrivial rotation. Distinct rotation classes give
disjoint cycles. For $k>0$, $D$ is prime to six, so (1)
preserves the gcd with $D$ and the reduced denominator.

## 2. A common divisor

Fix coprime $b>a\ge3$. Take $m\ge3$, $1\le\ell<m$,
$X=3^\ell>Y=2^m$, and set
$$
 n=abm,\quad k=ab\ell,\quad F_j=X^j-Y^j,\quad
 D=-F_{ab},\qquad S_d=F_{ab}/F_d\quad(d=a,b).
$$
As $X,Y$ are coprime, $\gcd(F_i,F_j)=F_{\gcd(i,j)}$ for
positive $i,j$. Indeed $F_i-X^{i-j}F_j=Y^j F_{i-j}$ for
$i>j$, so the Euclidean algorithm on indices applies.
Consequently
$$
 M=\gcd(S_a,S_b)=\frac{F_{ab}}{\operatorname{lcm}(F_a,F_b)}
   =\frac{F_{ab}F_1}{F_aF_b}. \tag{2}
$$
In particular $M$ is a positive divisor of $|D|$ prime to six.

Take $U_0=10$ and $U_i=01$ for $1\le i<a$. Choose pairwise
distinct binary words $V_0,\ldots,V_{b-1}$ of length $m-2$
and weight $\ell-1$. Use the $ab$ blocks
$$
 B_j=U_{j\bmod a} V_{j\bmod b},\qquad
 w=B_0\cdots B_{ab-1}.
$$
They have common length $m$ and weight $\ell$. Write
$C_d(W)=\sum_{i=0}^{d-1}Y^i X^{d-1-i}N(W_i)$.
The sum for the full numerator has coefficient
$Y^j X^{ab-1-j}$ on each block numerator
$N(B_j)=3^{\ell-1}N(U_{j\bmod a})+4N(V_{j\bmod b})$.
Grouping the two parts separately gives
$$
 N(w)=3^{\ell-1}S_a C_a(U)+4S_b C_b(V). \tag{3}
$$
Indeed for $j=i+dt$ the extra factor after removing
$Y^i X^{d-1-i}$ sums over $t$ to
$\sum_{t=0}^{ab/d-1}Y^{dt}X^{ab-d-dt}=S_d$.
Thus $M\mid N(w)$.

## 3. The cut, the count and the reduced denominator

Compare the cyclic word with its left shift by $bm$ letters.
All the $V$ parts agree. The $U$ parts differ in both bits
exactly at blocks $j\equiv0,-b\bmod a$. Hence the differing
positions project modulo $m$ onto exactly $\{0,1\}$. A
rotation taking one constructed word to another must translate
this set to itself because it commutes with the comparison
shift. Since $m\ge3$, it shifts by a whole number of blocks.
That number must be a multiple of $a$ to preserve the $10$
parts. For a symmetry it must also be a multiple of $b$ by
distinctness of the $V$ parts. This proves primitivity.

Shifts by multiples of $a$ blocks induce all cyclic shifts
on the $b$ entries of $V$. Each tuple therefore has exactly
$b$ representatives in its rotation class. Put
$L=\binom{m-2}{\ell-1}$. When $L\ge b$, the number of classes
in this construction is exactly
$$
 \frac1b\prod_{j=0}^{b-1}(L-j). \tag{4}
$$
Select one representative per class. Section 1 gives distinct
numerators and cycles. All points are negative since $N>0$
at each rotation and $D<0$.

Write $q=|D|/\gcd(N(w),D)$. In fact
$$
 \frac{F_a}{F_1}\ \mid\ q\ \mid\ \frac{F_aF_b}{F_1}
   =\frac{|D|}{M}. \tag{5}
$$
The right divisibility follows from (2) and (3). For the left,
let $r$ be the representative of $-b\bmod a$ in $1,\ldots,a-1$.
Under the comparison shift the sole entry $N(U_0)=1$ among
the $a$ entries moves to index $r$, and all others equal two.
The absolute difference between the two rational points is
therefore
$$
 \frac{3^{\ell-1}S_a}{F_{ab}}
 (X^{a-1}-Y^r X^{a-1-r})
 =\frac{3^{\ell-1} X^{a-1-r} F_r}{F_a}.
$$
Its reduced denominator is $F_a/F_1$ because $\gcd(r,a)=1$
and $3\nmid F_a$. Both points have denominator $q$, so this
denominator of their difference divides $q$. In particular
$q>1$. Equation (2) identifies a gcd of two geometric sums.
It does not identify the full gcd of $N(w)$ and $D$.

## 4. Exponents and the two choices at one

Write $\theta=\log_2 3$ and
$H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$, extended continuously.
For fixed $a,b$ and $1/\theta<p<1$ let $\ell=pm+O(1)$ be
integral. Then $\rho=Y/X\to0$ exponentially. By (2), for
$A=(a-1)(b-1)$,
$$
 M=X^A\frac{\sum_{j=0}^{b-1}\rho^{aj}}
                  {\sum_{j=0}^{b-1}\rho^j},\qquad
 \log_2 M=\frac{A}{ab}\theta p\,n+O(1). \tag{6}
$$
The ratio $M/X^A$ lies strictly between $1-\rho$ and one.
Bound the denominator by the infinite series for the lower
bound and compare term by term for the upper bound.
Stirling's formula gives $L\asymp m^{-1/2}2^{mH_2(p)}$
since $(\ell-1)/(m-2)=p+O(1/m)$ and $H_2$ has bounded
derivative near $p$. Thus (4) has order
$$
 n^{-b/2}2^{n H_2(p)/a}
$$
with the parameters fixed. We choose $a,b,p$ so the exponent
in (6) is $\alpha$ and $H_2(p)/a>\max(0,1-\alpha)$.

The strictly concave function $H_2(p)+2\theta p$ is below
three at $1/\theta$ since $1/\theta>1/2$, and above three
at one since $3^2>2^3$. It crosses three just once between
these points and stays strictly above thereafter. Denote
the crossing by $p_0$ and put $\alpha_0=2\theta p_0/3$.

* For $\alpha_0<\alpha<1$ use $a=3$ and
  $p_\infty=3\alpha/(2\theta)\in(p_0,1)$.
  Then $H_2(p_\infty)/3>1-\alpha$.
* For $1\le\alpha<\theta$ choose $a\ge4$ so large that
  $(a-1)\theta/a>\alpha$. Then
  $p_\infty=a\alpha/((a-1)\theta)\in(1/\theta,1)$
  and $H_2(p_\infty)/a>0$. At $\alpha=1$ one can use
  $a=4$ and fix any $0<\eta<H_2(p_\infty)/4$ in advance.

In either case take $b>a$ sufficiently large and coprime to
$a$ and put $p=bp_\infty/(b-1)$. This gives the required
$\alpha$ exactly. By continuity $p<1$ and the strict entropy
inequality persists, including $H_2(p)/4>\eta$ when prescribed.
Fix $b$ before sending $m$ to infinity. Any exponent strictly
between $\max(0,1-\alpha)$ and $H_2(p)/a$ absorbs the loss
$n^{-b/2}$.

Take $\ell=\lfloor pm\rfloor$. At $\alpha=1$ this gives
$M<X^A\le2^n$. Taking $\ell=\lceil pm\rceil+1$ instead
gives $X^A\ge2^n3^A$ and $M>(1-\rho)X^A>2^n$ for large
$m$. No admissible modulus here equals $2^n$.

## 5. Integer checks

The following comparisons reproduce the stated bracket.
Use $2^{84}<3^{53}$ and $3^{41}<2^{65}$. For $d=10000$
compare
$$
 9^u d^d\quad\text{with}\quad 8^d u^u(d-u)^{d-u}.
$$
The left side is smaller at $u=6524$ and larger at $u=6525$.
Taking logarithms gives the sign of
$H_2(u/d)+2\theta u/d-3$. Thus
$$
 0.689<\frac{2\cdot84\cdot6524}{3\cdot53\cdot10000}
 <\alpha_0<
 \frac{2\cdot65\cdot6525}{3\cdot41\cdot10000}<0.690.
$$

As finite examples take $(a,b,m)=(4,17,24)$, so $n=1632$
and $A=48$. For $\ell=21,22$ we have $\rho<1/2$, and
$X^A/2<M<X^A$ by (6). Use
$19/12<\theta<8/5$ from $3^{12}>2^{19}$ and $3^5<2^8$.

* At $\ell=21$, $1595<\log_2 M<1613$ and $L=231$.
  Formula (4) gives at least $215^{17}/17>2^{114}$
  classes while $2^n/M<2^{37}$.
* At $\ell=22$, $\log_2 M>1671$ and $L=22$.
  Formula (4) gives at least $6^{17}/17>2^{29}$ classes.

To see the difference between $M$ and the full gcd, take
$(a,b,m,\ell)=(3,5,11,9)$. Now $X\equiv Y\equiv3\bmod5$.
Choose the five $V_i$ with a single zero at position $2i$
and ones elsewhere. A single zero at $j$ in nine bits gives
$$
 N(1^j 0\,1^{8-j})=3^8+2^j3^{8-j}-2^9
 \equiv (-1)^j-1\pmod5.
$$
Thus $C_b(V)\equiv0\bmod5$. By (2),
$S_a/M=F_b/F_1\equiv bX^{b-1}\equiv0\bmod5$ while
$S_b/M=F_a/F_1\equiv aX^{a-1}\not\equiv0\bmod5$.
Equation (3) gives $5\mid N(w)/M$. Also
$5\mid |D|/M=F_a(F_b/F_1)$, so $5M$ divides the full gcd.
Move just the zero in $V_0$ to position one. The words remain
distinct, but $C_b(V)$ changes by $-2X^{b-1}$ modulo five
and $5\nmid N(w)/M$. The reduced denominators therefore
differ at the prime five.

## 6. Why the sign matters

Suppose instead $D>0$, $k>0$ and $M\mid D$. By (1),
divisibility of $N$ by $M$ is invariant under rotation.
Let $J_i$ count ones before position $i$ and rotate after a
prefix minimizing $nJ_i-ki$. The discrepancy returns to zero
after $n$ bits, so all prefixes of the rotation have
$J'_i\ge ki/n$. Its numerator has at most $k$ summands, each
at a one and bounded by
$$
 2^i3^{k-1-J'_i}\le\frac{3^k}{3}
 \left(\frac{2^n}{3^k}\right)^{i/n}\le\frac{2^n}{3}.
$$
Each class has such a representative with positive numerator
at most $k2^n/3$. At fixed weight the numerator determines the
representative. There are at most $\lfloor k2^n/(3M)\rfloor$
possible multiples of $M$ and at most $n$ words per class.
This proves the positive side bound, including proper powers.
