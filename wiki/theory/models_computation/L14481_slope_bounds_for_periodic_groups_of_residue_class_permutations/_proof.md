---
name: theory/models_computation/L14481_slope_bounds_for_periodic_groups_of_residue_class_permutations/_proof
desc: |
  Color suffix minima by residues of the site and slope
  valuations. For mixed signs, find dates controlling both
  sides by deleting disjoint intervals of nonpositive gain.
  Two such dates in one class give an affine overlap.
tags: []
sources: []
created: 2026-12-23T04:46:35Z
updated: 2026-12-23T04:46:35Z
---

# theory/models_computation/L14481_slope_bounds_for_periodic_groups_of_residue_class_permutations/_proof

***

We prove the [statement](_index.md) by integer arithmetic.
Adjoin the identity to the alphabet if necessary.

## 1. Slopes and repetition

If a permutation $f$ is affine on every class modulo $m$,
then
$$
 f(x+mk)=f(x)+ma k,\qquad ma\in\mathbb Z\setminus\{0\},
$$
where $a=f'(x)$ is independent of refinement, by comparing
differences at a common multiple. A composition of two
such maps of moduli $m_1,m_2$ is affine modulo $m_1m_2$
with the product slope along the path. Both $ma$ and
$m/a$ are integers for a generator, using its inverse at
$f(x)$ for the latter. Hence all word slopes are supported
on $P$.

For a path $x_0,\ldots,x_n$ under successive letters,
write $a_i$ for the slope of the first $i$ letters at
$x_0$, with $a_0=1$. If $L$ is a positive integer and
$m\mid La_i$ for $0\le i<n$, then every start $x_0+Lk$
follows the same branches and reaches $x_i+La_i k$ at
step $i$, by induction. Divisibility here includes
integrality.

Suppose a word acts on $r+A\mathbb Z$ by
$r+Ak\mapsto r+C+Fk$, where $A>0$ and $|F|\ne A$.
Overlap says $d=\gcd(A,F)$ divides $C$. Put
$\alpha=A/d,\ \beta=F/d,\ \gamma=C/d$.
To stay on the branch the next index must be
$(\beta k+\gamma)/\alpha$. For any $l\ge1$, all
indices congruent to a fixed residue modulo $\alpha^l$
can make $l$ successive integral index updates.
Indeed, given a working residue $b$ for $l-1$ updates,
solve $\beta k+\gamma\equiv\alpha b\bmod\alpha^l$,
using coprimality and starting with the empty condition.
The $l$-th power of the word therefore has slope
$(F/A)^l$ on a full class. It cannot be the identity.

## 2. A common modulus from finite slopes

If the slopes form a finite set, take $L$ to be $m$
times a common denominator. Section 1 shows that all
words are affine modulo $L$. There are only finitely
many lists
$$
 \big((g(r)\bmod L,\ g'(r))\big)_{0\le r<L}.
$$
If $g,h$ have the same list, then $hg^{-1}$ has slope
one everywhere and preserves each class modulo $L$.
Such elements form a subgroup $K$ of finite index,
since one list lies within one right coset. On each
class they translate by a multiple of $L$. Recording
these multiples embeds $K$ in $\mathbb Z^L$, so $K$ is
free abelian of finite rank. Indeed, projecting a subgroup
onto the first coordinate splits off a generator of its
image when nonzero, and induction treats the kernel.
Periodicity forces $K$ trivial. Preservation of the
nonnegative integers also forces this, since every nonzero
translation on a class takes a nonnegative point to a
negative one in one of the two directions.

## 3. A common signed estimate

Round $B$ up to a nonnegative integer. Put $d=|P|$,
$H=dB$, $b_p(a)=\epsilon_p v_p(a)$ and
$\Phi(a)=\sum_p b_p(a)$. The signed condition implies
$$
 \Phi(a)\ge0\ \Longrightarrow\ b_p(a)\ge-H
 \quad(p\in P),\qquad
 \sum_p |v_p(a)|\le|\Phi(a)|+2dH.
 \tag{1}
$$
For the first implication, if all $b_p\le B$ subtract
the other $d-1$ coordinates from the sum. The other case
holds directly. Negating all coordinates handles a
nonpositive sum, proving the second estimate as well.

Write $s_i=\Phi(a_i)$. On any subpath from $i$ to $j$
the corresponding sum is $s_j-s_i$. Set $J\ge1$ to an
integer bounding the absolute one-letter sums.

## 4. When the smaller term is bounded

Use all signs positive and $B=\lceil\log_2 D\rceil$,
taking $D\ge1$. A bounded denominator bounds every
valuation below by $-B$, and a bounded numerator bounds
every valuation above by $B$. Put
$$
 L=m\prod_{p\in P}p^H,\qquad C=L(H+1)^d.
$$
Suppose $s_n>JC$. Take the last minimum of $s_i$ on
$[0,n]$, then the last minimum on the remaining strict
suffix, continuing through $n$. The recorded values
strictly increase by at most $J$ per step, since the
immediately following date belongs to the next suffix.
There are more than $C$ dates, as the first value is
nonpositive.

Color each recorded $i$ by $x_i\bmod L$ and all
$v_p(a_i)\bmod(H+1)$. Take two equal colors $i<j$.
For $i\le k\le j$, (1) gives
$v_p(a_k/a_i)\ge-H$, so the subword acts affinely on
$x_i+L\mathbb Z$. At $j$ these valuation differences
are multiples of $H+1$, hence nonnegative. At least one
is positive since $s_j>s_i$. The slope is therefore an
integer of absolute value at least two. Since
$x_j\equiv x_i\bmod L$, the image is properly inside
the initial class.

Without such a word, inversion gives $|s_n|\le JC$
for every path. By (1) and finite prime support there
are finitely many slopes, so §2 applies. A proper
self-inclusion has infinite order by §1.

## 5. Finding an overlap with mixed signs

Suppose no overlap witness exists. Let $D(n)$ be the
maximum $s_n$ over words and sites. It exists by the
finite alphabet and finite piece lists. By inversion it
also bounds $|s_n|$. We show that any bound
$$
 D(n)\le \lambda n+C\quad(n\ge0),\qquad
 \lambda>0,\quad C\ge0,
 \tag{2}
$$
can be replaced by one with coefficient $7\lambda/8$
and a new finite constant. Initially take $(\lambda,C)=(J,0)$.

Choose an integer $R\ge1$ with $C/R\le\lambda/8$ and put
$$
 U=H+JR,\qquad L=m\prod_{p\in P}p^U.
$$
On a path of length $n$, call a date $i$ good if
$s_k>s_i$ whenever $k\ge i+R$ and $s_k<s_i$ whenever
$k\le i-R$, restricting both tests to the path.

There are at most $LR$ good dates. Otherwise there are
good $i<j$ with $x_i\equiv x_j\bmod L$ and $j-i\ge R$,
so $s_j>s_i$. Write $c_k=a_k/a_i$ for $i\le k\le j$.
For positive signs, $v_p(c_k)\ge-U$ by the forward test
at $i$ and (1) for $k-i\ge R$.
For $k-i<R$ we have $|\Phi(c_k)|\le JR$. Thus each
signed coordinate is at least $-JR-H$,
since either all are at least $-B$ or the other $d-1$
are at most $B$. For negative signs the backward test
at $j$ applied to $a_j/a_k$ gives
$v_p(c_k)-v_p(c_j)\ge-U$ by exactly the same estimate.

Now choose a modulus $A$ by increasing the exponent in
$L$ at each negative sign by $\max(0,-v_p(c_j))$.
Then $m\mid A c_k$ for every $i\le k\le j$, so the
word from $i$ to $j$ maps the class $x_i+A\mathbb Z$
onto $x_j+A c_j\mathbb Z$. At each prime the smaller
exponent in $A$ and $|A c_j|$ is at most its exponent
in $L$. Thus their gcd divides $L$ and the classes
intersect. But $\Phi(c_j)>0$ implies $|c_j|\ne1$,
a contradiction.

## 6. Deleting intervals

Take $n\ge2LR$. Among the $n+1$ dates at least $n/4$
fail one fixed direction of the two tests.

For forward failures choose the first failing $i$ and
a witness $k\ge i+R$ with $s_k\le s_i$. Delete the steps
from $i$ to $k$, covering the dates in $[i,k)$, and
continue from $k$. For backward failures choose the last
failing $k$ and a witness $i\le k-R$ with $s_i\ge s_k$,
cover $(i,k]$ and continue left from $i$. In either case
the disjoint step intervals each have nonpositive gain,
and their lengths total at least $n/4$. At most $n/R+1$
remaining intervals contribute, each bounded by (2).
Consequently
$$
 s_n\le 3\lambda n/4+C(n/R+1)\le 7\lambda n/8+C .
$$
Increasing the constant for the finitely many smaller
$n$ proves the improvement. Iteration yields $D(n)=o(n)$.
By (1), the sum of absolute valuations is also $o(n)$
uniformly for all lengths up to $n$. Taking $U_n$ to
be its maximum, §1 gives the common modulus
$m\prod_{p\in P}p^{U_n}$.

Finally, for slopes supported at two primes with
$|a|\le C_0$ everywhere, inversion gives
$|a|\ge1/C_0$. The two valuations cannot both exceed
$\lceil\log_2 C_0\rceil$ or both fall below its negative.
This is the signed hypothesis with opposite signs.
An overlap would violate the slope bound by §1.
