---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/paired_arithmetic
title: "Finite paired-code arithmetic repairs"
desc: "Whole-cylinder rigidity, larger output alphabets and exact finite contexts."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# Finite paired-code arithmetic repairs

***

The motifs are $M_0=1101110,M_1=1110110$, with carries $287,251$
and common multiplier $r=243/128$. The held
[[theory/g2_divergence/L4507_paired_local_selfmap_rigidity/_index|L4507 local-rule argument]]
excludes a contracting affine self-map of this language with fixed
finite look-ahead. The exact Boolean first test covers windows
$1,2,3$, respectively $4,16,256$ rules. Its affine rules number
$2+2w$; positive slopes are $1,r,\ldots,r^{w-1}$.

[[theory/g2_divergence/L8791_paired_odd_residue_rigidity/_index|The odd-residue extension]]
removes every finite odd state from a whole-cylinder paired
self-map by an offset interval of width less than $2/3$.
The current-block test checks all $23417$ permitted slopes for
$M=1,3,5,9,23,27,115$. Identity and forward-block maps calibrate
each modulus. This is an all-modulus proof only for that restricted
paired output architecture.

Permit instead all 21 seven-bit words with five odds. Their carries
range from 211 to 844. Offsets lie in
$$
[(251\alpha-844)/115,\ (287\alpha-211)/115].
$$
For current-block state and no odd modulus, the exact classification
returns the known maps
$$
A=(13x-15)/16\ (e=0),\quad(13x-11)/16\ (e=1),
$$
$$
B=(17x-75)/32\ (e=0),\quad(17x-55)/32\ (e=1).
$$
Their output matrices are respectively
$$
\begin{pmatrix}1011110&1011101\\1110110&1110101\end{pmatrix},
\qquad
\begin{pmatrix}0111110&0111011\\1110110&1110011\end{pmatrix}.
$$
These give literal smaller divergent H2 outputs on the paired class,
as in L4500, but the image leaves the paired language.

With odd state, integrality forces $\alpha=a/(128M)$. An exact
constraint solver enumerates all offsets in the displayed interval
and all edges, with no search-node cutoff. For the same seven moduli
there is no solution below $17/32$ in 12437 tested slopes. Known B
calibrations pass. This is a finite result, not an all-modulus theorem
for the expanded output alphabet.

With $L$ future paired blocks and no odd state, integrality instead
forces $\alpha=a/128^L$. Complete finite slope enumeration gives:

| Context length | Slopes tested | Slopes with a solution |
|---|---:|---|
| 1 | 127 | 17/32, 13/16 |
| 2 | 16383 | 17/32, 13/16, 459/512 |
| 3 | 2097151 | 17/32, 13/16, 459/512 |

The solver retains one offset solution per surviving slope, not every
offset solution. The displayed $459/512$ solution has offsets
$-809/512,-877/512$ and equals $T^4(B)$. Thus that particular
solution just changes the anchor. No all-context classification
follows from the table.

An attempted projection proof has a false necessary-test inference.
Let $R_s$ be the input residue of an $h$-block context and $d_0$ the
loop output carry at the constant-zero state. The projected carry
condition asks
$$
243^h115^{-1}d_0-u(R_s+287\,115^{-1})\pmod {128^h}
$$
to be an $h$-block output carry for every context. It does **not**
force $128\mid u$: at $h=3$, $d_0=211,u=27355$ passes every context.
The evidence reconstructs all context residues and all $21^3$ output
carries and checks this witness. It is not an actual recoding;
the full transition constraints are stronger.

The remaining repairs require variable clocks, unbounded memory, or
arithmetic that depends on the one ordinary source. Fixed-clock
whole-cylinder rigidity does not exclude them.
