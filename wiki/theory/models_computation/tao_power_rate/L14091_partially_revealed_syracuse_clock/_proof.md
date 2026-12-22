---
name: theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_proof
desc: |
  Condition on the visible binary digits, then average the
  translated gap measures over the input. Use the lengths
  of real sections to control the diagonal terms.
tags: []
sources: []
created: 2026-12-17T23:59:12Z
updated: 2026-12-17T23:59:12Z
---

# theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_proof

[[theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_index|notation of the statement]].
Write $\|\cdot\|_1$ for the sum of absolute masses and $P_q$
for averaging within each residue modulo $3^q$ in a finer
ternary space. A uniform lift adds independent uniform higher
digits.

## 1. The clock and the visible bits

Use the shortcut $T$, halving an even input and taking
$(3x+1)/2$ on an odd input. After the initial odd bit,
the bits of the shortcut path are independent fair bits
and are independent of $J=x\bmod 3^b$. Indeed each finite
parity list specifies one class modulo the corresponding
power of two. At each lift the two choices change the next
site by a power of three, so give opposite parities. Apply the Chinese remainder theorem.
Consequently $X$ specifies just $J$ and the bits at dates
$1,\ldots,A$. The natural densities with unbounded durations
follow by truncation since the probability of fewer than $t$
ones in a fair list tends to zero as its length grows.

Use independent gaps of law $\Pr(g_j=l)=2^{-l}$ for $l\ge1$,
and put
$$
 H_i=\sum_{j=1}^i g_j,\qquad
 Z_n=\sum_{i=1}^n 3^{i-1}2^{-H_i}.
$$
The total $D$ has law $H_t$. The ternary output after $t$
returns is $Z_t+3^t2^{-D}J$ with the gaps read in reverse
order, by the affine formula. The binary output is uniform
on the odd classes independently of these data, since the
bits following the last return are fresh. Thus the marginal
$W$ of $Y$ has uniform odd binary part and ternary part given
by $Z_t$ through $t$ digits, projected or lifted to $b$.

Let $K$ count ones among the $A$ visible bits. If $K\ge t$
then $D\le A$. Otherwise set $k=K$, $n=t-k$. Given the row,
$D=A+h$ with $h$ a fresh $H_n$, and the binary output is again
independent uniform on odd classes. The ternary output is
$$
        Z_n+3^{n-1}2^{-h}z\pmod{3^b},\qquad
 z=2Z_k^{\rm old}-1+3^k2^{-A}(3J+1).                            \tag{3}
$$
Here $Z_k^{\rm old}$ uses as partial sums the positions of
ones in the reversed $A$ bits, indexed from one. Indeed
$z=2T^{A+1}x-1$ modulo $3^b$. If the next odd site after
date $A$ is at $A+e$, it equals $2^{-e}(z+1)$ modulo $3^b$.
Following it through the remaining $n-1$ gaps gives (3) with
the fresh gaps, including $e$, read in reverse order.

## 2. Detaching the clock at low precision

Use [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1 of (a)]].
By (E2), for $1\le m\le n$ and $m\le q\le n+C\sqrt n$ the
joint law of $(H_n,Z_n\bmod 3^q)$ is within $O_{C,L}(m^{-L})$
in first norm of its uniform lift from $m$ digits, for every
fixed $L>0$. Forgetting the clock gives (E3). In particular
at any depth between $m$ and $n$ the marginal is approximated
by lifting the first $m$ digits. Those digits already have
the law of $Z_m$ there.

Take $m=\lfloor\sqrt n\rfloor$. The first $m$ digits and
$H_n$ are within $O(n^{-1/4})$ in first norm of independence.
Replace the contribution $H_m$ to $H_n$ by an independent
copy. The remaining $n-m$ gaps have a unimodal sum with peak
$O(n^{-1/2})$, by the binomial formula and Stirling's estimate.
The expected absolute shift is $O(\sqrt m)$, so translation
and telescoping give the bound. This argument and (E2)
therefore detach the clock with the same error at any depth
from $m$ to $n+C\sqrt n$. Projecting and adding independent
digits preserve the estimate. In particular the marginal law
of $(Y,L)$ is within $O(t^{-1/4})$ of $(v_iW)_i$.

## 3. Which part can overlap

For two probability vectors the distance is one minus the
sum of the cellwise minima. In a fixed row remove the part
with $D\le M=\lfloor F-t^{1/4}\rfloor$. If $M\ge0$ then
$M$ extra input bits determine the occurrence of this event
and the full output there. Thus the removed part has at most
$2^M$ possible unmarked outputs, a uniform fraction at most
$2^{-t^{1/4}}$. If $M<0$ it is empty.

This set has $W$-mass $O(t^{-1/4})$. Indeed fill uniformly
above $\lfloor t^{1/4}/(2\theta)\rfloor$ ternary digits using
(E3) for large $t$. That lifted law has density at most
$2^{t^{1/4}/2}$ against uniform measure, as does the original
if $b$ is smaller. Removing those cells from the row costs
at most this $W$-mass in overlap, regardless of the labels.
The strip $M<D\le F$ has mean probability $O(t^{-1/4})$
by the peak of $D$. Its row mass lies in $[0,1]$, hence
has root mean square $O(t^{-1/8})$.

It suffices to compare the remaining row subprobability on
$D>F$ with $(u_i(X)W)_i$ in first norm, taking root mean
square over rows. Indeed overlap is Lipschitz in each first
norm and the two product arrays have overlap
$\sum_i\min(u_i(X),v_i)$. Only labels taken above $F$ occur
in this remaining row.

When $K\ge t$ both arrays are zero. Discard $1\le n<t^{1/4}$
at cost $O(t^{-1/8})$ in root mean square. In fact if
$n<\sqrt t$ is possible then $A\ge t-\sqrt t$, so each such
count has mass $O(t^{-1/2})$ by the binomial peak. We will also
use that an error $O(n^{-1/4})$ on the retained rows has root
mean square $O(t^{-1/8})$. For $n\ge\sqrt t$ this holds
directly, and below that cutoff sum the squared errors using
the same peak bound.

## 4. Averaging the row shift

Write $d=n-1$. If $b\le d$, the translation in (3) vanishes.
Detachment from Section 2 and projection give the required
comparison with error $O(n^{-1/4})$. Indeed through $d$
digits $Z_t$ has the same law as $Z_n$.

Suppose $b\ge n$. In estimating the squared first norm of
the remaining comparison it is enough to know the joint
law of $k,z$. We can use a mixture of uniform lifts for $z$
from at most $2m$ digits, $m=\lfloor\sqrt n\rfloor$, with
negligible cost after summing in $k$. All assertions below
may take $t$ large.

If $k<2m$, the term with $J$ in (3) fills the digits above
$k+1$ exactly. For $k\ge2m$ the reversed positions on the
event $K=k$ have the independent gap law multiplied by
$$
           {\bf1}_{H_k\le A}2^{H_k-A}.
$$
This is a subprobability of mass $\Pr(K=k)$. It requires
the final $A-H_k$ bits after the $k$ ones to be zero in the
reversed list. Apply (E2) to $Z_k^{\rm old}$ through $k+1$
digits from $m$, retaining $H_k$, before applying this
weight. The weight is at most one. Thus the unnormalized
first norm error is $O(m^{-12})$. Multiplication by two and
translation preserve uniform lifts. Project if necessary or
use $J$ to fill above $k+1$.

The replacement has the same count masses. As the squared
first norm is at most four, the cost in its expectation is
$$
            O\left(\sum_{n\ge t^{1/4}} n^{-6}\right)
                      =O(t^{-5/4}).
$$
In particular no lower bound on individual count probabilities
is needed.

For a fixed retained $k$, let
$$
 q=\min\{b,d+2m+\lceil3\log_3(2n)\rceil\}.
$$
The part projected by $P_q$ of the row on $D>F$ is within
$O(n^{-1/4})$ of the target. To see this, (E2) at $q$
from $d$ with the whole total retained permits uniform
filling above $d$. We have $n\le q\le n+O(\sqrt n)$.
Translation in (3) preserves this filling at each total.
Detach the clock at $d$ and use (E3) to compare the lift
from $d$ with the ternary part of $W$ through $b$.
Restriction to the long durations and recording their labels
are contractions in first norm.

## 5. Orthogonality and the diagonals

It remains to bound the part centered by $I-P_q$.
We suppress the independent uniform binary output. Omit
$h>n^2$ at first norm cost $O(1/n)$ since $\mathbb E H_n=2n$.
The interval $0<D-F<1$ has mean mass $O(t^{-1/2})$, so
its cost in root mean square is $O(t^{-1/4})$.

Take a dyadic number $R=1,2,4,\ldots$ and restrict to
$$
        R\le h-\theta b<2R,\qquad h\le n^2.
$$
In this block put $Q=3^b$ and
$\mu_h(y)=\Pr(H_n=h,Z_n=y\bmod Q)$. These are original
masses, with no division by the probability of the clock.
On the fiber $v\bmod 3^d$ let $p_{R,v}(k)$ be their sum
over all its cells and all totals in the block. Put
$p_R(k)=\sum_v p_{R,v}(k)$.

For a ternary address $u\in\mathbb Z_3$ take the closure
of all real offsets $Z_j$ of finite gap words admitted at
$u$, meaning $Z_j=u\bmod 3^j$. Let $A_R(v)$ be the
conditional Haar mean, given $u=v\bmod 3^d$, of the
length of the closed $2^{-R}$ neighborhood of this set.
By [[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 2, average over all addresses]],
$$
              \sum_v3^{-d}A_R(v)\ll R^{-1/2}.                   \tag{4}
$$
This is the intermediate bound for all finite offsets,
without a further condition on the word.

For every $y$ in the fiber we have
$$
                      Q\mu_h(y)\le 3 A_R(v).                    \tag{5}
$$
At fixed $h,n$ the numerator $2^h Z_n$ determines the list.
Subtract $3^{n-1}$ and strip the powers of two to read the
last gap if $n>1$, then recurse and use the total for the
first gap. The real offsets at residue $y$ are therefore
spaced by at least $Q2^{-h}\le2^{-R}$. Every address equal
to $y$ through $n$ digits admits all of them. Intervals to
their right of length $Q2^{-h}$ have disjoint interiors
and total length $Q\mu_h(y)$, since each word has mass
$2^{-h}$. The addresses used occupy one third of the fiber,
proving (5).

Within a fiber translate each $(I-P_q)\mu_h$ as in (3)
and put it in label $g(A+h)$. The expected squared Euclidean
norm of their sum has no cross terms between distinct $h$.
For $q=b$ the vectors vanish. Otherwise the difference of
translation coefficients has ternary valuation at most
$$
 d+1+\log_3|h-h'|.
$$
Indeed $2^j-1$ is a unit for odd $j$, and for even $j>0$
its valuation is $1+v_3(j)$ by lifting powers of four.
After fixing $2m$ digits of $z$, the difference of the
translations is still uniform on a coset of a subgroup
containing all multiples of $3^q$, by $h,h'\le n^2$.
In the inner product translate both arguments back by the
first shift. The fiber is preserved. Averaging the second
argument now gives zero since it is centered within every
$q$-digit class.

There are at most $BQ3^{-d}$ cells including labels in
this fiber. By Cauchy, contraction of the orthogonal
projection $I-P_q$, and (5), the expected squared first
norm there is at most
$$
 BQ3^{-d}\sum_h\sum_{y\equiv v\bmod 3^d}\mu_h(y)^2
 \le 3B3^{-d}A_R(v)p_{R,v}(k).
$$
Sum the square roots over fibers by the triangle inequality
in $L^2$. Cauchy and (4) bound the root mean square for
the block at count $k$ by
$$
                  O\big(\sqrt B R^{-1/4}\sqrt{p_R(k)}\big).
$$

## 6. Summation and the flag

Average the square over counts before summing over blocks.
The slack $h-\theta b$ equals $D-F$, independently of
the particular split at $A$. Hence the retained count
average of $p_R(k)$ is $O(\min(1,R/\sqrt t))$ by the
peak of $D$. The total in root mean square is bounded
by a constant times
$$
 \sqrt B \sum_{R=1,2,4,\ldots}
       R^{-1/4}\min\{1,\sqrt{R/\sqrt t}\}
 \ll \sqrt B\,t^{-1/8}.
$$
The two geometric sums meet at $\sqrt t$. This proves (1).

For a constant label it remains to approximate the distribution
function of $H_t$. Each gap has mean two and variance two.
Write $\phi$ for the standard normal density. For
$z=(h-2t)/\sqrt{2t}$ and $|z|\le t^{1/16}$, Stirling's formula
and Taylor expansion around $t/h=1/2$ give
$$
 \Pr(H_t=h)=\frac{t}{h}2^{-h}\binom ht
   =\frac{\phi(z)}{\sqrt{2t}}
     \left(1+O\left(\frac{1+|z|^3}{\sqrt t}\right)\right).
$$
Summing the error and comparing the normal sum with its
integral cost $O(t^{-1/2})$ by integrability of the normal
moments and of $|\phi'|$. The two tails cost $O(t^{-1/8})$
by the variance bound. This proves (2). If $a=1$, $D$ is
independent of $X=J$, so $u_i(X)\le v_i$ for all $i$
and the same approximation applies with the error of (1).

For the flag in the statement, let $p_X=\Pr(D\le F\mid X)$
and $p=\mathbb E p_X$. The approximation in (1) is
$\max(p_X,p)$. At $A=t$, $F=2t+O(1)$ we have $p\to1/2$.
Also $K$ is binomial with parameters $t,1/2$. On counts
with $|K-t/2|\le C\sqrt t$, normal approximation to
$H_{t-K}$ gives
$$
 p_X=\Phi((2K-t)/\sqrt t)+o_C(1)
$$
uniformly there. By the binomial central limit theorem,
letting $C$ grow, $p_X$ converges in law to uniform on
$[0,1]$. The integral of $\max(u,1/2)$ over $[0,1]$ is
$5/8$, as claimed.

The averaging over $X$ matters even without a label.
Take $b=0$ and $A=2t$. On the rows with $D=A$ the
endpoint uses fresh binary digits, so the row distance
is zero while $\Pr(D\le F\mid X)=1$. Such rows exist for
every $t$ and have total probability of order $t^{-1/2}$
by the same binomial formula.
