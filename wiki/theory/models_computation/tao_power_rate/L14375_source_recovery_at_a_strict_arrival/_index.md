---
name: theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival
desc: |
  At a strict arrival with prescribed time and odd count,
  reveal the exact trajectory after an initial segment.
  The binary and ternary residues of the source give a
  Gaussian transition for recovering that integer. A separate
  resampling test leaves the critical window open.
tags: []
sources: []
id: L14375
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let J_i
  count odd departures before i. Write log=log_2, theta=log 3,
  gamma=1-theta/2. Fix C>0. Uniformly in odd z>0 prime to
  three and integers n,k with abs(k-n/2)<=C sqrt(n), draw
  positive odd x with mass proportional to z/x subject to
  T^n x=z, J_n=k, T^i x>2^((n-i)/128)z for 0<=i<n.
  The total mass before normalization is comparable to
  1/sqrt(n) for large n. There are absolute delta,eta>0
  such that for integers d tending to infinity, d<=delta n,
  1<=a<=d, 0<=b<=d, the following hold. Retain U=T^d x,
  l=J_d and j=J_a. Let M=2^a 3^b, L=log M, R=x mod M,
  Delta=d-theta l-L and Q the number of eligible sources
  with the observed U,l,j,R. Write u_+=max(u,0).
  For t>=6, Pr(log Q<Delta_+-t) <<_C (d+1)2^(-t) and
  Pr(log Q>Delta_++t)+Pr(Q>1, Delta<=-t) <<_C 2^(-t/4).
  For any fixed A>0, log Q=Delta_++O_(A,C)(log(2d))
  simultaneously at all widths outside probability O_(A,C)(d^(-A)).
  In bits H(R given U,l,j)=E min(L,(d-theta l)_+)+O_C(log(2d)),
  also given U alone. Set p=(k-1)/(n-1), mu=1+(d-1)p,
  s=sqrt(p(1-p)(d-1)(n-d)/(n-1)). Both Pr(Q=1) and the
  best probability of guessing x once from U,l,j,R equal
  Phi((L-d+theta mu)/(theta s))+O_C(log^2(2d)/sqrt(d))
  for standard normal cdf Phi. Given U,l,j replace R by
  the initial binary residue of a uniform length a parity word
  starting with one and having j ones, and independent uniform
  trits of length b. The total variation distance of the joint
  laws including U,l,j tends to one for L>=(gamma+epsilon)d
  and to zero for L<=(gamma-epsilon)d for fixed epsilon>0.
  Only the zero limit assumes the finite-place rational Subspace
  Theorem. With probability tending to one over U,l, every
  odd residue modulo M for every a,b<=eta d has at least
  2^(eta d) eligible sources sharing U,l, allowing j to vary.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13794, L13897, L14031]
created: 2026-12-23T00:39:58Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival/_proof|_proof]]: Compare each strict suffix row on a short interval with
its mass in one ternary class. Group the exact observations
before summing errors. Source spacing and a hypergeometric
count give the transition for a single guess.

***

**The exact suffix and two source residues determine the initial
integer with a probability that changes on a square-root scale.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let $J_i(x)$
count the odd departures among the first $i$ steps. Logs are binary,
$\theta=\log 3$, $\gamma=1-\theta/2$. Fix $C>0$. For a positive odd
$z$ prime to three and $|k-n/2|\le C\sqrt n$, give weight $z/x$ to
each positive odd $x$ satisfying
$$
 T^n x=z,\qquad J_n(x)=k,\qquad
 T^i x>2^{(n-i)/128}z\quad(0\le i<n).
$$
The total weight is $\asymp_C n^{-1/2}$ for large $n$. Normalize it
to probability. All estimates are uniform in $z$, even growing
without a height bound.

There are absolute $\delta,\eta>0$. Take $d\to\infty$ with
$d\le\delta n$ and integers $1\le a\le d$, $0\le b\le d$. Observe
$$
 U=T^d x,\qquad l=J_d(x),\qquad j=J_a(x),\qquad
 R=x\bmod M,\qquad M=2^a3^b .
$$
Put $L=\log M$, $\Delta=d-\theta l-L$, and $u_+=\max(u,0)$.
Count by $Q$ all sources of positive weight giving the same
observation. For $t\ge6$,
$$
 \begin{aligned}
 \Pr(\log Q<\Delta_+-t)&\ll_C(d+1)2^{-t},\\
 \Pr(\log Q>\Delta_++t)+\Pr(Q>1,\ \Delta\le-t)&\ll_C2^{-t/4}.
 \end{aligned}                                                    \tag{1}
$$
For fixed $A>0$, with probability $1-O_{A,C}(d^{-A})$ one draw
has $\log Q=\Delta_++O_{A,C}(\log(2d))$ at all widths $a,b$.
The conditional Shannon entropy in bits satisfies
$$
 H(R\mid U,l,j)=\mathbb E\min\{L,(d-\theta l)_+\}
                   +O_C(\log(2d)),                              \tag{2}
$$
also with conditioning on $U$ alone.

Write $p=(k-1)/(n-1)$, $\mu=1+(d-1)p$ and
$s^2=p(1-p)(d-1)(n-d)/(n-1)$. Let $\Phi$ be the standard normal
distribution function. Both $\Pr(Q=1)$ and the best probability
of guessing $x$ once from the observation equal
$$
       \Phi\left(\frac{L-d+\theta\mu}{\theta s}\right)
                  +O_C\left(\frac{\log^2(2d)}{\sqrt d}\right).    \tag{3}
$$

For a separate comparison preserve $U,l,j$. Choose a uniform
length $a$ parity word beginning with one and having $j$ ones.
Take its starting residue modulo $2^a$ and independently choose
a uniform residue modulo $3^b$, including multiples of three.
Combine them into $R'$ modulo $M$. The total variation distance
between the laws of $(U,l,j,R)$ and $(U,l,j,R')$, half their
absolute mass difference summed over outcomes, tends to
$$
 \begin{cases}
  0 & L\le(\gamma-\epsilon)d,\\
  1 & L\ge(\gamma+\epsilon)d
 \end{cases}                                                     \tag{4}
$$
for fixed $\epsilon>0$. The first line assumes the finite-place
rational Subspace Theorem.

With probability tending to one over $U,l$, for every $a,b\le\eta d$
in the stated ranges and every odd residue modulo $2^a3^b$ there
are at least $2^{\eta d}$ eligible sources in that residue with
the same $U,l$. The count $j$ may change with the residue.

## What it says

The terminal and both clocks are fixed before sampling. The
integer $U$ gives every later site and determines $l$ by
subtraction from $k$. In (2) the leading term is
$\min(L,\gamma d)+o(d)$. In (3) the center includes the
shift due to the prescribed $k$.

## What it does not give

The Gaussian law concerns recovery. It leaves the distance
in (4) at critical widths undetermined. All sources satisfy a
strict lower bound relative to the terminal. The many choices
at short widths supply no visitor below a prescribed minimum.

## What was on file and what is new

L13814 counts strict arrivals in prescribed classes with the
clocks summed. L14146 gives a local count for fixed targets
allowing earlier visits, and L14147 gives a uniform strict
lower bound at central clocks. L14091 starts with a forward
density law. L14302 bounds word entropy at a common target
from the bit marginals. Here the exact intermediate integer
is retained when counting the compatible sources and testing
replacement. The comparison covers the ledger and the proofs
on strict arrivals, residue classes and inverse words.

## Standing

Proved, tier 0. The statement combines working arguments on
source residues and recovery. Two separate Astra readers checked
those arguments independently of the card author, one by
derivation and one by testing the estimates and their scope.
The Astra card author derived the row transfer, counting bounds,
normal approximation and lifting argument from the inputs below.
The readings concern the working arguments only.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
supplies the strict integer rows in its proof, section 1,
before the additional condition on excess.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares each ternary class with a complete interval.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
removes the class at time $a$ in the first line of (4). It uses
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with fixed forms in each application. The library records a
statement check against the page image and imports the theorem.
The three corpus inputs are used at tier 0 without rederiving
their proofs.

## How to verify

In the [proof](_proof.md), check that the interval for $U$ has
length independent of $z$. Sum absolute differences at each exact
$U$ before replacing the ternary class weights. Check the spacing
bound in one observed class, the normalization by an odd first
step and the distinction between the Gaussian scale and the exact
variance. The estimates require no finite search.

## Roadmap

The resampling distance in the window $L=\gamma d+O(\sqrt d)$
remains open here.
