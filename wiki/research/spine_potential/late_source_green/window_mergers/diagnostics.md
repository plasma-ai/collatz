---
name: research/spine_potential/late_source_green/window_mergers/diagnostics
desc: "Finite exact witnesses and floating complete-future comparisons with explicit source sets, horizons and cycle payments."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/window_mergers/diagnostics

***

The [[research/spine_potential/late_source_green/window_mergers/evidence/_index|executable evidence]]
regenerates all figures from literal source sets and parameters.
Every decimal in this page is a floating diagnostic, not a certified
enclosure. Exact integer and rational checks are identified separately.
Neither finite trends nor finite source coverage prove an infinite norm.

## Complete norm-defect renewal

Use p=7/5 and the definitions of
[[theory/spine_potential/L8976_complete_merger_renewal/_index|L8976]].
Each B_K is the complete original band [2^K,2^(K+1)), with its
unchanged v prices. The control set is 13,20,27,31,2047,63728127.
All integer trajectories and all component futures are followed
until their support is contained in {1,2}; this is checked for the
specified finite inputs, never assumed for arbitrary sources.
The analytic geometric tail is then added in full. A generation
or overflow guard fails the program instead of dropping a tail.

| Original sources | Complete sum_g N_p(G^g v_source) | Diagonal J_p | Norm-defect futures | Cstar | Cstar / actual |
| --- | ---: | ---: | ---: | ---: | ---: |
| Control set | 4.2244962972 | 4.0148910624 | 0.2097134823 | 4.2246045447 | 1.0000256 |
| B_12 | 2.6763490273 | 1.4684805223 | 1.3482822939 | 2.8167628163 | 1.0524647 |
| B_16 | 1.0224388326 | 0.5892551017 | 0.4872375758 | 1.0764926775 | 1.0528676 |
| B_20 | 0.4448624716 | 0.2766019793 | 0.1914983392 | 0.4681003185 | 1.0522360 |

For a diagonal-energy component e supported on {1,2}, writing
b_i=e(i)^(1/p), the exact tail formula is

```text
[b_1(1+2^(1/q)(3/2)^s)+b_2(2^(s+1/q)+1)]/[1-(3/4)^s].
```

The displayed evaluation is floating, while the formula is proved
in L8976. These diagonal-energy futures do not individually equal
the scalar G-future of a new v-priced atom. The exact nonlinear
renewal inequality justifies their aggregate payment.

| Original band | Sum of normalized norm defects | Original entropy allowance | Atomized spatial birth price | Energy-defect renewal |
| --- | ---: | ---: | ---: | ---: |
| B_12 | 0.02789437 | 0.03970471 | 0.36408152 | 4.03939665 |
| B_16 | 0.00936954 | 0.01349434 | 0.33928472 | 1.47840370 |
| B_20 | 0.00290544 | 0.00428998 | 0.32560457 | 0.61591762 |

The more expensive original-root pair bounds on those bands are
about 7.858664, 5.436165 and 4.386512. They can pay old mergers
again. The new-defect identity instead has a telescoping original
capital allowance. No uniform future-price estimate follows from it.

## Exact structural checks

- Integer quotient matching is checked for 8191 sources and 25
  horizons each, 204775 pairs. Highest image singleton bands are
  checked through K=12. The signed 2047 witness is checked exactly.
- The finite calendar inventory is checked on 259 sources and
  cutoffs 0,1,2,4,8,16,32,64,128,256, giving 2590 inventories.
  Its large controls include 63728127, 2^22-1 and 2^55-1.
- Collision odd-count matching, multiplicity and diameter are
  checked on every original band B_1 through B_16. The expanding
  pair family is checked at K=3,5,7,11,17,25,41,65,101.
- The critical weak fourth-moment bound is checked by exact
  fractions through t=64 and at t=96,128,192,256,384,512,768,1024.
  The native-five lower bound and the native positive/minus
  5/20 normalization controls are exact. Moving Lorentz witnesses
  are checked at K=4,8,12,20,40,80.
- The aligned block counts and multipliers in the
  [[research/spine_potential/late_source_green/window_mergers/controls|three block controls]]
  are checked exactly. No positive realization of an infinite
  concatenation is assumed or excluded by these finite checks.

## Finite calendar and norm comparisons

The character and Lorentz diagnostics use sources 1..524287,
calendar cutoffs L=0,8,12,16,20,24,32,48,64,96,160,256 and
bands H=6..18. Generation-zero laws are complete on these bands;
later arrivals from larger original sources are missing and are
not declared zero. The support {1,2} is omitted only from these
exterior diagnostics because it cannot reenter any recorded band.
The full Green diagnostics above pay its future explicitly.

| H | Lorentz concentration at L=0 | At L=256 |
| --- | ---: | ---: |
| 12 | 2.239 | 2.799 |
| 16 | 2.395 | 4.536 |
| 18 | 2.490 | 4.558 |

At these sizes the weak-moment upper estimate does not give
contraction. This proves nothing about a freely chosen larger
threshold for the complete all-source A_L. The weak norm F_t is
approximately 0.74704,0.63945,0.54091,0.45561 at t=16,64,256,1024;
the proved bound is the coarser F_t^4<=min(1,9/sqrt(t)).

Additional retained probes compute complete ordinary-size-core
entry diagnostics for sources 1..2097151 at core thresholds
2^12,2^14,2^16, and complete fractional norms for B_K at
K=12,14,16,18,20 and p=5/4,4/3,7/5,3/2,2. These are scoped
comparisons, not new full-source suppliers. In particular a finite
p=2 trend cannot rule out the useful p=7/5 route.
