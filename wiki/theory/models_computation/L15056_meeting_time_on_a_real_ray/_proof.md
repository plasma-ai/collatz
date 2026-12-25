---
name: theory/models_computation/L15056_meeting_time_on_a_real_ray/_proof
desc: |
  In the walk continued with fair bits the mean wait
  at d is at most 7+2v_2(d). Sum using expected visits.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15056_meeting_time_on_a_real_ray/_proof

***

For [[theory/models_computation/L15056_meeting_time_on_a_real_ray/_index|L15056]]
## The embedded walk

Condition on the initial error $r=y-[y]$. The integer part
$[y]$ is uniform modulo $2^s$, up to null endpoints.
On a fixed parity class, adding two to $[y]$ shifts the
next nearest integer by one or three. The new error is
determined by $r$ and the bit. Induction gives independent
fair parities for the lower point for $s$ steps. Continue
this error recursion thereafter with fresh fair bits.

When the upper point is $K=3^d$ times the lower, the
difference between its nearest integer and $K$ times
the lower nearest integer is $n=[Kr]$, with $r$ the
current lower error. Thus if $d>0$ and $n$ is odd the
gap changes by a fair sign. With even $n$ it stays.
At $d=0$ the two points agree forever.

## The wait

Set $t=2+v_2(d)$. The unordered pair of valuations of
$K-1,K+1$ is $\{1,t\}$. This holds modulo eight for odd $d$ and each
doubling raises the larger valuation by one.
Put $u=v_2(n)$, allowing infinity. At $u>0$ the next
$n$ equals $n/2$ on the even bit. On the odd bit it is
$$
              (3n+\epsilon K-\eta)/2
$$
with $\epsilon,\eta\in\{-1,1\}$, since both errors
$e$ move to $(3e\pm1)/2$. The correction has valuation
one or $t$. At $u>t$ the odd bit therefore brings $u$
below $t$. At equality the even bit does so.
Below $t$ and above one either bit decreases $u$.
The mean time to reach $u\le1$ is at most $2+(t-2)=t$.
At $u=1$ the even bit gives zero. Repeating from any
failure and including the step out of $u=0$, the mean
wait for a change of gap is at most $2(t+1)+1$.

## Stopping the gap

Consequently the successive changes give simple symmetric
walk from $h$, absorbed at zero. At most $s$ changes
occur before the observation. By reflection the probability
of surviving $s$ walk steps equals $\Pr(-h<S_s\le h)$
for the sum of $s$ independent fair signs. On the allowed
parity in $[-\sqrt{s},\sqrt{s}]$ each atom has order
$1/\sqrt{s}$ by Stirling's bounds. This gives the lower
bound.

For the upper bound take $h<D=\lceil\sqrt{s}\rceil$,
the remaining case being immediate. Stop on hitting zero
or $D$. The chance of hitting $D$ first is $h/D$.
Each internal level $d$ is visited with probability at
most $\min(1,h/d)$. At each visit the chance of hitting
zero before returning is $1/(2d)$. Thus the expected
number of visits is at most $2h$. Weight by the conditional
mean waits and sum over $d<D$. Since
$\sum_{1\le d<D}v_2(d)\le D$, the expected original time to
stop is $O(hD)$. Add the chance of reaching $D$ to the
Markov bound $O(hD/s)$ for not stopping by time $s$.
