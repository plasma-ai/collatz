---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/finite_cases
desc: Exact paired minima and full-content block certificates distinguish successful formal prefixes from root-captured integer controls.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/finite_cases

***

The inputs are the binary-digit ramp $d_0=4$,
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$,
the quadratic word $d_i=4+i^2$, both with one zero per deep run,
and the burst word of L3203. The original coefficient prefix and
source residue are used at every cut. The charts are obtained by exact
Gauss reduction of the weighted coefficient Euclidean lattice, followed
by a swap and at most one shear to preserve first-coordinate parity.
They are reproducible choices, not optimal charts over all of $\mathrm{GL}_2(\mathbb Z)$.

In the table, $k$ is the exact sufficient Gram certificate
$(m+1)S_m\preceq2^{-2k}S_n$. The last column encloses the full
polygon comparison, independently of that sufficient test.

| Input, normal orders | Certified $k$ | Interval for $\log_2 C$ |
| --- | ---: | --- |
| Binary-digit ramp,200 to400 | 42 | $(-47,-46)$ |
| Quadratic,200 to400 | 39 | $(-43,-42)$ |
| Burst,176 to352 | 107 | $(-112,-111)$ |
| Actual63728127,100 to152 | -5 | $(1,2)$ |

Direct larger block comparisons give intervals $(-141,-140)$ for the
binary-digit ramp200 to800, $(-129,-128)$ for the quadratic word200 to800,
and $(-336,-335)$ for the burst176 to704. All are finite statements.
The exact rational comparisons, charts and selected pairs are retained
with the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/_index|executable evidence]].

At binary-digit order400 both selected lifts have 288-bit contents
with two-part $2^4$ and exact valuations424,422. At burst order352
the contents have 1526 and1524 bits and are odd; the exact valuations
are505,503. All four roots are negative. Only the prefix-certified
horizons enter the paired gains. These results are not raw-row
shortest-vector estimates and not a universal odd-content bound.

For the actual seed63728127 the first selected pair is its exact
root at both orders100 and152. The independent paired gain decreases,
and its value at152 has exact valuation232. No contraction is claimed.

For seed seven the normal orders through40 are6,8,10,12. Their first
selected pairs are $(-1,7)$, with independent values of valuations
14,18,22,26. The identity $\Delta(s)=9(s-7)/4096$ retains its actual zero.
For multiplier $a$ and sign $\eta$ the image is

$$((a-2)a^nP(2/a),\ \eta a^n(P(2/a)+B(2/a))).$$

The factor $a-2$ is retained before full gcd division.
The $3x-1$ cycle5,7,10 has its normal cut at order4, root $(-1,5)$
and independent pair $(-33,37)$ with value $-128$.
The $5x+1$ cycle13,33,83,208,104,52,26 has normal order6, root
$(-1,13)$ and independent pair $(-2401,-1555)$ with value $-32768$;
their full lift contents are9 and45. Both cycles have bounded depths
and rational carry series. Cofinal normal occurrence under nonrational
H1 fails, and their nonzero gains obey the real dual ceilings.
