---
name: theory/models_computation/L9682_native_mass_three_barrier/_proof
desc: "A complete source has exact minimum successful predivision mass four and a two-fibre excess of exactly two."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# theory/models_computation/L9682_native_mass_three_barrier/_proof

***

The fixed exponent array is
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json`.
The replay derives D=2^24727-3^15601 and every original numerator
from that array. The full native list contains 24646 coordinates.
All coefficients below act on this one list.

## Complete reduction for mass at most three

Mass-two forms, up to sign and zero cancellation, are differences or
positive sums of two coordinates, including repetition. For chosen
thresholds b_2,b_3, a subunit pair either has original magnitude
below D2^b_2 3^b_3 or vanishes modulo 2^(b_2+1) or 3^(b_3+1).
The exact filter enumerates this value window and equal/opposite
residue buckets, then evaluates all candidates exactly. It finds no
subunit form. [[theory/models_computation/L9681_signed_pair_germ_counterexamples/_index|L9681 provides separate counterexamples using this same criterion]].
Positive pairs require 16915 candidate checks. Equal images are
excluded from T but retained as zeros where counted.

Odd mass at most three consists, up to sign, of single coordinates,
a_i+a_j+a_k and a_i+a_j-a_k. Repetition includes 3a_i and 2a_i+-a_j;
cancellations reduce to the single case. Their original numerators
are odd, so they cannot vanish and have binary level zero. For any
integer T>=0, a subunit form either has |DF|<D3^T or has
DF=0 modulo 3^(T+1). Enumerating this exact window and residue
condition therefore exhausts every possible success.

The full scan takes T=16, performs 307643 exact candidate image
checks, and finds no subunit odd form. Its fast value-window filter
uses binary64 intervals with endpoints checked against each exact
rational coordinate. Each addition and subtraction rounds outward
using the adjacent representable value; finite arithmetic and exact
integer residue ranges are checked. Consequently these intervals
select a superset of the exact real window. The final images and
valuations are integer computations. A direct cubic implementation
cross-checks this enumeration on all 305 small words specified on
the evidence page, including repeated-index and all-positive cases.
The mathematical enclosure and residue arguments, not those samples,
supply the completeness reduction for the long source.

This covers all integer coefficient vectors of mass at most three.
The identity 2q_159-x_159=1, because its block length is one,
attains the lower bound. Thus the global normalized minimum is one.

## The first larger mass and its literal cost

Let F=x_161+q_181-x_159-x_167; q_181 has block length three.
Its original numerator has levels v_2=1 and v_3=7. With M=2*3^7,
exact replay gives 0<|F/M|<1, with decimal display
0.6722983396379723. Its maximum affine magnitude over the exact
Sigma interval is below 739661/10^6. Form it at the true minimum,
position 160: in Sigma=sum_(j<K)2^E_j/3^j keep all terms at
least 1/(2K), with sum s, and let q terms remain. The full sum
lies in [s,s+q/(2K)], and division by 3D/3^K encloses the minimum.
[[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 gives its literal compiler]] has odd mass 2134731,
height 1542114 and support fourteen. Unit subtraction gives the
claimed even mass 2134736 and height 1542117, with the same support.
Every identity and strict comparison is checked with original numerators.

Four is therefore the exact minimum *before division* in this family.
The final literal vector is a different coefficient vector with much
larger mass. Neither its optimality nor a bound uniform over words
follows from this example.

## Exact zero subtraction and extraction

Take the 128 smallest native coordinates, retaining their full original
numerators. Make one atom for each unordered index pair with repetition,
and let m_s be the number of atoms with numerator sum s. Define

    Z=sum_s m_s^2,
    C_M=sum_(s=t mod M, |s-t|<DM) m_s m_t.

The identity C_M-Z counts exactly the ordered unequal near-band atoms.
Sorting distinct sums in each residue class allows extraction: if a
nonzero subunit gap exists, an adjacent distinct gap is also subunit.
An exact sliding interval counts all multiplicities, including zeros.
The retained count gives 8256 atoms, 8245 distinct sums,
C_M=8280 and Z=8278. Its unique unordered nonzero pair is precisely
F or -F above, so the excess two is fully accounted for.

Positive collision mass C_M alone would not certify this residual;
8278 of its images are exact zeros. For an ordinary source, D is
prime to M and any nonzero divided band image is an integer, so
C_M=Z. A universal recurrence-dependent proof of strict excess under
nonterminal ordinary hypotheses is still missing.
