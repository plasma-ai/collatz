---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/experiment
desc: |
  Deterministic first-exit experiment with 10,000 disjoint observed
  excursions per class, exact residue features, conditioned block nulls,
  signed correlations, corrected joint information and finite scope.
tags: []
sources: []
created: 2026-10-27T10:28:19Z
updated: 2026-10-27T10:28:19Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/experiment

***

The question is whether finite rising parity bias is detectable in the first
seven repetend layers, after controlling repeated trajectories and selection.
The [construction](_index.md) defines the variables and the remaining
infinite-tail problem. The sample and thresholds below are fixed before the
layer correlations are inspected.

## Selection and effective sample

Seeds have bitlength \(B\in\{40,56\}\). Their exact deterministic generation
is SplitMix64 applied to a counter, with the constants in `evidence/util/sample.cpp`;
the low \(B-1\) bits are used and the leading bit is set. The same unsigned
seed stream is used for each of the three maps in a cell. Negative base-3
seeds implement the positive 3x−1 control by negation.

Burn in for \(B+2\) shortcut steps, which is beyond the signed seed horizon.
Let \(y\) be the starting absolute height, required to be at least 65,536.
Stop at the first subsequent state whose absolute height is at least
\(32y\), or at most \(y/32\), or at the duration cap \(75\) or \(100\).
All comparisons use integers. A climb exits upward first; a descent exits
downward first. Nonexiting paths are censored. These are first-exit excursions,
not endpoint comparisons after exactly 75 or 100 steps.

Retain four classes: positive base-3 climbs, positive base-3 descents,
negative base-3 climbs, and positive base-5 climbs. For each class and each
of the four \((B,\text{cap})\) cells, take the first 2,500 admissible
excursions. Stop a map's screening when all its quotas in that cell are met,
with a ceiling of two million candidates. Descents are not retained for the
two controls, but their counts are recorded.

Reject a path that repeats a state. Also greedily reject a candidate if any
state in its entire observed trace, including burn-in and both endpoints,
occurs in a previously retained trace of the same map. The exclusion set
persists across cells and classes. The Python reconstruction independently
checks that all retained observed traces are disjoint.

This gives 10,000 excursion units per class, not 10,000 independent parity
bits. There are 945,995 measured rows and 2,985,995 distinct observed states
across the retained map-specific traces. The latter count does not include
unobserved future tails: eventual merging is neither tested nor excluded.
Disjoint observed traces are the operational dependence control; statistical
independence of deterministic integer orbits is not asserted.

| Class | Excursions | Measured rows | Odd fraction, approximately | Median duration | Duration range |
|---|---:|---:|---:|---:|---:|
| 3x+1 climbs | 10,000 | 253,549 | 0.761427 | 20 | 9–98 |
| 3x+1 descents | 10,000 | 238,948 | 0.487583 | 20 | 5–99 |
| 3x−1 climbs | 10,000 | 258,260 | 0.759037 | 23 | 9–98 |
| 5x+1 climbs | 10,000 | 195,238 | 0.554257 | 15 | 4–99 |

The actual screening census is below. Up/down/censored count outcomes before
the merger filter; small starts are excluded before excursion selection.
Merger rejections are counted while the relevant quota is still open.
No observed repeated-state path reached the retained-height filter.

| Map | \(B\) | Cap | Screened | Up | Down | Censored | Small | Merged up/down |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3x+1 | 40 | 75 | 95,800 | 2,515 | 91,550 | 1,596 | 139 | 15 / 7 |
| 3x+1 | 40 | 100 | 96,474 | 2,535 | 93,359 | 453 | 127 | 35 / 10 |
| 3x+1 | 56 | 75 | 101,471 | 2,502 | 97,166 | 1,803 | 0 | 2 / 0 |
| 3x+1 | 56 | 100 | 100,389 | 2,501 | 97,443 | 445 | 0 | 1 / 0 |
| 3x−1 | 40 | 75 | 96,934 | 2,511 | 92,583 | 1,689 | 151 | 11 / 0 |
| 3x−1 | 40 | 100 | 100,822 | 2,548 | 97,714 | 423 | 137 | 48 / 0 |
| 3x−1 | 56 | 75 | 99,868 | 2,500 | 95,591 | 1,777 | 0 | 0 / 0 |
| 3x−1 | 56 | 100 | 98,390 | 2,501 | 95,507 | 382 | 0 | 1 / 0 |
| 5x+1 | 40 | 75 | 3,209 | 2,500 | 680 | 29 | 0 | 0 / 0 |
| 5x+1 | 40 | 100 | 3,209 | 2,500 | 702 | 7 | 0 | 0 / 0 |
| 5x+1 | 56 | 75 | 3,224 | 2,500 | 687 | 37 | 0 | 0 / 0 |
| 5x+1 | 56 | 100 | 3,167 | 2,500 | 660 | 7 | 0 | 0 / 0 |

In total 802,957 candidates were screened, and 130 eligible candidates were
rejected for an observed merger. Every exact retained seed and endpoint is
in the 16 tables under `evidence/assets/`.

## Features and nulls

At every measured time, compute \(N_t\) and \(E_t\) from the modular
residues, and \(L_0,\ldots,L_6\) from independent lag masks. The next
orbit bit is used only after these features have been computed. The actual
orbit supplies the past bits that define the construction; this is a causal
predictor, not a claim of independence from past parity.

The signed statistic is
\(c_i=\operatorname{mean}(-1)^{w_t+L_i(t)}\). Also compute plug-in mutual
information in bits between \(w_t\) and the seven-bit layer vector, between
\(w_t\) and \(N_t\bmod2\), and between \(w_t\) and their joint vector.
Bias-corrected information means observed plug-in information minus its mean
under the relevant permutation null. Negative corrected estimates are kept;
they are estimator fluctuations, not negative true information.

There are 199 deterministic permutations for each null. The first shuffles
parity rows within the class, preserving its rising/descending bias. Its
correlation center need not be zero: it reflects both marginal biases.
The second transfers whole parity blocks among excursions with identical
seed band, duration cap, actual duration and odd count. This preserves the
observed selected parity blocks, their internal dependence and their parity
budgets, while breaking their pairing with the layer history. This is the
main conditioning control. The seed for NumPy PCG64 is 17029 plus the class
index, with the exact order of random draws retained in the helper.

For positive climbs all 10,000 blocks can move. The descent, negative-climb
and base-5 classes have respectively 8, 1 and 17 singleton strata; their
movable row fractions exceed 0.996, 0.999 and 0.992 respectively. Results are
also computed separately in all four cells. Excursion bootstrap intervals
resample whole excursion contingency tables rather than individual rows.

Shuffle tail fractions below are finite reference diagnostics. Their usual
probabilistic interpretation would require exchangeability, which is not a
proved property of these deterministic orbit samples. They establish neither
an all-integer law nor an infinite-tail probability statement.

## Results

The following are exact numerators of the signed correlations. Divide each
entry by its class's measured-row count in the first table to recover \(c_i\).

| Class | \(c_0\) numerator | \(c_1\) | \(c_2\) | \(c_3\) | \(c_4\) | \(c_5\) | \(c_6\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3x+1 climbs | −361 | 469 | 49 | −229 | 419 | 355 | −57 |
| 3x+1 descents | −280 | 234 | 176 | 296 | −32 | 190 | 144 |
| 3x−1 climbs | 164 | −540 | 172 | 328 | −170 | −130 | 322 |
| 5x+1 climbs | −32 | 434 | −444 | 108 | 514 | 164 | −228 |

On the negative control, using the forecast \(p_t=1-w_t\) instead of
\(w_t\) negates every signed correlation and leaves each information value
unchanged. Thus that comparison cannot manufacture a sign-sensitive signal.

Information estimates below are rounded approximations, in bits. The
correction uses the conditioned whole-excursion null.

| Class | Raw low-layer information | Corrected low-layer information | Raw carry information | Corrected carry information | Corrected low-plus-carry information |
|---|---:|---:|---:|---:|---:|
| 3x+1 climbs | \(3.4472\times10^{-4}\) | \(-1.6013\times10^{-5}\) | \(1.1353\times10^{-6}\) | \(-1.7125\times10^{-6}\) | \(1.1443\times10^{-5}\) |
| 3x+1 descents | \(4.4467\times10^{-4}\) | \(5.4582\times10^{-5}\) | \(5.8514\times10^{-6}\) | \(9.7344\times10^{-7}\) | \(3.3822\times10^{-5}\) |
| 3x−1 climbs | \(3.6240\times10^{-4}\) | \(9.1936\times10^{-6}\) | \(3.4661\times10^{-6}\) | \(6.2854\times10^{-7}\) | \(5.4456\times10^{-5}\) |
| 5x+1 climbs | \(5.1812\times10^{-4}\) | \(4.1552\times10^{-5}\) | \(8.7173\times10^{-6}\) | \(5.9517\times10^{-6}\) | \(5.7520\times10^{-5}\) |

For positive climbs all seven pooled correlations, joint low-layer
information, carry information and low-plus-carry information lie between
the 2.5th and 97.5th percentiles of both nulls. The smallest two-sided
shuffle tail fraction among the seven correlations is 0.27 for row shuffles
and 0.13 for conditioned block shuffles. For joint low-layer information
these fractions are 0.70 and 0.71. The other classes likewise have no
pooled low-layer or carry signal under these comparisons.

No low-layer fluctuation replicates across the two bands and two caps. For
example, the positive-climb layer-3 cell at \((56,75)\) has a row-shuffle
tail fraction 0.04, but its sign reverses at \((56,100)\), and the pooled
block comparison is 0.47. This isolated cell does not satisfy the stability
criterion. There are many comparisons; it is not treated as a discovery.

The positive-climb excursion-bootstrap correlation half-widths are roughly
0.0024 to 0.0044. Effects substantially smaller than this scale, rarer
integer classes, other layer depths and much longer tails are unresolved.
The duration-cap comparison is a test of this first-exit protocol, not of
all fixed-length stretch definitions.

## Interpretation and verification scope

The stipulated finite survival criterion required a low-layer signal beyond
the null, replicated across ranges and durations, and absent in base 5.
The first requirement fails on the pooled positive-climb sample. Thus this
tested localization heuristic is rejected, without claiming that all digital
approaches fail.

In particular it would be an overstatement to infer that all rising bias is
detectable in the carry alone. It is not. On a positive fixed tail the exact
identity is

\[
 w_t=(N_t\bmod2)\mathbin{\mathrm{XOR}}
       L_0(t)\mathbin{\mathrm{XOR}}\cdots\mathbin{\mathrm{XOR}}L_6(t)
       \mathbin{\mathrm{XOR}}H_t,\qquad
 H_t=\bigoplus_{i\geq7}L_i(t).
\]

This identity leaves joint dependence involving the unresolved high layers.
It does not yield a sign-sensitive restriction on an infinite fixed tail.

The modest validation checked all 800 selected excursions by literal inverse
powers and rational sums before scaling. The broad residue calibration covers
62,889,405 states: nonnegative seeds through one million in base 3, negative
seeds down to −100,000 in base 3, and nonnegative seeds through 100,000 in
base 5, through \(B+2+32\) states per seed. It includes 35,200,064 fixed-tail
and 3,200,000 anti-fixed-tail checks. The arbitrary-word calibration covers
4,094 base/word pairs through length ten, with both signed continuations for
24 further steps. These author checks support the stated construction and
finite experiment only. The existing corpus dictionaries are read for their
statements and failure scopes; their broader proofs and evidence are not
independently audited by this experiment.
