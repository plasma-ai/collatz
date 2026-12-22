---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/receivers
title: "Six receiver precisions and their score hypotheses"
desc: |
  The forecasts must hold on every extension of an accepted residue.
  The choice of binary cuts depends on the preparation.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T20:10:44Z
---

# Six receiver precisions and their score hypotheses

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The [variance proof](variance.md) and the [six-state proof](six.md)
allow six precisions
$$
 \mathcal Q=\{2230,2260,2280,2300,2340,2400\}.
$$
A receiver can use a different precision on each path. The
starting bounds below and the counting hypotheses must use the
**same six sets**. They replace the shifted fine ledger and
the local lift laws used in the two earliest proofs.

For the [eighteen-class comparison](eighteen.md), take the
union of two tests at each $q$. Use hypothesis 1 separately for
each, replacing the constants, projection and threshold as
specified there. Use hypothesis 2 on the entire union, with the
shorter pack for timed exponent $42802$. Keep hypothesis 3.
Both tests use the [revised calendar](early.md).

## Hypotheses

Use the native address $23967703934892055739\bmod 3^{41}$.
For each $q\in\mathcal Q$ assume a real score $U_q$ on its
extensions to $q$ trits. Set $F_q=\{U_q\ge s_q\}$ inside
that address, with the thresholds specified below.

1. Give the extensions uniform probability and let $y$ retain
   the first 600 trits. Assume
   $U_q=M(y)+X'+R'$, $\mathbb E[X'\mid y]=0$,
   $\|X'\|_2\le\sigma=.041750169$, $\|R'\|_1\le\eta=3\cdot10^{-9}$,
   $M\le A_0$ and $\mathbb E M\ge m_0$. Only these bounds are needed
   for each precision, with no independence across precisions.
2. For every $t\ge1024$ whose residue belongs to any $F_q$,
   assume the applicable [counting hypothesis](inputs.md).
   For timed exponent $49132$ assume the [shorter pack](deadline.md).
   For $97619$ assume the earlier pack and its count under
   the original clock condition. For density use the prefix
   shape and central mass. Equivalently take $F$ there to be the
   union of all 2400-trit extensions of the $F_q$. A bound for
   most extensions would not suffice.
3. Use the [translated cube inequality](inputs.md), the initial
   114-mark support and the two-word correction (1) of the
   [address argument](address.md), and the
   [111-mark patch](quantiles.md). The four-mark extension of
   the patch, the other support counts and the subsequent transfers
   are proved here. The [capacity argument](near.md) is local.

## Where the estimates come from

The [1028-bit preparation](native.md) keeps 450 through 519
marks and has scaled mass at least $8.475$. Its moment and
variation estimates use the cited signed profile, renewal and
spectral laws. The [456-trit test](coarse.md) changes the
preparation and redoes the spectral estimate. The [calendar
argument](early.md) accounts for the thresholds $4.755$ and
$4.352$ by bounding the initial losses and returning to the
power induction. The earlier
[offer at the score threshold 5.765](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean)
alone would not supply either threshold.

The [terminal comparison](deadline.md) explains the passage to
the two counting inputs. This chain uses the external analytic
laws for the indicated seed families and calendar. L14009 states
the implication from hypotheses 1 through 3 so that the finite
comparison can be checked separately.

## Exact constants

Put $K=3\cdot2^{65}$, $a=8.2/8.475$, $c=2^{-67}$,
$r=.88521066643466$, $m_0=r(8.2-4\cdot10^{-10})$.
For a fair binomial $B_j$ on $j$ trials write
$$
 p(h,i)=\Pr(B_{4223-h}\ge2044-i)-\Pr(B_{4087-h}\ge2044-i).
$$
The cap is
$$
 A_0=arK(c+3^{600}2^{-1028})\sum_{i=450}^{519}p(1028,i).
$$
For the 117 integers $w$ in [the forecast table](evidence/assets/forecast.txt)
put $j_w=\max(1,w\bmod2^{16})$, $d_w=\lfloor w/2^{16}\rfloor$
and
$$
 V(t)=2^{-48}\left(43356614239+\sum_{w:j_w>t}d_w\right).
$$
Count repeated entries separately. The table is the sequence of
least-significant-first 64-bit fields of `record` in
[ForecastHit](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastHit.lean).

Let $D_j(u,v,h)$ denote $K(c+2^{-j}+3^v2^{-h})$ times the
sum of $p(h,i)$ from $2044-(4223-h)$ through $2043$, replacing
each summand by $\min(p(h,i),V(u-i))$ when
$100(2044-i)\le67(u-i)$. Here the subscript on $D$ denotes
an offset precision, separate from the binomial notation above.
Set $s_q=a(4.755+v_q)$.

- Take $v_{2400}=0$ and $v_q=D_{80}(q,2400,3881)$ for
  $q=2280,2300,2340$.
- For $q=2230,2260$ take $n=2320,2330$ respectively,
  $h=77+\lfloor n\log_2 3\rfloor$ and $\beta=.19\cdot.190096599398$.
  The final projection at 2276 trits can still vary. The two cuts give
$$
 v_q=(1-\beta)D_{79}(q,n,h)+\beta D_{79}(2276,n,h)
           +D_{79}(n,2400,3881).
$$
Indeed, writing $P_j$ for conditional averaging with $j$ trits
fixed, the difference between the score and its $q$-trit projection
before scaling is
$(1-P_q)L-\beta(P_{2276}-P_q)L$ for the underlying forecast $L$.
The earlier projections at 2044 and 2156 disappear. Split the
remaining expression into $(1-P_n)L$, $(1-\beta)(P_n-P_q)L$
and $\beta(P_n-P_{2276})L$. This explains the three terms
in the hypothesis.

## From the moments to nested sets

Write $f=\Pr(U_q<s_q\mid y)$ and $p_b=\Pr(f\le 2^{-b})$.
On the complement of this last event the failure indicator $Z$
has $\mathbb E[(Z/f-1)^2\mid y]=1/f-1<2^b-1$. By centering,
$$
 M-s_q\le-\mathbb E[X'(Z/f-1)\mid y]+2^b\mathbb E[|R'|\mid y].
$$
Apply Cauchy–Schwarz on the complement and use
$\sqrt{1-p_b}\le1-p_b/2$. On the event itself use $M\le A_0$.
For $w_b=(\lfloor10^{12}\sqrt{2^b-1}\rfloor+1)10^{-12}$ this gives
$$
 p_b\ge\frac{m_0-s_q-\sigma w_b-2^b\eta}{A_0-s_q-\sigma w_b/2}
$$
whenever the numerator is positive. The denominator then exceeds
the numerator since $A_0>m_0$. The [receiver calculation](evidence/util/receivers.py)
uses $1\le b\le15$ up to the last positive numerator.
The [variance tests](growth.md) apply to the corresponding sets
of 600-trit classes. A separate [quantile estimate](quantiles.md)
uses the same moments on all classes at once.
