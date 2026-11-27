---
name: theory/g0_cycles/nonlinear_supported_generation/L9083_literal_joint_factorization/_proof
desc: "Proof and precise limitations of L9083."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9083_literal_joint_factorization/_proof

***

Put $\rho(t)=(t+1)/t$. Multiplication and clearing denominators give

$$
\rho(a)\rho(b)=p/q
\quad\Longleftrightarrow\quad
(\delta a-q)(\delta b-q)=pq,\qquad \delta=p-q.
$$
Each factor on the right is positive: each individual ratio is smaller
than their product, hence $a,b>q/\delta$. Conversely, a positive divisor
$d\mid pq$ with $d\equiv-q\pmod\delta$ supplies the displayed formulas.
The other congruence is automatic because $\gcd(q,\delta)=1$ and
$pq\equiv q^2\pmod\delta$. Every proposed factor still owes literal
support and, for a dynamical row, eligibility.

For an integer-neighbor parent $p=c+1,q=c$, this specializes to
$(a-c)(b-c)=c(c+1)$. If $c=xy,c+1=zw$ and the chosen divisor is $xz$,
then $a=x(y+z),a+1=z(x+w),b=y(x+w),b+1=w(y+z)$. The new sums
$x+w,y+z$ need not be supported. Also one eligible parent cannot split
into two eligible children: its multiplier valuation is $1$ or $-1$,
whereas the sum of two such valuations is even.

Fix the support of the actual positive path $595,893,335$ first:

$$
S=\{2,3,5,7,17,19,47,67\}.
$$

The factorizations $595=5\cdot7\cdot17$, $893=19\cdot47$ and
$335=5\cdot67$ give that support. Direct unit equations are

$$
3\cdot595+1=2\cdot893,\quad3\cdot893+1=8\cdot335,
$$

$$
3\cdot833+1=4\cdot625,\quad3\cdot625+1=4\cdot469.
$$

Here $833=7^2\cdot17$, $625=5^4$ and $469=7\cdot67$. Thus every
entry of all four neighbor pairs is supported, and

$$
\rho(1785)\rho(2679)=\rho(2499)\rho(1875)=1072/1071.
$$

At the prime order displayed above the two source valuation vectors are
$(1,-1,-1,-1,-1,1,1,0)$ and $(3,-1,1,0,0,-1,-1,1)$.
The target vectors are $(2,-1,4,-2,-1,0,0,0)$ and
$(2,-1,-4,1,0,0,0,1)$. Modulo two, either target has different
7- and 17-coordinates, while every vector in the source span has those
coordinates equal. Both classes escape. Over the rationals the first target
is independent of the two sources: each source has equal 7- and
17-coordinates, whereas that target does not.
The product identity supplies the only further relation, so rank is three.
The maximum of these paths drops from 893 to 833, but $469$ next maps to
$11$, an unpaid prime. A smaller local maximum is not cyclic descent.

For the second witness, fix the support
$\{2,3,5,7,11,13,17\}$ of $7,11,17,13,5,1,1$, whose exponents are
$(1,1,2,3,4,2)$. Then

$$
\frac{\rho(39)^2\rho(51)}{\rho(15)}
=\frac{2000}{1989}=\rho(195)\rho(2499).
$$

The hyperbola divisors are 156 and 25500, with $\delta=11$.
Equivalently $\rho(39)^2\rho(51)=\rho(15)\rho(195)\rho(2499)$
is a positive three-factor identity. The new rows are $65\to49$ and
$833\to625$, both of exponent two. Both classes escape the six source
classes: the parity character $v_2+v_7+v_{13}+v_{17}$ vanishes on all
six source ratios and equals one on each new ratio. Exact elimination in
the evidence gives scalar ranks six and seven.
There is no integer-neighbor parent because $1989/11$ is not an integer.
The next states 37 and $469=7\cdot67$ introduce unpaid primes.

All arithmetic, support, ranks and class nonmembership are replayed by the
shared evidence. These are counterexamples to a universal quadratic-span
obstruction for nonlinear factorization, not a supplier from a nontrivial
positive periodic source.
