---
name: theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_proof
desc: |
  Count records through each earlier date. One interval
  requires one congruence. For several intervals, prescribe
  more parities and separate the runs of agreement.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
created: 2026-12-24T08:23:56Z
updated: 2026-12-24T08:32:19Z
---

# theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_proof

***

For [[theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_index|L14556]]
See also `parity_windows`, `window_lists` and `window_repeats`
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
Use binary logarithms, $\theta=\log 3$, $\gamma=1-\theta/2$
and $N=\lfloor m/\gamma\rfloor$. Write $Y_i=T^ix$, $e_i=Y_i\bmod2$
and $J_s=\sum_{i<s}e_i$.

## Regular starts

The first $l$ parities specify one residue class of the start
modulo $2^l$. Indeed, starts differing by $2^l$ agree through
these letters and at step $l$ their difference has become
$3^{J_l}$, which is odd. This proves the assertion by lifting
one bit at a time.

Summing the increments gives

$$
  2^s3^{-J_s}Y_s=x+V_s,\qquad
  V_s=\sum_{i<s}2^i3^{-J_{i+1}}e_i . \tag{1}
$$

Call a start regular through $s$ at tolerance $\eta>0$ if
$|J_i-i/2|\le\eta m$ for $i\le s$. For $s\le N$ this gives

$$
 V_s\le s\,2^{\gamma s+\theta\eta m},\qquad
 Y_s\le(1+s)2^{m-\gamma s+2\theta\eta m}.
$$

For fixed $Y_s,J_s$, (1) confines $x$ to an interval of length
at most the bound for $V_s$. At each $Y_s$ there are at most
$(1+s)^2 2^{\gamma s+\theta\eta m}$ regular starts.

For every fixed $\eta>0$ regularity through $N$ fails on an
exponentially small fraction of starts. Suppose we have this
conclusion through $s$ for all fixed tolerances. It holds at
$s=0$. Advance by $l\le m-\gamma s$ letters. By the binomial
tail bound and a union over prefixes, the fraction of length
$l$ words with some prefix count off its mean by more than
$\eta m/2$ is at most $2^{-c_\eta m}$ for some $c_\eta>0$ and
all large $m$. By lifting, this is also an upper bound on the
fraction of bad residue classes of $Y_s$ modulo $2^l$. Restrict
to starts regular through $s$ at tolerance $\delta<\eta/2$.
The upper bound for $Y_s$ is at least $2^l$. Cover it by complete
periods, including a possible last partial one. Multiplying by
the bound per endpoint, the number newly exceptional is at most

$$
     2(1+s)^3 2^{m+(3\theta\delta-c_\eta)m}.
$$

Take $3\theta\delta<c_\eta$. The step works at every tolerance.
A largest step takes the remaining distance $d$ to $N$ to at
most $(1-\gamma)d+1$. For small fixed $\eta$, a bounded number
of steps therefore reaches $N-\lfloor\eta m/2\rfloor$, shortening
the last step as needed. Use tolerance $\eta/2$ there, since
each later step changes the centered count by only $1/2$.

## Counting records

Write $F_I(s)=\#(I\cap[0,s))$. At $s\le N$ regular starts give
at most

$$
      (1+s)2^{m-\gamma s+2\theta\eta m+F_I(s)}
$$

records of $Y_s$ and the parities in $I\cap[0,s)$. Those records
with fewer than $2^{\gamma s-F_I(s)-\epsilon m}$ starts cover
an exponentially small fraction for small fixed $\eta$. The
number of pairs of $s$ and truncated interval sets is polynomial
in $m$. Agreement on the record at $s$ implies agreement from
$s$ onwards. Maximizing over $s\le\min(t,N)$ gives the lower
bound simultaneously even when $t$ is unbounded.

For the upper bound first take $t\le N$ and one interval
$I=[u,u+r)$ with $0\le u\le u+r\le t$. Take $u=r=0$ for the
empty set. Given $Y_t$ and $J_t-J_u$, (1)
on the segment from $u$ to $t$ confines $Y_u$ to an interval
of length at most $(t-u)2^{\gamma(t-u)+2\theta\eta m}$.
The doubled tolerance bounds every centered prefix count on
this segment. The observed letters fix $Y_u$ modulo $2^r$.
Count that class in the interval, sum over the odd count and
multiply by the bound per endpoint at $u$. The count of regular
starts per record is at most

$$
        2^{\max(\gamma u,\gamma t-r)+3\theta\eta m+O(\log m)}.
$$

The maximum equals $D_t(I)$. This proves the required bound
for one interval, subject to the final treatment of irregular
starts below.

## Using all the intervals

Continue to assume $0\le t\le N$. Fix $0<\rho<\epsilon$.
Let $A\subseteq[0,t)$ have at most $k+1$ intervals and satisfy

$$
        F_A(s)\ge\min(s,\gamma s+\rho m),\qquad 0\le s\le t. \tag{2}
$$

Specify the record with $A$ and the odd counts $J_s$ at its left
ends and at $t$. For some fixed $\eta>0$ and all sufficiently
large $m$ this identifies at most one start regular through $t$
at tolerance $\eta$.

Otherwise take a sequence with $m\to\infty$, $\eta\to0$ and
two distinct such starts. Put $D=x-x'$. By (1) and the equal
final data, $|D|\le 2^{\gamma t+o(m)}$. If all letters are given,
the final site determines the start by inversion. Otherwise
(2) includes the first $\lfloor\rho m\rfloor$ letters, so lifting
gives $2^{\lfloor\rho m\rfloor}\mid D$. Pass to a subsequence with
$(\log|D|)/m\to b\ge\rho$ and $t/m\to\tau\ge b/\gamma$.

Within $[0,t)$ take the maximal runs of equal letters containing
a whole interval of $A$. There are at most $k+1$. The counts
agree throughout each run, forward and backward from a specified
left end. Pass to a subsequence fixing their number and limiting
endpoints divided by $m$. Choose $\delta>0$ small enough that

$$
         \min(b/\gamma-\delta,b-\gamma\delta+\rho)>b .
$$

Retain the runs $[u,v)$ with $u\le u_*=\lfloor(b/\gamma-\delta)m\rfloor$
and positive limiting length divided by $m$, fixing the selection
on a further subsequence. They include the initial run. Their
total length $\ell$ is at least $F_A(u_*)-o(m)$, since only
boundedly many short runs were lost. Thus $\liminf\ell/m>b$.

For each retained run form

$$
 Z_u=2^u3^{-J_u}(Y_u-Y'_u)=D+V_u-V'_u.
$$

In particular $Z_0=D$. We have

$$
  |Z_u-D|\le2^{\gamma u+o(m)}=o(|D|),\qquad |Z_u|_3\le 3^{J_u}.
$$

The first bound uses $\gamma u\le(b-\gamma\delta)m$. Hence
$Z_u\ne0$. No retained run can end at $t$, since reversing a
common suffix from $Y_t$ would give $Z_u=0$. At $v$ the parities
differ. Applying the common steps on the run now gives
$\nu_2(Z_u)=v$. The valuations differ by positive multiples
of $m$ or more. In a fixed rational relation with nonzero
coefficients on any nonempty subset, the term of least valuation
would be unique for large $m$. No such relation recurs.

Use coordinate forms at two and three, and at infinity keep
$D$ and subtract it from every other coordinate. For the initial
run the logarithm of the product of absolute values is at most
$bm-v+o(m)$ since $|D|_3\le1$. For every other run the upper
bound is

$$
        \gamma u-v+\theta J_u+o(m)=u-v+o(m).
$$

Thus the full product is exponentially small, with logarithm
at most $bm-\ell+o(m)$. Clearing the vector by $3^t$ preserves
the product and gives integers of size $2^{O(m)}$. For at
least two runs, apply the rational Subspace Theorem in the form
`eng_subspace_theorem` in
`paper/parts/p07_machinery/separation_lemmas.tex`. The vectors
would lie in a finite union of proper subspaces, contrary to
nonrecurrence of fixed relations. For one run the product for
a nonzero integer is at least one. This proves uniqueness.

Add the first $\lceil D_t(I)+\rho m\rceil$ missing letters
to $I$, or all that remain. This gives a union $A$ of at most
$k+1$ intervals with

$$
          F_A(s)=\min(s,F_I(s)+\lceil D_t(I)+\rho m\rceil),
$$

so (2) holds. The extra counts admit only polynomially many
values. Thus for $t\le N$ at most $2^{D_t(I)+\rho m+O_k(\log m)}$
regular starts give the same record.

## All dates and all starts

When $t>N$, also for infinity, discard everything except the
letters in $I\cap[0,N)$. The site $Y_N$ has at most
$(1+N)2^{m-\gamma N+2\theta\eta m}$ values among regular starts.
Give that site and use the bound at $N$. The number of regular
starts per truncated parity record is at most
$2^{D_t(I)+(\rho+5\theta\eta)m+O_k(\log m)}$, using the direct
proof when there is at most one interval.

Use regularity through $N$ with $\rho+5\theta\eta<\epsilon$,
decreasing $\eta$ as needed. Consider all partitions by records
through $t\le N$ and by truncated parity records alone at $N$.
There are polynomially many partitions. In each, cells with more
irregular than regular starts contain together at most twice
the total number of irregular starts. Outside their union the
full cell has size at most twice the regular count. For a later
date the requested cell lies inside the one for the truncated
parities. This proves (1) of the claim.

## Lists and entropy

For a uniform start and $I\subseteq J$, the conditional
probability of the realized finer record given the coarser one
is $M_t(x,J)/M_t(x,I)$. Outside an exponentially small fraction
of starts, (1) of the claim with tolerance $\epsilon/4$ puts
this ratio between $2^{-h-\epsilon m/2}$ and $2^{-h+\epsilon m/2}$.
Sum the upper bound over any short list, then add the exceptional
probability. For the long lists include every refinement whose
conditional probability reaches the lower bound.

For a start law of entropy $m-o(m)$, the mass $p$ of a set of
size at most $2^{(1-c)m}$ satisfies $p=o(1)$ for fixed $c>0$.
Splitting off that set bounds the entropy by $1+m-pcm$.
Consequently $\mathbb E\log M_t(x,I)=D_t(I)+o(m)$ by boundedness
after division by $m$ and arbitrarily small fixed tolerances.
The conditional entropy of $x$ given $R=R_t(I)$ is at most this
expectation. The record probabilities under the uniform start
law are $2^{-m}M_t(x,I)$. Nonnegativity of the relative entropy
of the actual record law against that law gives
$H(R)\le m-\mathbb E\log M_t(x,I)$. Subtract from $H(x)$ for
the reverse bound up to $o(m)$. Apply the chain rule to the two
records to get the cost of a refinement.

## Equal or complementary words

Given $Y_t$, with $t\le N$, the cost for one interval $[u,u+r)$
in the past is $\gamma t-\max(\gamma u,\gamma t-r)\ge\gamma r$.
For disjoint copies set $t$ to the second starting date. The
endpoint fixes the second word and hence at most two candidates
for the first. If length $l$ copies overlap at lag $p>0$, use
$r=\lfloor l/3\rfloor$ letters. For $p\ge l/3$ take their
prefixes. Otherwise use a lag equal to the first multiple of
$p$ at least $l/3$. It is below $2l/3$, so the relation iterates
on all $r$ letters and gives disjoint equal or complementary
copies. For two independent paths fix the second word and apply
the prediction bound at $t=N$ to the first. For $l\ge\epsilon m$
use a tolerance less than $\epsilon\gamma/4$ in the list bound.
Summing over the polynomially many positions and lengths still
gives an exponentially small probability. Decrease $c$ to cover
all three assertions.
