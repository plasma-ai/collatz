---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/two_adic_models
title: "Paired probability models and unrestricted clocks"
desc: "A rigorous biased two-adic merger bound leaves ordinary sources exceptional, while sparse affine hits constrain weighted clocks without equating growth rates."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Paired probability models and unrestricted clocks

***

The [ordinary supplier](_index.md) concerns one fixed positive integer
and one of its fixed paid companions. A probability statement about
formal parity sources needs an additional arithmetic bridge before it
can constrain those integers. The results here have author standing.

## The output clock cannot be discarded

For two actual divergent positive-three orbits with finite positive
shifted completions, write $P_x(t)=3^{O_x(t)}/2^t$ and
$H_x(t)=(x_t+1)/P_x(t)$, and analogously for $y$.
At a hit $y_s=ax_t+b$, set $\beta=b+1-a$. Then

$$
P_y(s)H_y(s)=aP_x(t)H_x(t)+\beta.
$$

A finite positive rational palette at cofinal hits therefore gives

$$
(O_y(s)-O_x(t))\log3-(s-t)\log2=O(1). \tag{1}
$$

On a subsequence fixing $(a,b)$, the left side tends to
$\log(aK_n/K_m)$. Equation (1) does not bound $s-t$ or equate the
two odd densities. The [prescribed-label calculation](canonical_carries.md)
does force bounded lag for canonical rows, by valuations; arbitrary
noncanonical hits do not have that hypothesis.

For a growth-only control, put $x_t=2^{t+2}$,
$y_{2t}=2^{t+2}+1$, and $y_{2t+1}=3\,2^{t+2}+1$.
Palette $\{(1,1)\}$ gives hits at $s=2t$, although the per-step
logarithmic rates are $\log2$ and $(\log2)/2$. Both sequences have
distinct, disjoint values, so one deterministic map can realize them.
They are not Collatz orbits. They isolate the missing clock premise,
without refuting an additional Collatz-specific rigidity theorem.

Consequently a discrepancy walk observed only at $s=t-1$ cannot
settle the unrestricted-clock sparse supplier in
[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336]].
The bounded-mean hypotheses of the full-bridge consumer also cannot be
silently added to that sparse supplier.

## What the biased model does prove

[[theory/g2_divergence/L9341_biased_pair_merger_bound/_index|L9341]]
constructs the two-adic source with first input parity one and remaining
independent Bernoulli($p$) parities, $1/2<p<1$. For $m=(n-1)/2$,
the canonical lag-one row has slope $q^{-K}$, where
$K=O_x(s+1)-O_y(s)$ starts at one. At predictable active times,
$\Delta K=2e-1$; at other times it is zero. The stopped martingale
$((1-p)/p)^K$ bounds the probability of reaching zero by $(1-p)/p$.

Outside a countable rational set, a merger at any two clocks requires
this zero hit. A nonidentity affine equality would instead pin one
rational source. All rational sources, including all ordinary integers,
have probability zero in this model. Thus the theorem supplies no
individual ordinary-source exclusion. Signed three and positive five
obey precisely the same proof.

There is no uniform early-merger cutoff even for coefficient identities.
For positive three, arbitrarily long prefixes $1^{r+1}00$ reach the
identity row. After the initial and subsequent $r$ ones the row stays
$A=1/3$, $B=-2/3$; the next two zero input letters give
$(A,B)=(1/3,-1/3)$ and then $(1,0)$.
Each cylinder has conditional probability $p^r(1-p)^2>0$.

Exact enumeration through twelve additional input letters gives:

| map | minimal identity prefixes | unmerged leaves | mass at $p=1/2$ | mass at $p=3/4$ |
| --- | --- | --- | --- | --- |
| positive three | 55 | 1939 | $2157/4096$ | $4048675/16777216$ |
| signed three | 88 | 3241 | $855/4096$ | $937083/16777216$ |
| positive five | 2 | 4094 | $1/2048$ | $81/8388608$ |

These count lag-one coefficient identities. They do not count all
pointwise mergers of ordinary sources. The evidence also retains the
exact rational masses at $p=631/1000$ and checks actual ordinary lifts
of every enumerated identity cylinder.

## A prescribed finite bias ends at its chosen horizon

Choose the least ordinary residue for 256 prescribed input parities,
then continue that same source without choosing additional source bits.
With 24 sources per row and fixed seed 41, the positive-three controls
give the following exact counts of odd states, each out of 6144:

| prescribed $p$ | input positions $0$ through $255$ | input positions $256$ through $511$ | half-source positions $256$ through $511$ |
| --- | --- | --- | --- |
| $1/2$ | 3079 | 3024 | 3035 |
| $6309/10000$ | 3893 | 3081 | 3039 |
| $3/4$ | 4631 | 3124 | 3082 |

Across the 24 sources only 27, 24 and 16 of the prescribed positions,
respectively, lie at or after the actual source bit boundary. The signed
and quinary controls use the same finite procedure. This diagnoses the
domain of the experiment; it proves no eventual parity law for an integer.
All tested fixed-source canonical row recurrences are checked exactly.

There is a separate coasting issue. Finite completion and
$\log x_t/t\to0$ along cuts imply $O_x(t)/t\to\log_3 2$ along those
cuts. A fixed Bernoulli bias strictly greater than $\log_3 2$ has a
positive exponential multiplier rate and does not model that regime.
The rigorous model theorem and these finite tests therefore cannot be
used as a reason to close the ordinary-source construction.

The [evidence driver](evidence/_index.md) runs the literal paired
transducer and boundary tests in `util/paired_models.py` and
`util/boundary_models.py`. No private input or cached output is consumed.
