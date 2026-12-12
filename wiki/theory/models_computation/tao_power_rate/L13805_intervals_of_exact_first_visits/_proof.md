---
name: theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_proof
desc: |
  Track each image by a rounded dilation of the original
  start. Count errors relative to a single prescribed
  residue at the last change of scale.
tags: []
sources: []
created: 2026-12-12T18:40:15Z
updated: 2026-12-12T19:01:18Z
---

# theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_proof

[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|..]]

***

Use the notation of the statement. All logs are binary.
Constants may depend on $\epsilon$. Put $N=\log X$,
$\theta=\log 3$, $\gamma=1-\theta/2$. We approximate
the image of $x$ at successive times by
$3^a\lfloor x/M\rfloor+b$ with small $a,b$ and a scale
$M$ fixed in advance. In the end the full family at
$\lfloor x/M\rfloor$ will merge with equal adjusted counts.

## 1. Scales

Divide the initial steps into $r$ parts. Use
$$
 k_i=\lfloor .04\epsilon N\rfloor\ (i<r),\qquad
 k_r=\lfloor\epsilon N/3\rfloor .
$$
Choose $r$ least with
$\gamma((r-1).04\epsilon+\epsilon/3)\ge1-.75\epsilon$.
It depends only on $\epsilon$. Choose a fixed small
$\delta_r>0$, then $\delta_{i-1}=\delta_i^2/1000$ down
to $i=1$, including $\delta_0$. Define
$$
 \Delta_i=\lceil\delta_i N\rceil,\quad
 q_i=\lfloor k_i/2\rfloor-\Delta_i\quad(i\ge1),\qquad
 s_i=\sum_{t=1}^i k_t,\quad b_i=\sum_{t=1}^i q_t,\quad
 M_i=2^{s_i}3^{-b_i}.
$$
Empty sums give $s_0=b_0=0$, $M_0=1$. Write
$M=M_r$, $Y=X/M$, $B=M/M_{r-1}$. For sufficiently small
$\delta_r$ and all large $N$ we have
$$
 \begin{gathered}
    X^{.73\epsilon}<Y<X^{.76\epsilon},\qquad
    X^{.069\epsilon}<B<X^{.071\epsilon},\\
    M_i/M_{i-1}>X^{.008\epsilon}\qquad(1\le i\le r).
                                                               \tag{1}
 \end{gathered}
$$
Indeed $\log(M_i/M_{i-1})=\gamma k_i+\theta\Delta_i+O(1)$,
$.2075<\gamma<.2076$ and the rounding up in $r$ adds
less than $.009\epsilon$ to the coefficient of $N$.

Put $j'=j-b_r$ and $h'=h-s_r$. Then
$$
  h'-2j'=h-2j-2\sum_{i=1}^r\Delta_i+O(r),\qquad
  Y=2^{h'}3^{-j'} .
$$
Since $N=(2\gamma+O(c))j$, (1) gives
$\epsilon N<j'<3\epsilon N$ for sufficiently small
$\delta_r,c$. Apply the
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts|single-residue count (2)]]
with $h',j'$, target $z$ and $u=10\Delta_r$.
To fix the order of choices, take its $\eta<.0001$ first,
then $\delta_r$ small enough for (1) and both restrictions
on $h'-2j'$ and $u$, then $c$ sufficiently small. We may
decrease $c$ further in what follows. This supplies a
single residue modulo $2^v$, $v=2\lfloor\eta j'\rfloor$,
containing at least
$$
                    \gg Y/(2^v\sqrt{j'})                     \tag{2}
$$
suitable integers $(z-1/2)Y+2^u<y<zY-2^u$. For these $y$, each
$3^a y+b$ with $0\le a\le u$, $0\le b\le2^u$ first visits
$z$ at time $h'$ with count $j'-a$.

## 2. Errors in the rounded images

For an integer $(z-1/2)X<x<zX$ put $w_i=\lfloor x/M_i\rfloor$.
Take all starts $n=3^{a_0}x+c_0$ in the statement,
with $c\le\delta_0$. We want, simultaneously for every
start and every $i$,
$$
 \begin{split}
     T^{s_i}n&=3^{a_i}w_i+c_i,\qquad
     a_i=a_0+J_{s_i}(n)-b_i,\\
     0&\le a_i\le3\Delta_i,\qquad 0\le c_i\le2^{10\Delta_i}.
                                                               \tag{3}
 \end{split}
$$
At $i=0$ these hold by definition.

For each $i\ge1$ exclude a set of residues of $w_{i-1}$
modulo $2^{k_i}$ as follows. For each pair of integers
$0\le a\le3\Delta_{i-1}$, $0\le b\le2^{10\Delta_{i-1}}$
the input $P=3^a w_{i-1}+b$ has uniform low bits over a
complete period. Let $J=J_{k_i}(P)$ and put
$U=T^{k_i}P-3^J2^{-k_i}P$. Both depend only on those bits.
Require
$$
             |J-k_i/2|\le\Delta_i/2,\qquad U\le2^{8\Delta_i}.
$$
The failure fraction for this pair is at most
$$
            2\exp(-\Delta_i^2/(2k_i))+O(2^{-4\Delta_i}).
$$
Indeed parity words are uniform by the bit bijection.
The offset starts at zero and updates on parity $p$ by
$U\mapsto(3^p U+p)/2$. Its square root has conditional
mean after a step at most $(1+\sqrt3)/(2\sqrt2)$ times
its former value plus one. The coefficient is below one.
Apply the binomial tail and Markov's inequality. Even after
summing over the pairs, the excluded fraction is at most
$X^{-\xi}$ for some $\xi>0$ independent of $c$. This follows
from $k_i<N$ and $10\delta_{i-1}=\delta_i^2/100$.

If (3) holds at $i-1$ and $w_{i-1}$ is outside this bad set,
use $a=a_{i-1}$, $b=c_{i-1}$. We have
$a_i=a+J-q_i\in[0,3\Delta_i]$. The previous difference
$T^{s_{i-1}}n-3^a x/M_{i-1}$ lies in $[0,b]$, by
nonnegativity of the initial shift and of every step
offset. The new difference from $3^{a_i}x/M_i$ is at most
$3^J2^{-k_i}b+U\le1+U$ by the count bound and smallness of
$\delta_r$. Adding $3^{a_i}\{x/M_i\}$ gives the claimed
$c_i$. This proves (3) outside the indicated errors.

## 3. Counting relative to the selected residue

Count integers $(z-1/2)X<x<zX$ with $w_r$ in the residue selected
in Section 1. We claim at most
$$
                     O(X^{1-\xi}/2^v)                        \tag{4}
$$
fail (3). No uniform distribution conditional on a previous
successful test is needed.

For $i<r$ fix even the entire integer $w_r$. In its interval
of length $M$, the possible $w_{i-1}$ lie in an interval of
length $M/M_{i-1}+O(1)$. This covers at least one period
since $M/M_{i-1}\ge B>2^{k_i}$. Thus the number excluded
is $O(X^{-\xi}M/M_{i-1})$ in the variable $w_{i-1}$.
Each value costs at most $2M_{i-1}$ choices of $x$.
Sum over $O(Y/2^v)$ possible values of $w_r$.

For the last part put $w=w_{r-1}$. We have
$\lfloor w/B\rfloor=w_r$ or $w_r-1$. On any residue of
$w$ modulo $2^{k_r}$, increasing $w$ by $2^{k_r}$ increases
this floor by $3^{q_r}$, an odd number. Thus over a period
of length $2^{k_r+v}$, each of the two possible prescribed
classes of the floor costs a factor $2^{-v}$ **even inside
the bad low residues**. We can use full periods for an upper
bound on the translated range since $X/(2M_{r-1})=YB/2$
exceeds $2^{k_r+v}$ by (1). Counting
at most $2M_{r-1}$ choices per $w$ proves (4).

## 4. Choosing intervals

For every suitable $y$ in (2) take $I=[My,M(y+1))$.
These disjoint intervals lie inside $((z-1/2)X,zX)$ and have
length greater than $X^{1-\epsilon}$. In at least half
of them the fraction of failures relative to length is
$$
                 O(\sqrt{j'}\,X^{-\xi})\le X^{-c}
$$
by (2) and (4), taking $c<\xi/2$. Since $v<.001\epsilon N$,
there are still $\gg X^{.729\epsilon}/\sqrt{j'}$
intervals by (1), more than $X^{\epsilon/2}$ for large $N$.

On success every start at $s_r$ is in the family at $y$.
There can be no earlier visit through $s_r$. In each part
the initial value is at least $w_{i-1}\ge zX/(3M_{i-1})$.
After division by $2^{k_i}$ this is still at least
$zY2^{-k_r}/3>zX^{(.73-1/3)\epsilon}/3>z$ by (1).
This also covers intermediate ordinary steps. Thus the
first visit is at $s_r+h'=h$.
The count is $b_r+a_r-a_0+j'-a_r=j-a_0$ as required.
