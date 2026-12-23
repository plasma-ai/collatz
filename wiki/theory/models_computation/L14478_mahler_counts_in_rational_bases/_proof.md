---
name: theory/models_computation/L14478_mahler_counts_in_rational_bases/_proof
desc: |
  Separate block sums at primes dividing the numerator and denominator.
  Apply a sixth moment bound on the binary cube or a weighted word count
  for bases approaching one.
tags: []
sources: []
created: 2026-12-23T04:44:37Z
updated: 2026-12-23T04:44:37Z
---

# theory/models_computation/L14478_mahler_counts_in_rational_bases/_proof

[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_index|..]]

The only Diophantine input to the [claim](_index.md) is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
We give the forms since both integers in the base can be composite.

## 1. Coding the floors

Put $\beta=p/q$ and $\alpha=\log_q p$. Let $g_i=\lfloor\xi\beta^i\rfloor$
and $y_i=q\{\xi\beta^i\}$. Wherever $y_i,y_{i+1}\in[0,1)$,
$$
 d_i=qg_{i+1}-pg_i=\lfloor\beta y_i\rfloor\in\{0,1\},
 \qquad y_{i+1}=\beta y_i-d_i .
$$
Thus $g_i$ determines the digit by reduction modulo $q$.
If two infinite survivors have the same floor they have identical
integer parts forever. Their distance times $\beta^i$ stays below
$1/q$, so they coincide.

Let $W_u$ be all length $u$ digit strings from $y_0\in[0,1)$ under
the fractional part map above. Then $|W_u|\ll_\beta\beta^u$.
Indeed each digit cylinder maps after $u$ steps onto an interval
$[0,b)$, by splitting each image at $1/\beta$. The sum of the
image lengths is $\beta^u$ since the common slope is $\beta^u$.
The number of new cylinders at the next step is at most
$\beta^{u+1}$ since only images longer than $1/\beta$ split.
Sum this geometric bound.

For a block $w$ starting at $s$ put
$$
 C(w)=\sum_{i=0}^{u-1}p^{u-1-i}q^i w_i,\qquad
 \phi_s(x)=-\frac{D_s x}{q^{N-s}}\pmod1,\qquad
 D_s p^{s+u}\equiv1\pmod{q^{N-s}}.
$$
Here $0\le C(w)\le(p^u-q^u)/(p-q)<p^u$. Iterating the floor
recursion through step $N$ and dividing modulo $q^N$ by $p^N$
expresses $g_0/q^N$ modulo one as the sum of $\phi_s(C(w))$
over the blocks, using the corresponding length for each.
Already at $N=h$, a word fixes the floor modulo $q^h$.
The interval meets at most two floors in each such class,
so the word count gives $O_\beta(\beta^h)=O_\beta(X^\theta)$
before any further separation.

## 2. Separation

Let $h$ tend to infinity and $N=O(h)$. Consider a fixed number
$b\ge1$ of starts $s_j$ in increasing order, each of length
$u\gg h$, with $s_1\ge u$, $s_{j+1}-s_j\ge2u$ and $N-s_b\ge2u$.
Set $M=q^{N-h}$. Suppose for fixed $\eta>0$ that
$$
 p^{ub}\le M q^{-\eta h}.
$$
For integers $|x_j|\ll p^u$ the relation
$\|\sum_j\phi_{s_j}(x_j)\|\ll 1/M$ forces every $x_j=0$
for all large $h$. Here the norm is distance to an integer.

Discard zero entries, retaining all the hypotheses. Assume a
nonempty counterexample along an infinite sequence and fix its
remaining size $b$ on a subsequence. Set
$$
 P=q^N,\quad D=p^{s_b+u},\quad R_j=q^{s_j},
 \quad K_j=p^{s_b-s_j}.
$$
Take $z$ the least absolute residue of $\sum_j R_jD_{s_j}x_j$
modulo $P$, so $|z|\ll P/M$. Then
$$
 X_0=Dz,\quad X_j=K_jR_jx_j,\qquad
 Y=X_0-\sum_{j=1}^b X_j\equiv0\pmod P .
$$
At infinity and every prime dividing $p$ take the coordinate forms.
At each prime dividing $q$ replace $X_0$ by $Y$. These fixed bases
of forms have determinant one. The absolute product is at most
$$
 \frac{D|z|\prod_j K_j R_j |x_j|}
      {(D\prod_j K_j)(P\prod_j R_j)}
 \ll q^{-\eta h}.
$$
The vector is nonzero with maximum coordinate at most $q^{O(h)}$.
The theorem therefore gives a fixed nontrivial integral relation
$\sum_{j=0}^b a_j X_j=0$ along a further subsequence. This also
covers a vanishing form.

If some $a_j$ with $j>0$ is nonzero, take the largest such $j$.
Divide by $K_j$ and reduce modulo $p^{2u}$. Earlier $K_i/K_j$
and $D/K_j$ are multiples of this modulus. Since $R_j$ is a unit,
$p^{2u}\mid a_jx_j$, impossible by size. Otherwise $z=0$.
Divide the congruence for $Y$ by $R_1$ and reduce modulo $q^{2u}$.
This gives $q^{2u}\mid x_1$, impossible since $p<q^2$.
The constants are ineffective and independent of the translate.

## 3. From equal sums to a count

Fix $2\le m<p$. Let $E_u$ count ordered solutions in $W_u$ to
$$
 C(w_1)+\cdots+C(w_m)=C(w_{m+1})+\cdots+C(w_{2m}).
$$
If $E_u\ll B^u$ we claim the floor bound with exponent
$\log_q B/(2m-\alpha)+\epsilon$ at
$$
 h=\max(1,\lceil\log_q X\rceil),\qquad
 N=\left\lceil\frac{2m h}{2m-\alpha}\right\rceil.
$$
Possible floors in the translated interval lie in at most
$q^h+1$ consecutive integers. Cover them by two intervals of
$q^h$ consecutive integers and work with one. A word of length
$N$ fixes the residue of the floor modulo $q^N$, hence at most
one floor here.

Fix a large integer $b$ and put $u=\lfloor N/(2mb+2)\rfloor$.
After an initial buffer of length $u$, take $2mb$ blocks of
length $u$, leaving at least $u$ final digits. Fix both buffers
in at most $2^{2u+O_{m,b}(1)}$ ways. Assign the blocks cyclically
to $2m$ groups of $b$ blocks and allow each block independently
to take any word in $W_u$. Within a group the spacing conditions
of Section 2 hold and
$$
 N-h-\alpha ub\ge \alpha(N/(2m)-ub)\ge \alpha u/m .
$$
In particular the separation margin holds for each fixed $b$.

For each group let $n(a)$ count tuples with sum of phases
$\Phi$ in bucket $a=\lfloor M\{\Phi\}\rfloor$ modulo $M$.
The sum of the bucket indices lies in at most $2m+2$ residues,
since the floor interval gives an arc of length $1/M$ and each
rounding costs less than $1/M$. Write $F_i(t)$ for the sum of
$n_i(a)\exp(2\pi iat/M)$ in group $i$. Orthogonality and Hölder
bound the tuple count for each residue by
$$
 \prod_{i=1}^{2m}\left(M^{-1}\sum_{t\bmod M}|F_i(t)|^{2m}
                         \right)^{1/(2m)} .
$$
Each moment counts equal sums of $m$ buckets on either side.
Undoing rounding puts the phase difference within $m/M$ of an
integer. The differences $x_j$ of the two sums of block values
have $|x_j|\le m p^u$, so Section 2 forces equality separately
in every block. Each moment is therefore at most $E_u^b$.

Including the buffers gives $\ll_{m,b,p,q}2^{2u}B^{ub}$.
Since $ub\le N/(2m)$, choosing $b$ sufficiently large for the
prescribed $\epsilon$ proves the assertion. This choice precedes
the use of the Subspace Theorem. For bounded $h$ the trivial
floor count suffices.

## 4. The sixth moment

In any equality defining $E_u$, reduction modulo $p$ forces equal
last digit sums since the difference has size at most $m<p$ and
$q$ is a unit. Cancel and divide by $p$, then repeat. Thus the
sums agree coordinatewise.

For $m=3$ the number of these equalities in any binary set $A$
is at most $|A|^\kappa$, where $\kappa=\log_2 20$. Here is a
proof. Induct from length zero and split by the last bit into
slices of sizes $a,b$. Empty slices are immediate. For last sum
$j$, orthogonality on the torus of the remaining coordinates
gives $\binom3j^2$ times the integral of
$|F_0|^{6-2j}|F_1|^{2j}$, with $F_i$ the Fourier sums of the
two slices. Hölder and induction bound the total by
$a^\kappa f(x)$, where
$$
 x=(b/a)^{\kappa/3},\qquad f(x)=1+9x+9x^2+x^3.
$$
By symmetry take $0<x\le1$. Put $r=3/\kappa$ and $y=\ln x$.
The derivative in $y$ of $\ln(f(x)/(1+x^r)^\kappa)$ has the
sign of $g(y)-ry$, where
$$
 g(y)=\ln\frac{x f'(x)}{3f(x)-xf'(x)} .
$$
Indeed the two terms of the derivative compare
$xf'(x)/(3f(x))$ with $x^r/(1+x^r)$. For $s=x+x^{-1}$,
$$
 g'(y)=1-\frac{12s+16}{3s^2+24s+40}.
$$
The fraction decreases in $s\ge2$ since the numerator of its
derivative at $s=2+t$ is $-240-240t-36t^2$. Thus $g'$ decreases
from $1$ to $3/5$ as $y$ runs from $-\infty$ to zero.
Since $3/5<r<1$, $g(0)=0$ and $g(y)=y+O(1)$ near $-\infty$,
$g(y)-ry$ changes sign once from negative to positive before
zero. The ratio has value one at both ends, so is at most one
throughout. This proves the induction.

Now $p\ge4$, so $m=3$ is available. Take $B=\beta^\kappa$
by Section 1. The largest $\alpha$ occurs at $5/3$, since for
real $q\ge3$ the function $\ln(2-1/q)/\ln q$ decreases.
Indeed $(2q-1)\ln(2-1/q)>\ln q$ by $\ln(5/3)>1/2$
and $\ln q\le q-1$. Finally $\log_3 5<3/2$ and
$\log_2 20<9/2$, proving the strict saving.

## 5. Bases near one

Let $K$ be the largest integer $j\ge0$ with
$(\beta-1)\beta^j<1$. Each one leaves the new fractional
coordinate below $\beta-1$, forcing the next $K$ digits to be
zero if available. Given $m$ words on one side, a coordinate
with $j$ ones on that side has at most $\binom mj\le m^j$
choices on the other. Thus $E_u$ is at most the $m$th power
of the sum of $m^{\#\text{ ones}}$ over all words with this
spacing. For $u>K$ this sum obeys
$Z_u=Z_{u-1}+mZ_{u-K-1}$, by splitting on the first digit.
Induction gives $Z_u\ll\rho^u$ for $\rho^K(\rho-1)=m$.
Use $B=\rho^m$ in Section 3.

As $\beta\downarrow1$ put $H=\ln(1/(\beta-1))$ and
$m=\lfloor H\rfloor$, eventually in range since $H\le\ln q$.
We have $K\ln\beta=H+O(\ln\beta)$. For any fixed $\delta>0$,
$(\beta^{1+\delta})^K(\beta^{1+\delta}-1)\gg e^{\delta H}>m$
eventually, whereas $\beta^K(\beta-1)<1$. Hence
$\ln\rho/\ln\beta\to1$ and $m/(2m-\alpha)\to1/2$.
This limit concerns the displayed exponents with the base
fixed first in each count.
