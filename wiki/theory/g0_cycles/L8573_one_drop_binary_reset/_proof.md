---
name: theory/g0_cycles/L8573_one_drop_binary_reset/_proof
desc: "A width-independent binary tail for nonaligned original canonical forms."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8573_one_drop_binary_reset/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

The large closing exponent provides a useful reset as well as the exceptional
class. At every label t, x_t=alpha_t modulo 2^r for r<=k. Therefore fixing the
word from a later label to the top pins that later state's residue, independently
of fresh blocks earlier in the climb. This is an exact finite-word fact.

**Proved, author, elementary.** For a fixed original canonical recipe or
primitive ordinary pair, an absolute C, and

    2^24 <= r <= k,

the probability of its realization with T!=0, beta!=0 and v2(DT)>=r is at
most C 2^(-r/131072). The exponent is deliberately weak. There is no
subtraction of the coefficient width in this estimate. The aligned short-arc
case beta=0 is not included.

Order the active labels f<j<z, or f<z for a pair, and put L=z-f. If
L<r/8192, each nonclosing row changes log2(x) by less than two in absolute
value when x>=1. Hence w<=2L+1 and the canonical coefficient
bound b<=max(1,w) satisfies r>=1024(b+16). Apply LT2.

Otherwise an internal gap has at least r/16384 rows. On the climbing portion
no later state is more than five floor heights below an earlier state: this
follows at once from the partial multipliers in [3/8,27/8], the increasing
block products and positive phase correction. A highest first label would
therefore imply w<=5 and L<=208, impossible here. Thus the first canonical
coefficient gamma_f is odd. If the long gap is f..j, fix all blocks from j to
the top. Both x_j and x_z are then pinned modulo 2^r by the closing reset,
and T=0 modulo 2^r forces one residue of x_f, because gamma_f is odd.
Three-label constant terms, if any, simply enter the pinned target.

If the long gap is j..z, gamma_j is odd as well. Indeed an even gamma_j
would make j the highest-state label; then j..z would have at most 208 rows.
Fix f..j and the word from z to the top. Transport the first two terms
backward to x_j. Their leading coefficient is

    gamma_j + gamma_f 2^(A_j-A_f)/3^(j-f),

a binary unit. The term at x_z is pinned modulo 2^r. Thus T=0 modulo 2^r
forces one residue of x_j. In either case select
m=floor(r/2^18)-8 complete blocks at the beginning of the indicated fresh
gap. They fit with room for endpoint blocks. Their inverse residues modulo
2^(6m) are all different, so the conditional mass is at most 4^(-m).
Fixing the remaining blocks and averaging proves the bound. For a pair use
its odd first coefficient and the sole gap. Equal-height fallback forms have
bounded arc length and were already in the LT case.

This is a fixed-recipe bound, with realization left as an event throughout.
It does not inherit a density assumption across the closing row. For a
long-support recipe the same argument even bounds aligned occurrences; only
the short-support branch needed beta!=0.

The first test holds the vector on labels (300,400,500) fixed in a literal
K=15601 UOD source. For 64 completions of three blocks immediately after 300,
the residues at 400 and 500 stay fixed modulo 2^18 and the form has 64
different residues. For the analogous 64 completions after 400, the residue
at 500 stays fixed and again the form has 64 different residues. These are
the two internal cases above. They test the reset and unit selection, not
the deliberately large analytic onset.

UB gives simultaneous logarithmic binary truncation for nonaligned canonical
forms by the polynomial fixed-recipe count, with correspondingly large
constants and eventual onset. It supplies no global ternary truncation.
