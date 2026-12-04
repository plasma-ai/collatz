---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/calibration
desc: "Exact finite supports and rational interval sums do not define a probabilistic exclusion of unit sources."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T15:58:34Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/calibration

***

Let $A=3^t$, $T=2^a$, $D=T-A$, $q=2^h$, $P=qT$,
$B=\rho(e)$ and $C=q\rho(f)$. The ordinary complementary-pair
enumeration keeps $D\mid d(B+C)$, puts $S=d(B+C)/D$, and uses
the exact endpoint progression

$$PR\equiv dB\pmod A,\qquad 0<R<2A,\quad R\text{ odd},
\qquad X\equiv R\pmod {2A}.$$

The inverse of $P$ is taken modulo $A$; its residue has one odd
representative modulo $2A$.
The endpoint lies in $(dB/P,(AS+dB)/P)$; strict reversal also
requires it to lie strictly between $S/(2q)$ and
$(AS+2dB)/(2P)$. Exact ceiling and floor formulas count that
intersection, and every admitted atom is checked by forward valuation.
At $h=0$ the convention is unordered halves $e\ge f$; at $h>0$
the longer-total half is first. These counts are not rooted full-word
counts and cannot be substituted for them in a parity argument.

| Exact support | Sum-closed word pairs | Positive ordinary pairs | Reversals |
|---|---:|---:|---:|
| All $t\le9$, all heights, unit forcing | 13540 | 12 | 0 |
| $(10,16)$, all seven heights, unit forcing | 11930 | 0 | 0 |
| $(14,23)$, heights zero and one only, unit forcing | 83032 | 0 | 0 |
| $(3,5)$, all heights, forcing 59 | 18 | 153 | 18 |
| $(4,7)$, all heights, forcing 11 | 16 | 6 | 4 |

Only eight of the twelve unit pairs in the first row pass word
primitivity, nonconstant absolute height, distinctness of all $2t$
initial values and exclusion of one. They occur at $(5,8)$.
None reverses. This finite fact does not exclude a source outside
the stated support.

A word cap retains height $h$ only when
$\binom{a+h-1}{t-1}$ is at most the cap. Admitting the $(t,a)$
label at height zero does not admit its other heights:

| Range and cap | Admitted cell labels | Retained height slices | Omitted heights within those labels |
|---|---:|---:|---:|
| $t\le11$, cap 100000 | 21 | 95 | 51 |
| $t\le13$, cap 300000 | 26 | 119 | 76 |
| $t\le14$, cap 400000 | 27 | 128 | 78 |

There is no $t=14$ label in the last row: the smallest total is
$a=23$ and $\binom{22}{13}=497420$. These are complete enumerations
of their retained slices, not complete cells.

For a hypothetical uniform translation of the input lattice with
spacing $L=2P$, the pair interval has normalized length $S/L$.
The clipped reversal interval has its corresponding normalized
length. Summing these lengths is exact arithmetic, but a real
canonical residue is fixed by the word rather than independently
uniform. An internal normalized difference $U_i(x)$ is affine in
the starting variable. Its sign-crossing interval is the region
$U_i(x)(3U_i(x)+\phi_i)<0$, intersected with $(0,S)$, where
$\phi_i=d(2^{\ell_i}-2^{r_i})$. The real crossing sum uses its
length divided by $L$.

When $H_i>0$, actual normalized differences are odd. Multiplying
the interval length by $6n_i/|\phi_i|$, with $n_i$ the number of
positive odd integers below $|\phi_i|/3$, gives an exact numerical
reweighting. It does not establish that the odd values and the
canonical phase have a joint uniform distribution.

On exactly the 95-slice support above, the observed reversal counts
are zero for unit forcing and sixteen for forcing eleven. For unit
forcing the real reversal, real crossing and reweighted crossing
sums are respectively

$$\frac{580158370499}{743008370688},\qquad
\frac{834923096881}{743008370688},\qquad
\frac{2569735571302472327}{7058727916818923520}.$$

At forcing eleven they are

$$\frac{12147632056715}{743008370688},\qquad
\frac{5681521942769}{247669456896},\qquad
\frac{1765143609209032703333}{77646007085008158720}.$$

Multiplying a reversal length sum by a ratio of crossing sums is
not a derived expectation for reversal. No joint law or independent
Bernoulli trials have been proved. Rotations and shared finite
orbits can correlate terms. Thus Poisson tail probabilities and
the absence of a visible residual cannot rule out a deterministic
arithmetic identity on one ordinary source. Clustering near known
cycles is a finite observation, not an impossibility theorem for
all residue-sensitive weights.

The virtual half of the phase asymmetry does have exact content:
[[theory/g0_cycles/L2842_virtual_unit_phase_separation/_index|sign preservation excludes positive virtual phase up to two]],
whereas [[theory/g0_cycles/L2844_negative_virtual_phase_gap/_index|explicit unit witnesses enter the proposed negative gap]].
These mathematical conclusions do not require a probabilistic model.

The [evidence](evidence/_index.md) recomputes the declared counts and
rational sums. The unbounded positive-source supplier remains open.
