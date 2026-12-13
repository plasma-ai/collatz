---
name: theory/models_computation/tao_power_rate/L13831_arc_counts_at_binary_frequencies
desc: |
  A finite mean square at binary frequencies detects
  escape and counts the total period of extra odd cycles.
  A lower bound allows depth and frequency cutoff to
  increase independently.
tags: []
sources: []
id: L13831
statement: |
  At depth n+1 use the maximizing units and ratios of
  L13830. For each unit target v>1 below 2 times 3^(n+2)
  with maximizing source x take the arc from log_2 x to
  log_2(x R_n(v)) modulo one. For the multiplicity f_n
  let A_n(K) average |2 pi k times its Fourier coefficient
  at k|^2 over 1<=k<=K. If p sums the least odd periods
  of all cycles except one, with infinity for any escape,
  then lim_K lim_n A_n(K)=2p. For an absolute c>0 the
  joint lower limit lies between c p and 2p. In particular
  a vanishing sequence with n,K both tending to infinity
  exists iff every positive integer reaches one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13828, L13830]
created: 2026-12-13T10:09:23Z
updated: 2026-12-13T10:10:33Z
---

# theory/models_computation/tao_power_rate/L13831_arc_counts_at_binary_frequencies

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13831_arc_counts_at_binary_frequencies/_proof|_proof]]: Distinct jumps give the finite count. Dense families
force large multiplicities. A local smoothing estimate
then charges a fixed cost for each passage through a
half integer at a single frequency cutoff.

***

**The mean square of a finite sum detects the total
period of extra cycles. Escape forces divergence even
when both cutoffs grow together.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers.
Use the odd return $S$ and the maxima, ratios and
target representatives of
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830]].
For $v\in V_{n+1}$ with $v>1$ let $x=x_{n+1}(v)$.
On the unit circle $\mathbb R/\mathbb Z$ project
the interval
$$
        [\log_2 x,\ \log_2(xR_n(v))).
$$
Let $f_n$ count these arcs with multiplicity. For
an integrable function $u$ on this circle put
$$
 \widehat u(k)=\int_0^1 u(t)e^{-2\pi i kt}\,dt,\qquad
 A_u(K)=\frac1K\sum_{k=1}^K |2\pi k\widehat u(k)|^2.
$$
Write $A_n(K)=A_{f_n}(K)$. The factor inside the
absolute value, up to multiplication by $i$, is a
sum over the specified targets. With $s=2\pi i k/\ln 2$,
$$
     2\pi i k\widehat f_n(k)
         =\sum_{v\in V_{n+1},\ v>1}
                \big(x^{-s}-(xR_n(v))^{-s}\big).              \tag{1}
$$

Let $p$ be the sum of the least periods under $S$ of
all positive odd cycles except the one at one. Set
$p=\infty$ if any orbit escapes. Then
$$
 \begin{split}
   \lim_{K\to\infty}\lim_{n\to\infty}A_n(K)&=2p,\\
   c p\le\liminf_{n,K\to\infty}A_n(K)&\le2p
 \end{split}                                                   \tag{2}
$$
for an absolute $c>0$. The joint lower limit is the
limit of the infimum over $n,K\ge N$ as $N\to\infty$.

## What it says

A bounded sequence with both cutoffs tending to infinity
exists exactly when there is no escape and there are only
finitely many extra cycles. A sequence tending to zero
with both cutoffs tending to infinity exists exactly
when every positive integer reaches one.

## What it does not give

There is no proof here of boundedness along such a
sequence. At fixed $n$ the limit as $K\to\infty$ is
$2(2\cdot3^{n+1}-1)$ regardless of convergence.

## Comparison

L13830 sums the lengths before projection. At nonzero
integer frequencies the signs of both endpoints matter.
The search covered Fourier counts of arcs, jumps and
multiplicities, binary frequencies, meeting ratios and
permanent maximizers in the ledger, theory, research
and library.

## Standing

Proved, tier 0, recorded by Plasma AI. L13828 identifies
the permanent sources. L13830 supplies the short interval
bound for their finite approximations.

## How to verify

Keep the terminal one out of the sum. Check both
valuations in the count of distinct endpoints.
For the joint lower bound, check that only the starting
points need a spacing estimate. Count passages through
a half integer at the chosen frequency cutoff.

## Roadmap

- [x] Detect an unbounded count with a finite mean square.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove vanishing on one sequence with both cutoffs growing.
