---
name: theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance
desc: |
  At a prescribed odd count, one tail of the first
  entrance time detects the full order of the largest
  relative error on the record of visits.
tags: []
sources: []
id: L14101
statement: |
  Compare the L14031 integer walk at odd positive units u
  with strict arrival rows of duration l and central odd
  count j as in L14099. Write h=log2(X/u) growing, h=o(l),
  d=2j-l, gamma=1-log2(3)/2. Among tests of walk probability
  at least exp(-B), 1<=B<=h, the largest relative error is
  of order min(1,(hB+|d|sqrt(hB))/l) for the visit record
  through height 2X. One tail of first entrance to [1,X]
  attains this order. So do tests of floor(h) inverse bits.
  If B grows, B=o(h), hB/l tends to t positive finite and
  d/sqrt(l) tends to a, the maximum error tends to the maximum
  of |exp(-aq-q^2/2)-1| on |q|<=sqrt(2ct). Here c=1/gamma
  for the record or first entrance, c=1 for the bits.
  Without prescribing j the error is O(l^(-8)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14031, L14099]
created: 2026-12-18T06:32:46Z
updated: 2026-12-18T06:37:44Z
---

# theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance/_proof|_proof]]: Compare the likelihood at a cut with a Gaussian ratio.
Restart the integer walk to force a change of count.
A minimum up to the next cut gives the entrance test.

***

**In the limit (2), one deadline for entering the interval
at the given level detects as much relative error as the
entire record of visits.**

## Statement

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ and binary logs.
Fix an odd positive terminal $u$ prime to three, allowed to vary.
Write $v_i=T^{l-i}x$ for $0\le i\le l$ on paths ending at
$v_0=u$. Keep the strict arrivals of
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|L14099]],
so $v_i>2^{i/128}u$ for all positive $i$. Weight them by $u/x$
and normalize. Call this law $P_0$. For $P$ prescribe also $j$
odd departures in the $l$ steps before normalizing, where
$|d|\le A\sqrt l$ for fixed $A$ and $d=2j-l$.

Compare with the integer walk $Q$ from $u$ in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 §1]]
on complete blocks, before testing nonnegative excess. It has
$T v_i=v_{i-1}$ and the same strictness at every positive date.

Put $h=\log(X/u)\to\infty$, $h=o(l)$. Consider three families
of tests $E$.

* Observe all dates $i$ and values $v_i\le2X$ and apply any
  test to that record.
* Use only $L_X=\max\{i:v_i\le X\}$. Test $L_X<n$ or $L_X\ge n$
  for a single chosen $1\le n\le l$. The second test asks
  whether $x$ visits $[1,X]$ by forward date $l-n$, including
  time zero.
* Observe just the bits $v_i\bmod2$ for
  $1\le i\le\lfloor h\rfloor$ and apply any test to these bits.

Strictness bounds the record length in inverse time by
$\lceil128(h+1)\rceil$ under either law. The terminal is known.

### Largest relative error

For each family separately, uniformly in $u$ and $1\le B\le h$,
$$
 \Delta=\sup_{Q(E)\ge e^{-B}}
    \left|\frac{P(E)}{Q(E)}-1\right|
 \asymp_A \min\left(1,\frac{hB+|d|\sqrt{hB}}{l}\right).           \tag{1}
$$
With $P_0$ in place of $P$ the supremum is $O(l^{-8})$.
At $B=h$ the tests include every event of positive walk
probability in the family, for all sufficiently large $h$.
Thus for prescribed central counts the error on all such tests
tends uniformly to zero exactly when $h=o(\sqrt l)$.

### Limit at a moving probability cutoff

Suppose $B\to\infty$, $B=o(h)$, $hB/l\to t\in(0,\infty)$
and $d/\sqrt l\to a$. Put $\gamma=1-(\log 3)/2$. Then
$$
 \Delta\longrightarrow
   \max_{|q|\le\sqrt{2ct}}\left|\exp(-a q-q^2/2)-1\right|,       \tag{2}
$$
where $c=1/\gamma$ for the record or one entrance test and
$c=1$ for the bits. In particular at $a=0$ the two limits are
$1-e^{-t/\gamma}$ and $1-e^{-t}$ respectively.

## What it says

The test may depend on the count and probability cutoff.
The comparison for a single entrance deadline has the same
order in (1) and the same limit in (2) as the comparison
using the whole record. Observing the first inverse bits
alone changes the limiting constant.

## What it does not give

This comparison of weighted arrivals gives no bound for
the time to descend from a given starting integer. The test
need not detect a specified skipped band.

## What was on file and what is new

The comparison covers the ledger and the proofs on strict
arrivals, critical inverse sections and skipped bands.
[[theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_index|L14100]]
compares avoidance with a fair walk at a shrinking gap.
Here the reference is the integer walk itself. Prescribing
the count changes even the law of first entrance. The proof
adapts the exponential block argument of
[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_proof|L14095 §1]]
to integers and proves the matching lower bound by choosing
a deadline while keeping the level unchanged.

## Standing

Proved, tier 0, recorded by the author.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
supplies the integer walk, the signed convolution and the
martingale at cuts. L14099 specifies the finite arrival rows.

## How to verify

Check the likelihood after discarding late cuts in (6).
In (9) choose the group length before fixing the minimum
probability budget. In the last step of (2) approach boundary
maxima from inside the interval to preserve the probability
cutoff.

## Roadmap

- [x] Compare all three observations at a common cutoff.
- [ ] Independent adversarial verification for tier 1.
