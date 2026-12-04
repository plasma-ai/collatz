---
name: theory/models_computation/L12537_source_affine_fibre_examples/_proof
desc: "Three complete sources have exact positive affine fibre excesses, while all native cycle controls have only zero fibres."
tags: []
sources: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/models_computation/L12537_source_affine_fibre_examples/_proof

***

## Exact subjects and selection

The first complete word is the exponent array at
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json`.
The other two are the arrays with anchor fields 179711 and 239387 in
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/assets/minimum_germs.json`.
The anchor labels identify the arrays; localization always uses each
full source's actual minimum, not a presumed germ minimum.

For each word reconstruct D and every rho_i. Choose the first index
h with e_h=e_{h+1}, so H_h=0. Sort the nonzero charges
N_i=(2^{e_i}-2^{e_{i+1}})rho_{i+2} by absolute value, retaining
increasing index on ties, and take the first sixteen. Affine paths
from the actual minimum use the shorter of the forward and backward
cyclic paths, choosing forward on a tie. This convention matters:
different paths agree at the source, but can differ off it.
Rotate the word to the minimum and put E_j=sum_{i<j}e_i. Keep
the terms 2^{E_j}/3^j at least 1/(2K), with sum s and q omitted
terms. Use J=(3^{K-1}/D)[s,s+q/(2K)], which contains the minimum
by the complete cyclic numerator formula. Apply
[[theory/models_computation/L12535_affine_fibre_counting/_index|L12535 to this fixed rank-two affine module at M=2]].

| Source | Near C | Zero Z | Odd coset |
| --- | ---: | ---: | ---: |
| First word | 894145 | 1 | 447060 |
| Anchor 179711 | 4792127132281026144460502309334885101 | 1 | 2396063566140513072230251154667442560 |
| Anchor 239387 | 496018856771745069356844649 | 1 | 248009428385872534678422328 |

The counting algorithm uses rational endpoints and Euclidean floor
sums, not volume rounding. The full near congruence is N=0 mod 2;
the odd coset is N=2 mod 4. Every exact zero is subtracted using
the primitive point-zero direction. Counts are of distinct affine
functions, with one chosen coefficient lift each. They are not counts
of infinitely many equivalent coefficient vectors or ordered pair
atoms. Explicit representatives are extracted and compiled; the
replay verifies their literal strict inequalities.

## Finite costs of the entire odd families

The canonical lifts and inverse-square coefficient bounds of L12535
give the following bounds. They deliberately need not be close to
the cost of a selected short witness.

| Source | Original zero mass bound | Literal even mass and height bound | Literal support bound |
| --- | ---: | ---: | ---: |
| First word | 622363550 | 517187370 | 34 |
| Anchor 179711 | 28722754951699289664399511782376401180585217671903748846 | 40734066967804539924236486919119800949428097188435437068 | 34 |
| Anchor 239387 | 212334769344133690796535561945009054124 | 198363256951130176414962121317822808810 | 34 |

The basis lifts, including their deterministic HNF/kernel and endpoint
reductions, are reconstructed by the retained program. It checks the
unimodular transforms and both affine coefficients of every reduced
lift. All integer rounding uses exact rational numerator division.
The coefficient bounds apply before optional further lift shortening.

## Complete native controls and limits

The native (p,c,w) inputs are

    (3,-1,(1,2)), (3,-1,(1,1,1,2,1,1,4)),
    (5,1,(1,1,5)), (5,1,(1,3,3)), (3,1,(2)).

They are respectively the cycles through 5 and 17 for 3x-1,
through 13 and 17 for 5x+1, and the terminal 3x+1 cycle.
Use repetitions 1,2,4, J=[m-1/3,m+2/5], all nontrivial charge
differences H_i-H_0, and M=2,2^4p^2,2^8p^4. Keep the native
multiplier and offset in every recurrence. Rank-zero and rank-one
cases are treated directly; rank-two cases use the same exact counter.
Every odd coset is empty, every C equals its complete Z, and the
sum of Z over these 45 cases is 28701018388472003.

The algebraic reason is also exact: all native coordinates are ordinary
odd integers, while the normalized near-band images are integers.
The tests retain their zero functions rather than suppressing them.
They prohibit a generic geometry or counting inference of a nonzero
image, but do not refute a future positive-3x+1-specific estimate.

The executable evidence reconstructs the arrays, selection, original
numerators, endpoints, bases, complete counts and cost bounds. Stored
counts are expected comparisons, not success receipts. Standing is
finite author-recorded evidence with its exact counting reduction;
no independent review, formal proof, or universal exclusion is claimed.
