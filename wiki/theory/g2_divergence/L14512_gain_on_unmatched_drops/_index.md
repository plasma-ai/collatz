---
name: theory/g2_divergence/L14512_gain_on_unmatched_drops
desc: |
  On a positive escape, rises halve the part of x+1 prime to
  three. Even after excluding drops whose sources have short
  rational matches at fixed primes, the remaining drops must
  supply positive logarithmic gain in every sufficiently late
  window of 83 times the starting height. A finite bound
  accounts for both endpoints. No upper bound follows.
tags: []
sources:
- Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), Subspace Theorem, p. 741.
id: L14512
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logs and T(2v)=v, T(2v+1)=3v+2 on positive integers. At a
  tested x>32 skip the shortest prefix of length t between 1
  and floor(log x) with 5J-3t<-1, J its odd departure count.
  If none, keep the date and take one step. Test again at
  each landing. Stop on reaching a value at most 32. Between
  successive visited kept dates call an edge a rise if there
  was no skip, a drop otherwise. Write x_i for shortcut states,
  theta=log 3, delta=theta-1, H_i=log(x_i+1), k_i=v_2(x_i+1),
  B_i=theta v_3(x_i+1), U_i=2^(H_i-B_i). Fix a finite prime
  set P containing 2 and 3 and 0<eta<1. A drop from i is
  matched if integers c>0,d have log(c+abs(d))<=rho H_i,
  w=c x_i-d nonzero and sum_(p in P) v_p(w) log p>=eta H_i.
  For a>=0 let G_a sum max(0,a(H_j-H_i)+B_i-B_j) on unmatched
  drops i to j. For every xi>0 there are rho>0 and X>32 such
  that on every completed segment with kept endpoints indexed
  0,N and all states above X, with R rises, simultaneously
  for all a>=0,
  G_a>=(1-a delta)R+a(H_N-H_0)-log U_0+k_N-xi(N+H_0).
  On any fixed escape grouped once on a tail above 32, at
  boundary deadlines from a fixed kept date, for each fixed
  0<=a<1/delta any strict lower rates below 1-a delta per
  rise and (1-a delta)(5-3theta)/(2theta) per shortcut step
  hold eventually for G_a with rho sufficiently small.
  For rho sufficiently small, at every sufficiently late
  shortcut date i on that escape, W=ceil(83H_i), the G_1
  sum on drops with both dates in [i,i+W) exceeds 0.00008W.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13851]
created: 2026-12-24T01:19:00Z
updated: 2026-12-24T01:19:00Z
---

# theory/g2_divergence/L14512_gain_on_unmatched_drops

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14512_gain_on_unmatched_drops/_proof|_proof]]: Follow two displacements to their last occurrences.
Apply a divisibility bound to groups of fixed size, average
over the cuts and keep the binary charge at the last date.

***

**On an escape, even after excluding drops with small rational
matches, every sufficiently late window of length
$\lceil83\log_2(x_i+1)\rceil$ contains complete drops with
total gain above $0.00008$ bits per shortcut step.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary
logarithms and the positive integer shortcut map
$T(2v)=v$, $T(2v+1)=3v+2$. Write $x_i=T^i x_0$ and let $J_i$
count odd departures before date $i$. Put
$$
 \theta=\log 3,\quad \delta=\theta-1,\quad H_i=\log(x_i+1),
 \quad k_i=v_2(x_i+1),\quad B_i=\theta v_3(x_i+1),\quad
 U_i=\frac{x_i+1}{3^{v_3(x_i+1)}}.
$$

At a tested date $i$ with $x_i>32$, look for the first length
$1\le t\le\lfloor\log x_i\rfloor$ with
$$
                  5(J_{i+t}-J_i)-3t<-1.
$$
If there is one, skip these $t$ steps. Otherwise keep $i$ and
take one step. Test again at the landing. Stop on reaching
a value at most $32$. Only visited kept dates are boundaries.
An edge between successive boundaries is a **rise** if it takes
one step without skips and a **drop** if one or more skips
follow the first step.

Fix a finite prime set $P$ containing two and three and
$0<\eta<1$. At parameter $\rho>0$ call a drop from $i$
**matched** if some integers $c>0,d$ satisfy
$$
 \log(c+|d|)\le\rho H_i,\qquad w=cx_i-d\ne0,\qquad
 B_P(w):=\sum_{p\in P}v_p(w)\log p\ge\eta H_i .
$$
Even denominators and unreduced fractions are allowed.
For $a\ge0$ sum the positive changes in $aH-B$,
$$
 G_a=\sum_{i\to j\ {\rm unmatched\ drop}}
             \max\{0,a(H_j-H_i)+B_i-B_j\}.
$$
In particular $G_1$ measures increases in $\log U$.

**Finite segments.** For every $\xi>0$ there exist $\rho>0$
and $X>32$ depending only on $P,\eta,\xi$ with the following
property. Take any completed segment between visited boundaries,
reindex these as $0,N$ and require $x_i>X$ for $0\le i\le N$.
Let $R$ count rises. Simultaneously for all $a\ge0$,
$$
 G_a\ge (1-a\delta)R+a(H_N-H_0)-\log U_0+k_N-\xi(N+H_0).
 \tag{1}
$$
Repeated states are allowed. Every smaller positive $\rho$
also works.

**Escape.** On a fixed orbit tending to infinity, group once
on a tail above $32$. From a fixed boundary to later boundaries
$N$, for fixed $0\le a<1/\delta$, take any
$$
 r<1-a\delta,\qquad
 s<(1-a\delta)\frac{5-3\theta}{2\theta}.
$$
For sufficiently small fixed $\rho>0$, eventually
$G_a>rR$ and $G_a>sN$. The choice of $\rho$ may depend on the
rates, $a,P,\eta$.

**Windows.** For sufficiently small fixed $\rho>0$ depending
only on $P,\eta$, at every sufficiently late shortcut date $i$
on that escape put $W=\lceil83H_i\rceil$. Sum only over drops
whose two dates belong to $[i,i+W)$. Then
$$
                         G_1>0.00008W.                       \tag{2}
$$
The starting date $i$ need not be a boundary.

## What it says

Every rise halves $U$. At $a=1$ the remaining drops must
restore more than any prescribed rate below $2-\log 3$ bits
per rise in aggregate, for a suitably chosen match test.
The window bound discards a drop landing exactly at $i+W$.

## What it does not give

The cutoff is ineffective. There is no uniform claim as
$\eta$ tends to zero, no per-drop lower bound and no assertion
that a single $\rho$ attains the limiting rates. At $a=2$
the coefficient of $R$ in (1) is negative. The estimates
supply no conflicting upper bound or exclusion of escape.

## What was on file and what is new

[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
bounds divisibility of affine combinations near typical
centers on horizons with rare large gains.
[[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|L14341]]
allows short incoming paths there. At duration zero its
coefficient cost is $\log c+\log\max(c,|d|)$ before the error.
Both results allow exceptional centers whose total contribution
to gain would still need control. Here (1) bounds the gain left
after exclusions on every high segment without a frequency
hypothesis. The displacements in the proof can coincide before
the selection of the charges.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research and library pages were searched for unmatched drops,
kept sites and vertices, gain per rise, the score $5J-3t$,
$83H_i$, distinct displacements and rare large gains. This
comparison is internal. No literature search was made.

## Standing

Author-recorded at tier 0 on the stated input. Working notes
on gains after exclusions supplied the estimate and the
last occurrence argument. A Fable reader checked the initial
argument. GPT-family readers examined unrestricted denominators,
the terminal sign and the two window endpoints. These readers
were separate from the card author. Independence from the
writers of the notes is unverified.
The card author derived the block selection, group bound,
telescope and escape consequences from the stated input.
No independent verification record is claimed.

**Dependency roles.** The tier 0
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
bounds the sum of the divisibility charges on odd returns
in Section 3 of the proof. Its input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier (2005), page 741, at infinity
and the primes in $P$, in fixed dimension at most $2K+1$ for
each fixed group size $K$. The library records the statement
as checked against the page image. The proof of that theorem
is imported. All three conclusions use this input.

## How to verify

In the [proof](_proof.md), check the suffix scores inside a
drop and the valuation identity for a repeated displacement.
Count a maximum only once when both labels at the first date
represent $-1$. Verify the cost of the first group separately
from the average over cuts. Follow the two possible uses of
the terminal label before taking positive parts. The final
window comparison uses only integer powers and rational
arithmetic after (1).

## Roadmap

An exclusion of escape by (2) would require an opposing upper
bound for the same match parameters on some arbitrarily late
windows of each putative escape.
