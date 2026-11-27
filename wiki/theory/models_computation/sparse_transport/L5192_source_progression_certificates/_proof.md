---
name: theory/models_computation/sparse_transport/L5192_source_progression_certificates/_proof
title: "L5192: Source-progressive companion merger certificates \u2014 proof"
desc: "Exact affine rank slopes lift three same-companion mergers to whole positive progressions and preserve the original first-descent clocks."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5192: Source-progressive companion merger certificates — proof

***

## Rank slope on an original progression

At a seed source $n_*$, write
$T^tn_*=(3^{a_t}n_*+c_t)/2^t$, and let
$d_t=v_2(T^tn_*)$, $s_t=v_3(\operatorname{oddpart}(T^tn_*)+1)$.
For $P=3^S2^E$, choose $S>\max s_t$ and
$E>\max(t+d_t)$ over the inspected interval, with extra binary
precision if an endpoint burst exponent must also be fixed.
Then the oddpart increment under $n=n_*+Pu$ is
$3^{a_t+S}2^{E-t-d_t}u$. Both $d_t$ and $s_t$ are fixed, giving

$$
\mathcal R(T^tn)=\mathcal R(T^tn_*)+
 P u\left(\frac23\right)^{s_t}\frac{3^{a_t}}{2^{t+d_t}}.
$$

If seed rank is at least $R_*=n_*+1$ and the displayed slope is
at least one before a clock $\tau$, while seed rank is less than
$R_*$ and the slope is less than one at $\tau$, then $\tau$ is
the first original-rank descent for every nonnegative lift.
A target seed rank below $fR_*$ and slope at most $f$ instead gives
a by-clock certificate below $fR$; it need not preserve earliest time.

## Three complete certificates

| Seed n_* | E | Merger source/companion | First rank descent | Q clocks |
| --- | ---: | --- | ---: | --- |
| 20863945748975899330937675055099 | 119 | 103/101 | 115 | 27/20 |
| 4788529765717368702500859 | 94 | 81/79 | 91 | 23/17 |
| 44837975664222556752183291 | 92 | 85/83 | 87 | 25/15 |

Each seed belongs to L5184's original family. Set $S=5$ in every
row. Exact affine evaluation up to the stated descent gives
$\max s_t=4$, $E\ge t+d_t+1$, pre-descent slope at least one,
and target slope strictly below one. Every pre-descent seed rank is
at least $R_*$, and the target rank is smaller. The retained evidence
reconstructs all these rational coefficients from the three seed
integers; the table alone is not treated as a success certificate.

Companion changes are $3P/4$, and $E\ge t_m+3$, so both merger
words and their endpoint parity remain fixed. Their final affine
coefficients $(a,c)$ are:

| Source a | Source c | Companion a | Companion c |
| ---: | --- | ---: | --- |
| 66 | 196296608357058026200846349842733 | 65 | 20746260571851278551784332474115 |
| 52 | 39507625136449720309320277 | 51 | 3954247885654646219975515 |
| 54 | 374831005773112652899900669 | 53 | 40403825857158108508784179 |

With $m=(3n+11)/4$ and the listed clocks, these are polynomial
identities in the unchanged $n$. In particular the merger holds for
all lifts, without assuming anything about the path after the meeting.
Counting and independently iterating Q gives the displayed quotient
clocks. Their sums are 47, 40 and 40 and bound the signed correction.
Since $n\equiv0\pmod3$, $\mathcal R(m)=(n+5)/2$; its ratio to
$R=n+1$ decreases as $n$ grows. The exact inequalities

$$ 9^g((n_*+5)/2)^8\le8^g(n_*+1)^8 $$

therefore prove L5162 payment on each whole progression.
The evidence also replays five positive lifts independently of the
slope computation.

In the third class the matched chart visits $d=-5,e=39/32$ at
clocks 56/59 and returns to $d=0,e=10$ at 65/63 before merging
at 85/83. Its first own-rank descent is 87. Thus the same prescribed
companion can recover after the displayed deep excursion.

For comparison, 35 further seed exits have by-clock certificates for
rank below $R$ and below $8R/9$. Their evidence fixes
$E\ge\max(t+d_t+k_t+1)$, $k_t=v_2(\operatorname{oddpart}(T^tn)+1)$,
and $S>\max s_t$, and checks the seed and slope at the target.
Those are 35 progressions, not a cover of the complement.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
