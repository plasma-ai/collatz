---
name: theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration
desc: |
  At every duration above the entropy threshold
  the minimum count of strict arrivals over
  positive odd targets prime to three has the
  exponential rate of the mean without the
  strictness test. This determines the largest
  minimum duration to first order.
tags: []
sources: []
id: L13848
statement: |
  Use binary logs. Put theta=log 3 and let
  s_*>1 solve s_* H_2(1/s_*)=theta.
  For odd positive y prime to three let A(n,h,y)
  count positive odd x prime to three reaching y
  at the nth odd return with h shortcut steps
  and T^i x>2^((h-i)/128)y for every 0<=i<h.
  For n tending to infinity and integer h with
  h/n tending to any fixed finite s>s_*,
  log(min_y A(n,h,y))/n tends to s H_2(1/s)-theta.
  The maximum over y of the minimum duration
  divided by n tends to s_* for strict arrivals,
  for arbitrary arrivals from odd units and for
  arbitrary arrivals from all positive odds.
  If every odd x reaching one admits by C log x+O(1)
  odd returns a positive odd competitor with the same
  endpoint and odd length but strictly shorter duration,
  then C>=1/(s_*-theta).
  Assume the finite-place rational Subspace Theorem.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13840, L13847]
created: 2026-12-13T17:29:40Z
updated: 2026-12-17T10:56:32Z
---

# theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|_proof]]: Read more trits than the number of inverse
gaps. This gives a biased law equivalent to
Haar measure on units. Transfer the large
lists to all terminals and adjust both ends
for strictness and duration.

***

**Every eligible target admits a strict arrival at each
sufficiently large odd length with any prescribed duration
of fixed slope above the entropy threshold.** The least
number of such arrivals has a sharp exponential rate.

## Statement

Use binary logarithms, $\theta=\log 3$ and binary
entropy $H_2$. Put
$$
        g(s)=s H_2(1/s),\qquad g(s_*)=\theta,\quad s_*>1 .
$$
The root is unique since $g$ increases from zero to
infinity on $[1,\infty)$. Use the shortcut
$T(2x)=x,T(2x+1)=3x+2$ and its odd return $S$.
For odd positive $x$ let $G_n(x)$ be the number of
shortcut steps to $S^n x$, namely the sum of
$v_2(3S^i x+1)$ for $0\le i<n$.

Call a positive odd integer prime to three a unit.
For each unit $y$ let $A(n,h,y)$ count units $x$
with $S^n x=y$, $G_n(x)=h$ and
$$
         T^i x>2^{(h-i)/128} y \qquad(0\le i<h).
$$
Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
If $n\to\infty$ and $h/n\to s$ for integers $h$ and
fixed finite $s>s_*$, then
$$
       \boxed{\displaystyle
       \lim_n n^{-1}\log\min_y A(n,h,y)=g(s)-\theta .}          \tag{1}
$$
In particular the minimum is eventually positive.

Let $m_n(y)$ be the minimum duration at odd length
$n$ into $y$. Use either the strict paths just counted,
all paths from units, or all paths from positive odds.
Then in each convention
$$
                  \lim_n n^{-1}\max_y m_n(y)=s_* .             \tag{2}
$$

For odd positive $x$ let $L(x)$ be the first $n\ge1$
such that some odd positive $w$ satisfies
$S^n w=S^n x$ and $G_n(w)<G_n(x)$, with infinity
if no such $n$ exists. Then
$$
 L(x)\le C\log x+O(1)\quad\text{on all odd visitors to one}
 \quad\Longrightarrow\quad C\ge1/(s_*-\theta).                \tag{3}
$$

## What it does not give

The limit in (2) is for the maximum over terminals.
A particular trajectory can already have smaller
duration than the uniform guarantee. No shortening
at a fixed exceptional input follows from (2).

## Comparison

[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] treats strict arrivals with harmonic
weights near the fair duration. Here the duration is
prescribed all the way down to any fixed slope above
the threshold, and each path counts once. The comparison
covers strict arrivals, minimum durations, trit classes
and inverse counts in the ledger, theory, research
and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]] supplies the entropy of a whole endpoint
on a progression. This is where the arithmetic
hypothesis enters. [[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|L13847]] transfers a mean
over unit classes to the worst terminal for a finite
list of inverse blocks.

For $20/11\le s\le19/4$, the
[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|comparison of digit errors at two depths]]
gives an elementary proof of equivalence to Haar measure
for geometric gaps of mean $s$. It replaces the entropy
argument in Sections 2–3 for those auxiliary means.

## How to verify

Check the extra trits after conditioning on duration,
the positive density of the biased ternary law, and
the cost of exceptional blocks. Verify both end
adjustments on the actual positive integer, including
the strict inequalities at every intervening state.

## Roadmap

- [x] Determine the worst minimum duration to first order.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine the size of the error at the threshold.
