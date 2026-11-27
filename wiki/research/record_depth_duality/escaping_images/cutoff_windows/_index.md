---
name: research/record_depth_duality/escaping_images/cutoff_windows
desc: "A cofinal first-passage route to boundedness, exact maximum-class cutoff compression, narrow-window depth and scoped local charge obstructions."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-10-28T14:54:46Z
---

# research/record_depth_duality/escaping_images/cutoff_windows

[[research/record_depth_duality/escaping_images/_index|..]]

[[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|evidence/]]: Recompute exact cutoff envelopes, maximum classes, narrow cylinders and native counterexamples, with complete three-map dyadic censuses.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|boundedness
of every positive integer shortcut Collatz orbit]]. The first-passage route
uses selected cutoffs of the same fixed orbit. It supplements the
[[research/record_depth_duality/escaping_images/dyadic_comparison|signed dyadic
depth route]]; no equivalence or strict-weakness theorem is claimed.

## Complete conditional sketch

Let $H(Y)$ be the maximum first exit time from positive integers below $Y$,
over sources that eventually exit; put $H=0$ when none exits.

1. **Proved interface.** A divergent prescribed source has
   $n_x(Y)\le H(Y)$ for every cutoff above it.
2. **Open cutoff supplier.** Prove the
   [[theory/models_computation/L9562_cofinal_logarithmic_escape/_index|cofinal
   logarithmic bound LI$(C)$]] for some useful constant $C$: unbounded
   cutoffs satisfy $H(Y)\le C\log_2Y$. A uniform all-cutoff bound, the
   image-pressure hypothesis, or the signed dyadic deficit budget is
   sufficient, but none is proved.
3. **Proved rate consumer.**
   [[theory/models_computation/L9559_cofinal_escape_fast_consumer/_index|L9559]]
   forces $x_n\ge2^{n/C}$ infinitely often on every divergent orbit.
4. **Open matching FAST.** Prove LR$_{\rm dist}(p,\beta)$ for some
   $\beta>0$ and $0\le p<1$ with $p<(1+1/C)/\log_2 3$: every
   sufficiently long native distinct prefix from $0<x<2^m$ with at least
   $pm$ odd inputs has $x\ge2^{\beta m}$.
   [[theory/models_computation/L9551_distinct_residue_fast/_index|L9551]]
   then excludes the forced rate. This is a conditional proof of the target,
   with both uniform hypotheses open.

The selected cutoffs are shared bounds on actual first passages, not choices
of a different CRT lift. Whether LI has strict logical weakness relative to
boundedness is unknown here. A logarithmic narrow-window bound also does not
bound cycle widths or imply finitely many cycles.

## Exact bad-cutoff compression

At an integer cap $N$ let $P_N(x)=\min(N,\sup_jT^j(x))$ and
$A_{m,N}(x)=\min(N,\max_{j\le m}T^j(x))$ for $1\le x<N$.
For each nonempty maximum class put
$b_{m,N}(P)=\min_{P_N(x)=P}A_{m,N}(x)$.
[[theory/models_computation/L9560_maximum_class_cutoff_union/_index|L9560]]
proves the exact formulas

$$\{Y\in\mathbb Z:2\le Y\le N,\ H(Y)>m\}
=\bigcup_P(b_{m,N}(P),P]\cap\mathbb Z,$$

and the finite-tail alternative

$$\bigcup_{1\le u<N}
\left(\max_{0\le j\le m}T^j(u),T^{m+1}(u)\right]
\cap[2,N]\cap\mathbb Z.$$

Minimizing active-class witnesses have disjoint, distinct prefixes, so
$(m+1)\#\{P:b_{m,N}(P)<P\}\le N-1$. The cap class $P=N$ must
remain: it includes every divergent prescribed orbit at sufficiently large
caps. If $b_{m,N}(N)\le N/2$, that one interval covers a full dyadic
block. Counting the other classes cannot eliminate it.

For $N=2^q$ define

$$\Xi_m(N)=\sum_P(P-\max(b_{m,N}(P),N/2))_+.$$

The inequality $\Xi_{\lfloor Cq\rfloor}(2^q)<2^{q-1}$ at unbounded
$q$ would supply LI$(C')$ for every $C'>C$. Exact union noncoverage is
also sufficient and can be stronger than this mass test. The required
uniform arithmetic estimate for either version is open.

The complete class construction through $2^{18}$ and the finite-tail check
at every cutoff through $4096$ retain the native $3x-1$ and $5x+1$
controls. For plus-three, the mass at $m=4q$ is:

| $q$ | Class mass | Actual bad-cut count | Block width |
| --- | --- | --- | --- |
| 10 | 134 | 134 | 512 |
| 11 | 1024 | 1024 | 1024 |
| 12 | 2048 | 2048 | 2048 |
| 13 | 520 | 520 | 4096 |
| 14 | 0 | 0 | 8192 |
| 15 | 0 | 0 | 16384 |
| 16 | 16748 | 16748 | 32768 |
| 17 | 59716 | 59716 | 65536 |
| 18 | 84998 | 84998 | 131072 |

At $q=13$, summing distinct record-event interval lengths gives $15332$,
although only $520$ cutoffs are bad; at $q=18$ the corresponding numbers
are $212303$ and $84998$. Merging each maximum class removes that overcount
in these cases. When working below the construction's largest cap, all
higher labels must first be merged into the smaller cap label.

Class mass need not detect all holes: at $q=14,m=28$, two capped classes
have total mass $8978$, union size $7772$, and block width $8192$.
There are $420$ good cutoffs despite the excessive mass. At $q=17,m=51$,
two crossing classes cover the whole block and neither does so alone;
[[theory/models_computation/L9563_maximum_class_charge_obstructions/_index|L9563]]
gives their actual minimizing sources and the fixed-lag contraction obstruction.
The odd-run counterfamily has length proportional to $\log N$, leaving
a bound after a logarithmic allowance unrefuted.

Complete envelopes illustrate why cutoff selection matters:

| $q$ | Minimum $H(Y)$ in the block | One attaining cutoff | $H(2^q)$ |
| --- | --- | --- | --- |
| 12 | 56 | 2049 | 77 |
| 13 | 16 | 4617 | 26 |
| 14 | 26 | 8193 | 45 |
| 15 | 43 | 19683 | 54 |
| 16 | 53 | 47979 | 88 |
| 17 | 56 | 125253 | 56 |
| 18 | 56 | 131073 | 81 |

In particular $H(4096)=77$ while $H(4617)=16$. The long-exit record
cohort ends at $4616$. This finite fact supplies no cofinal good-cutoff theorem.

## Narrow paths, gain, and the unpaid wide path

[[theory/models_computation/L9561_narrow_native_window_depth/_index|L9561]]
proves $L\le2\lceil\log_2(2z)\rceil$ for a distinct native plus-three
path contained in $[z,3z)$. Its partial real map is injective and has at
most $r+1$ length-$r$ words. Ordinary integer congruences then bound the
length. Wider windows lose that branch separation. Applying the bound to
many pieces leaves their total charge unpaid; constant-piece coverage is
already refuted by L9538.

Nested word lengths do not supply independent charges. Once length-$n$
factors are unique, all longer factors are unique as well. The exact
232-step escape witness from $702869713$ below $2^{30}$ has $203,202,
\ldots,195$ factors at lengths $30,31,\ldots,38$, exactly the number of
available starting positions. Its minimum before exit is $2091647$.
The outer real affine language contains $4096$ distinct length-38 paths
in this same interval, obtained by independent $01\to10$ swaps. These
are real paths, not integer parity realizations. Squared or repeated words
give the familiar bound
$2^{(j-1)|u|}\le|x_i-x_{i+|u|}|$ for a factor $u^j$ on a distinct
integer path, already contained in equal-factor congruence.

For an $m$-step segment starting at its minimum $z$ and first exiting $Y$,
with $K$ odd inputs, exact telescoping gives

$$K\log_2 3\ge m+\log_2(Y/z)-E(m),\qquad
E(m)=\frac{1+\ln(1+m)}{3\ln2}.$$

Indeed the positive correction is at most
$(3\ln2)^{-1}\sum 1/x_i$ over distinct odd inputs, bounded by the
harmonic sum. If $\log_2(Y/z)\ge\varepsilon m+E(m)$, the density is
at least $(1+\varepsilon)/\log_2 3$, so a matched source-floor hypothesis
would bound this ascent by $O(\log Y)$. The preceding descent remains
unpaid. Otherwise the pre-exit logarithmic width is at most
$\varepsilon m+E(m)$, but no adequate bound for all such wide windows
is established. Neither branch closes the full path estimate.

On the FAST side, [[theory/models_computation/L9564_distinct_valuation_reset/_index|L9564]]
shows that distinctness still permits arbitrarily large two-step resets of
$v_2(x+1)$. The tested local repair fails, while the joint original-source
floor remains open. Typical parity density or a control's finite census
does not prove a corresponding floor false.

## Remaining link and continuation

The hardest cutoff input is a bound on the original-integer minimum prefix
maximum $b_{m,N}(N)$, together with overlap of lower-maximum intervals,
at $m$ proportional to $\log N$. Prefix cardinalities and word counts
leave a single cap class covering the block. The exact class compression
and finite-tail formula are useful interfaces, not suppliers of this bound.
A uniform estimate after a logarithmic allowance is the unrefuted
continuation; its first finite mass test is above. Enlarging a census alone
would not establish that estimate.

The original [[research/record_depth_duality/characteristic_hard_factors/_index|hard-factor
consumer]] retains separate hard-floor, arbitrary-path coverage and matching
FAST gaps. The $306/665$ signed cylinders still need proportional new floor
gain. The narrow-window theorem does not close the coverage gap. The
qualified general all-factor recurrence remains $O(k^{133/10})$, requiring
its own matched polylogarithmic FAST statement. A positive exponential-rate
FAST result cannot be substituted at that cost.

All new results are author-recorded tier 0; L9562 is open. No whole-target
proof, independent verification, or strict-weakness certification is claimed.
Native control cycles remain intact. The [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|evidence]]
retains exact inputs and reconstructs the finite observations.

The [[research/record_depth_duality/escaping_images/record_clocks/_index|record-clock analysis]] proves the exact crossing identity between these exits and native record excursions. It retains the separate joint-clock and binary macro source-floor gaps.
