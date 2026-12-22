---
name: theory/g2_divergence/L14057_product_at_the_shortcut_clock/_proof
desc: |
  Assign a decreasing charge to each start. A binary
  count bounds the tails. Compare two initial shifts
  to integrate over the permanent choices.
tags: []
sources: []
created: 2026-12-17T13:14:21Z
updated: 2026-12-17T13:14:21Z
---

# theory/g2_divergence/L14057_product_at_the_shortcut_clock/_proof

***

Use the notation of the [[theory/g2_divergence/L14057_product_at_the_shortcut_clock/_index|statement]].

## A charge on each starting site

The inverse recurrence follows by taking the last step.
Since $f(x)=\ln(2Tx/(3^{[x\text{ odd}]}x))$, we have
$$
 B_n(y)=\ln(2^n y/d_n(y))=
       \max_{T^n v=y}\sum_{i<n}f(T^i v).
$$
A leading halving can always be added at no cost. Hence
$q_n(y)=B_n(y)-B_{n-1}(y)$ is nonnegative. This is the
logarithm of the factor at $y$.

Assign $q_n(y)$ to the least maximizing start at that
terminal. Write $a_n(v)$ for the assigned amount, zero
if unchosen. Each start has only one possible terminal
at the given depth. Removing the first step gives
$a_n(v)\le f(v)$. A chosen path from $v$ to $Ty$ at
length $n+1$, with $y=T^n v$, has a chosen prefix at
$y$ of length $n$. A better or equally good smaller
start would carry through. Appending the last step to
an optimizer of length $n-1$ at $y$ also gives
$B_n(Ty)\ge B_{n-1}(y)+f(y)$. Subtracting yields
$$
             0\le a_{n+1}(v)\le a_n(v)\le f(v).
$$
Write $a(v)$ for the limit.

## A uniform tail

If $T^n$ is injective on $V$, at most
$3\cdot2^\ell e^{-\min(\ell,n)/50}$ members of $V$
lie in $[1,2^\ell]$. Put $r=\min(\ell,n)$. The first
$r$ parities are uniform on this entire interval.
Indeed a difference of valuation $j$ at two becomes
odd after exactly $j$ common steps. The fraction
having more than $.6r$ odd steps is at most $e^{-r/50}$
by the binomial tail bound. The other images under
$T^r$ lie below
$$
    2^\ell (3^{.6}/2)^r+(3/2)^r\le2\cdot2^\ell e^{-r/50}.
$$
The offset bound follows by iterating the larger affine
branch from zero. The images are distinct on $V$.

If $T^n v\le X$ on $V$, then $v\le2^n X$. Summing
over intervals between consecutive powers of two gives
for $H,X\ge1$
$$
       \sum_{v\in V,\ v>H}1/v
         \ll H^{-1/(50\ln 2)}+e^{-n/50}\ln(2X).               \tag{3}
$$
The first term bounds the intervals ending through $2^n$.
The second bounds the remaining $O(\ln(2X))$ intervals.

The chosen starts have distinct images. At each fixed
$v$, $T^n v\le(3/2)^n(v+1)$ is at most $3^n$ eventually.
For arbitrary functions $|u_n(y)|\le1$ we obtain
$$
 \sum_{y\le3^n}u_n(y)q_n(y)=
       \sum_{v\ge1}a(v)u_n(T^n v)+o(1),
           \qquad \sum_v a(v)<\infty .                       \tag{4}
$$
Indeed (3) bounds the omitted sum for $v>H$ on the
left, and hence bounds it for the limiting charges
by taking finite subsets first. On the remaining
finite list use ordinary convergence. In particular
$\ln P_n$ tends to $\sum_v a(v)$.

A segment with distinct departures has uniformly bounded
reward and uniformly vanishing reciprocal sum above a
growing cutoff. To count its sites through $2^\ell$
omit the last $\ell$ departures and apply the binary
count with $r=\ell$ to the rest. Their images are
distinct since each is still a departure. Add back at
most $\ell$ sites and sum on the same intervals.

## One component at a time

On a cycle $C$ the values $B_n(y)$ tend to infinity by
taking repeated laps, using leading halvings as needed.
A path entering the cycle at its last step has bounded
reward by distinctness. Hence at every $y\in C$ for
large $n$ a maximizing path comes from its cycle
predecessor $z$ on the last step. Then
$B_n(y)=B_{n-1}(z)+f(z)$ and
$$
       \sum_{y\in C}q_n(y)=\sum_{z\in C}f(z)
                          =\ln(2^{p_C}/3^{j_C}).
$$
Use (4) with the indicator of $C$. Each fixed start
in its basin is eventually on $C$, giving the asserted
total charge. For the cycle through one the identity
holds at every $n\ge1$. A path arriving at two via
four avoids the cycle at all departures. Its reward
is at most $n\ln(10/9)$, strictly below the cycle
reward $\lceil n/2\rceil\ln(4/3)$. The sole predecessor
of one is two.

For an escaping component $E$, fix a ray $z_i=T^iz_0$.
There is a unique integer $h(v)$ for each $v\in E$
such that $T^iv=z_{i+h(v)}$ for all large $i$, since
the two paths meet and never repeat. Every integer
occurs by taking forward steps or leading halvings.
Put
$$
     F(v)=\sum_{i\ge0} f(T^i v),\qquad
     U_h=\sup_{v\in E,\ h(v)=h}F(v).
$$
These are finite by the distinct departure bound.
Leading halvings give $U_h\ge U_{h+1}$. As $h$ tends
to positive infinity the entire path avoids every
fixed finite set because its labels are at least $h$.
Thus $U_h\to0$ by the uniform tail. As $h$ tends to
negative infinity, $U_h\to\sup_{v\in E}F(v)$.

At fixed $h$ take $y=z_{n+h}$ for large $n$. The starts
reaching $y$ in $n$ steps form an increasing list with
union the class of label $h$. The largest $F$ on the
list equals $B_n(y)+F(y)$. The analogous list of
length $n-1$ at the same $y$ gives label $h+1$. Thus
$q_n(z_{n+h})\to U_h-U_{h+1}$. Formula (4) with the
indicator of this one point gives
$$
               \sum_{v\in E,\ h(v)=h}a(v)=U_h-U_{h+1}.
$$
Indeed every fixed start of this label reaches the
point for all large $n$ and no other start does. The
cutoff eventually includes the point. Summing over
$h$ gives (1). Every escaping path has an odd departure,
so each factor on the right of (1) is strictly above one.

## Shifting the cost

For each $t$ use the least minimizing start $v_n(y,t)$
at $y$. Define
$$
       A_{n,X}(t)=\sum_{y\le X}\frac1{v_n(y,t)+t}.
$$
This is the derivative of $\sum_{y\le X}\ln d_n(y,t)$
away from finitely many ties. The integrated identity
holds by continuity. At $t=1/2$ the two choices in the
first step agree wherever both are available. Thus
$d_1(y,1/2)=2y+1/2$ and
$d_n(y,1/2)=2d_{n-1}(y,1/4)$, since the recurrence
commutes with multiplication of all entries by two.
It follows that
$$
  \ln P_n=\int_0^{1/2} A_{n,3^n}(t)\,dt-
                    \int_0^{1/4} A_{n-1,3^n}(t)\,dt .
$$
At fixed $t$, ignoring the cutoff, the selected starts
decrease by inclusion as the depth grows. A competitor
can always be continued by the same step. The cutoff
eventually includes each fixed start at both depths.
Applying (3) at both depths gives convergence of the
two integrands to $\sum_{v\in S_t}1/(v+t)$ and a uniform
bound. Dominated convergence gives (2).

## The single shift

For $0\le t<1/2$ the starts one and two are selected
at every depth. At zero the cycle paths are uniquely
optimal by the comparison above. At $1/2$ they are
optimal by induction using the first-step tie and
optimality at $1/4$ for the remaining steps. Interpolating
the affine costs of each pair of candidates gives strict
optimality below $1/2$, completing the induction. On
convergence every permanent start therefore belongs to
this cycle since all others eventually enter it.

Fix $t=1/3$. There are no ties since the valuation
at three of $3^{J_n(v)}(3v+1)$ determines $J_n(v)$.
In any other cycle, a minimizing start for a terminal
on the cycle must reach the cycle in bounded time
depending only on the cycle. Indeed minimizing is
equivalent to maximizing the reward less $\ln(1+t/v)$.
The preperiod has bounded reward, the shift term is
bounded, and each lap adds a fixed positive reward.
Comparison with a cycle start bounds the preperiod.
The finitely many sites within that time of the cycle
include one selected at arbitrarily large depths and
therefore at every depth.

On an escaping component fix any label $h$. The supremum
of $F(v)-\ln(1+t/v)$ at that label is positive. Choose
an even member by doubling any member of label $h+1$.
Its first odd site is at most $v/2$, which gives the
strict inequality. Candidates above a fixed positive
threshold must see a bounded site by the uniform
reciprocal tail. The label fixes the time to that site,
leaving only finitely many candidates. The supremum is
therefore attained. Its maximizer is selected at all
sufficiently large depths by subtracting the common
remaining reward, hence at every depth. This proves
the last equivalence since $1/4+1/7=11/28$.
