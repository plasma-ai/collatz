---
name: theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_proof
desc: |
  Group paths by date and multiplier drop. Restart each group
  on shorter translated intervals and count the remaining words
  by two centered walks. Optimize the cut for truncated counts.
tags: []
sources: []
created: 2026-12-22T22:26:04Z
updated: 2026-12-22T22:27:52Z
---

# theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_proof

***

Use the notation of
[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_index|L14194]].
We prove the walk estimate and all counting bounds directly.
Write $\log=\log_2$ and $x_+=\max(x,0)$. Since $2^3<3^2$ and
$3<2^2$, we have $1/2<p<2/3$. Concavity of binary entropy on
$[1/2,1]$ gives $a\ge2(1-p)>2/3$, while $0<v<p<2/3$. In particular
$\rho<1/2$ and $a+v=-\log(1-p)>1$.

## 1. Restarting at a given date and drop

Consider any interval of $2^m$ consecutive integers, $0\le m\le k$,
with common initial date, count and state. Put $J_r=C_r-C_0$ and
$S_r=\theta J_r-r$. Iterating the affine steps gives
$$
 y_r=2^{S_r}(y_0+U_r),\qquad
 U_r=\sum_{i<r}2^i b_i3^{-J_{i+1}},\qquad
 |U_r|\le B(2^r-1).                                              \tag{4}
$$
Two starts giving the same $m$-bit word have the same counts,
states and offsets through those steps by induction. Their final
difference is $3^{J_m}/2^m$ times the initial difference, which
must therefore be divisible by $2^m$. The interval contains only
one representative of each residue. Thus the $2^m$ starts give
every $m$-bit word exactly once.

Fix $r\le m$ and a bin $d=\lfloor-S_r\rfloor\ge0$. It determines
$J_r$ uniquely since $\theta>1$. Thus (4) has the same multiplier
throughout this group, at most $2^{-d}$. Taking differences cancels
the location of the interval. The image has diameter at most
$$
 2^{-d}\big(2^m-1+2B(2^r-1)\big)\le(1+2B)2^{m-d}.
$$
Since $d\le r\le m$, cover it by $O(1+B)$ intervals each of
$2^{m-d}$ integers, including singletons for $d=m$. Split further
by $z_r$. Each part can be continued from its entire covering
interval with common data $t_0+r,C_0+J_r,z_r$. This uses $O(A)$
intervals with their data and imposes no condition on the earlier
histories of the added integers. Equal records at a common date
always have equal continuations, so extra steps never increase
the record count.

## 2. A local walk bound

Give the bits independent probabilities $p$ for one and $1-p$ for
zero. Then $S$ has centered increments of absolute value at most one
and variance $\theta-1>0$. For $W=S$ or $W=-S$ and $h,w\ge0$,
$$
 \Pr\{h+W_r=w,\ \min_{0\le i\le r}(h+W_i)\ge0\}
 \ll \frac{(1+h)(1+w)}{(1+r)^{3/2}}.                            \tag{5}
$$

First we bound survival alone by $O((1+h)/\sqrt{1+r})$. It suffices
to consider $r\ge1$ and $h<\sqrt r$. Let $\sigma$ be the first exit
of $W$ from $[-h,\sqrt r]$. Summing conditional increments up to
$\sigma\wedge N$ gives
$$
 \mathbb E W_{\sigma\wedge N}=0,\qquad
 \mathbb E W_{\sigma\wedge N}^2=(\theta-1)\mathbb E(\sigma\wedge N).
$$
The stopped position has magnitude at most $\sqrt r+1$. Hence
$\mathbb E\sigma<\infty$ and the identities pass to the limit.
By the first, the upper exit has probability at most
$(1+h)/\sqrt r$. Its contribution to the second moment is
$O((1+h)\sqrt r)$, and the lower exit contributes at most
$(1+h)^2$. Thus $\mathbb E\sigma\ll(1+h)\sqrt r$. Survival requires
an upper exit or $\sigma>r$, which proves the bound.

Take the first and last $\lfloor r/3\rfloor$ steps. Survival from
$h$ on the first piece and reversed survival with negated steps
from $w$ on the last piece are independent. Given both pieces the
middle sum has one prescribed value. Its probability is at most
the largest atom of a binomial law on $l=r-2\lfloor r/3\rfloor$
trials, which is $O((1+l)^{-1/2})$. Indeed the atom at
$j=\lfloor(l+1)p\rfloor$ is maximal by the ratio of successive
atoms. For large $l$ and $1\le i\le\sqrt l$ the ratio at $j+i$
to the preceding atom is
$$
     1-\frac{j+i-(l+1)p}{(j+i)(1-p)}\ge1-O(1/\sqrt l).
$$
The products of up to $\lfloor\sqrt l\rfloor$ such ratios are bounded
below by a positive constant. Summing these atoms proves the claim.
Multiplying the three probability bounds gives (5), including short
walks after enlarging the constant.

## 3. Choosing the cuts and counting uncut starts

Choose an integer $D\ge0$. For $S_m<-D$ cut at $m$ and group by
$d=\lfloor-S_m\rfloor$. For all other words take the first date
$\tau$ minimizing $S$ on $[0,m]$. Put $\ell=1+\min(\tau,m-\tau)$.
Cut at $\tau$ precisely if
$$
           d=\lfloor-S_\tau\rfloor\ge D+4\log\ell .
$$
Group these cuts by $(\tau,d)$. For each $d\ge D$ there are at most
$1+2\cdot2^{(d-D)/4}$ groups, since the second rule requires
$\ell\le2^{(d-D)/4}$ and there are at most two dates per $\ell$.
The initial $1$ accounts for the cut at $m$ under the first rule.

We show that the number of uncut starts is
$$
                       \ll F(m)(1+D)2^{vD}.                     \tag{6}
$$
For these words write $u=-S_\tau$, $w=S_m$. At fixed $\tau,d$
the number $u\in[d,d+1)$ is determined by Section 1. We have
$w\ge-\min(u,D)$. Reading backwards from $\tau$ with negated steps
and forwards from $\tau$ gives two nonnegative walks from zero
ending at $u$ and $u+w$. For fixed candidate $\tau,d,w$ the two
pieces use disjoint sets of bits. Thus (5) bounds the joint
probability of the required event by
$$
 C\frac{(1+u)(1+u+w)}{(1+\tau)^{3/2}(1+m-\tau)^{3/2}} .
$$
Here we only impose necessary conditions on the two pieces. We do
not condition on the date of the minimum.

Each word with this final $w$ has probability
$p^{J_m}(1-p)^{m-J_m}=2^{-am+vw}$, since $J_m=p(m+w)$.
To count words, multiply by $2^{am-vw}$ and sum over $w$ first.
The possible $w$ lie in a lattice of spacing $\theta$. For
$H=\min(u,D)$, its points above or at $-H$ are
$-H+\delta+j\theta$ with $0\le\delta<\theta$ and $j\ge0$ integral.
A geometric series and its first moment give
$$
 \begin{aligned}
 \sum_{w\ge-H}(1+u)(1+u+w)2^{-vw}
   &\ll (1+u)(1+u-H)2^{vH}\\
   &\ll (1+d)(1+(d-D)_+)2^{v\min(d,D)} .
 \end{aligned}
$$
For $d<D$ the sum over $d$ is $O((1+D)2^{vD})$ by geometric
decay away from $D$. For $D\le d<D+4\log\ell$ the sum is
$O((1+D)(1+\log\ell)^3 2^{vD})$ by summing the two linear factors.
These ranges exhaust the uncut words. Finally
$(1+\tau)(1+m-\tau)\ge\ell(1+m)/2$ and
$\sum_{\ell\ge1}(1+\log\ell)^3\ell^{-3/2}<\infty$.
Summing over the dates and applying the word bijection proves (6).

## 4. The number of records

Fix $k,B,\mathcal S$. Let $R_j$ be the larger of one and the
supremum of the number of records after $jk$ steps divided by
$F(m)$, over $0\le m\le k$, all intervals of $2^m$ consecutive
integers, allowed tables and common initial data. Section 1 gives
the same upper bound at all later dates.

In $(j+1)k$ steps each cut by date $m$ leaves at least $jk$ steps.
Each group at bin $d$ therefore contributes at most
$O(A R_j F(m-d))$ final records. We have
$$
 \frac{F(m-d)}{F(m)}
 =2^{-ad}\left(\frac{1+m}{1+m-d}\right)^{3/2}
 \le 2^{-ad}(1+d)^{3/2}.
$$
Writing $d=D+l$ gives $(1+d)\le(1+D)(1+l)$. The group bound
in Section 3 then leaves a convergent sum in $l$ since $a>1/4$.
Count each uncut start once by (6) to get
$$
 R_{j+1}\ll 1+A R_j(1+D)^{3/2}2^{-aD}+(1+D)2^{vD}.             \tag{7}
$$
This includes $D>m$ with no cuts and $D=0$ with possible cuts at
date zero.

Set $D=\lceil\log(A R_j)/(a+v)\rceil$, $h=\log A$, $q_j=\log R_j$.
Both $A R_j 2^{-aD}$ and $2^{vD}$ are $O((A R_j)^\rho)$.
Bounding the powers of $1+D$ in (7) by its cube gives
$$
 q_{j+1}\le\rho(q_j+h)+3\log(1+h+q_j)+C .
$$
Put
$$
 Q=\frac{\rho h+3\log(1+h)}{1-\rho},\qquad r_j=(q_j-Q)_+ .
$$
Since $Q=O(1+h)$ we have $1+h+q_j\ll(1+h)(1+r_j)$. Subtraction
of $Q$ and passage to positive parts give
$$
               r_{j+1}\le\rho r_j+3\log(1+r_j)+C'.
$$
The initial bound of $2^m$ records gives $r_0=O(k+1)$. With
$u_j=(k+1)\rho^j$ we claim that $r_j\le L(1+u_j+\sqrt{u_j})$
for a large enough absolute $L$. In the induction step the
difference between the proposed bound at $j+1$ and $\rho$ times
the bound at $j$ is
$$
             L\big(1-\rho+(\sqrt\rho-\rho)\sqrt{u_j}\big).
$$
This dominates $3\log(1+L(1+u_j+\sqrt{u_j}))+C'$ uniformly for
large $L$, since the latter is $O(1+\log(1+L)+\sqrt{u_j})$.
This proves the claim.

Now $j_0\ge1$ and $u_{j_0-1}\le1/\rho$, so already
$$
 R_{j_0-1}\ll 2^Q=A^{v/a}(1+\log A)^{3/(1-\rho)} .
$$
Taking $m=k$ and continuing to the stated date proves (1).

## 5. Truncation and moments

It suffices to take $1\le s\le2^k$ because the left side of (2)
is constant beyond that range and the right side increases.
Use Section 3 at $m=k$ with
$$
 D=\max\left(0,\left\lceil\frac{\log(s/(1+\log s))}{a+v}
                     \right\rceil\right).
$$
Every cut leaves at least $k(j_0-1)$ steps. By Section 4, within
each cut group the number of possible final records is
$O_A(F(k-d))$. Pay $s$ per such record and one per uncut start.
If different groups give the same final record, this still gives
an upper bound by subadditivity of $x\mapsto\min(s,x)$ on $x\ge0$.

Since $D\le k/(a+v)+1$ and $a+v>1$, for $D\le d\le k$ we have
$$
 \frac{k+1}{k-d+1}
 =\frac{k+1}{k-D+1}\frac{k-D+1}{k-d+1}\ll 1+d-D .
$$
Thus the count of groups bounds the cut contribution by
$$
 \ll_A s F(k)2^{-aD}
      \sum_{l\ge0}(1+l)^{3/2}2^{-(a-1/4)l}
 \ll_A s F(k)2^{-aD}.
$$
The uncut contribution is $O(F(k)(1+D)2^{vD})$ by (6).
Because $1+\log s\le2s$, rounding and taking the maximum with
zero give
$$
 2^D\asymp\left(\frac{s}{1+\log s}\right)^{1/(a+v)},\qquad
 1+D\ll1+\log s .
$$
Substituting in both contributions gives (2).

For every integer $l\ge0$, (2) at $s=2^l$ bounds the number
of records of multiplicity at least $2^l$ by
$O_A(F(k)2^{-(1-\rho)l}(1+l)^{1-\rho})$. In the range
$2^l\le M_u<2^{l+1}$ multiply this bound by $2^{q(l+1)}$.
Summing in $l$ proves (3) for $0<q<1-\rho$.
