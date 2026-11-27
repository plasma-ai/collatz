---
name: theory/g0_cycles/L2608_central_unit_localization/_proof
desc: Central loss with unit forcing and surviving rank floors requires a negative top-to-small-value row and is excluded in specified small domains.
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# theory/g0_cycles/L2608_central_unit_localization/_proof

***

Use the shared-rank notation of
[[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606]]. Its central
budget lemma supplies Hmin>=7, K<=4d-5 and Hmax<12d; it does not
supply the negative row below. Here a source means the actual connected
cycle, and CB abbreviates R=sum rho_(6d)(a)<2d.

## Literal-unit central loss requires a localized negative row

Assume a positive rational unit source above one has CB and the original
rank floors, with a nonzero tail. Let H be its common increasing profile,
M=12d, and

    Y=H+M V,   V>=0, V!=0,
    A H=1+M k,   A V=-k,   k integral.

At least one k_i is negative. Otherwise `2^e_i V_(i+1)<=3V_i` on
every row. A zero coordinate would force every coordinate to zero.
If all were positive, multiplying the inequalities would give
`2^E<=3^K`, contrary to a positive unit cycle. This is where the
literal unit and the actual nonnegative tail are both necessary.

Recall Hmin>=7, Hmax<=4d+2K-1, and Hmax<M. A negative row cannot
have exponent one: that edge rises in the actual source order and hence
in H, so its residual is at least 4-H_i>=5-M. The next possible
integer congruent to one modulo M below one is 1-M. Thus for some row
with e_i>=2,

    H_i >= 4d+9,
    2^e_i H_(i+1) <= 6K-2.                                (WRAP)

Indeed a negative row has 2^e_i*H_next=3H_i+1+M*k_i<=3H_i+1-M.
Using H_next>=7 and e_i>=2 gives 3H_i>=M+27; using
H_i<=4d+2K-1 gives the second inequality. The same argument applies
to every negative row.

In particular

    Hmin <= (6K-2)/4,
    2d+4-K <= R <= 2d-1.

Central nonzero unit loss therefore uses almost the entire residue
budget and a row from the top part of H to a value bounded by 3K/2.
It does not follow that such a row is impossible. The complete source
equation and monotone tail remain coupled and unresolved.

The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/central_countercontrol|nonprimitive clearing]]
has k=(0,0,0,1,0), with no negative
entry. Its integer forcing c=362881 is not one, so A V=(c-1)/M-k
instead. Its unit normalization has the same H and fails the rank
floors. This is the exact break on that countercontrol; neither version
contradicts WRAP.

## Finite central graph and short forced descent

For dyadic d, every source with positive forcing c=1 mod12d and
minY>c that satisfies CB supplies a simple directed profile cycle with

    7<=H_i<12d, H_i odd and nonzero mod3,
    K<=4d-5, Hmax<=2K+4d-1,
    2^e Hnext=3H+1 mod12d,
    e=1 iff Hnext>H,
    3^K<2^E<4^K.

For each actual source row, Y_i>c gives
3<3+c/Y_i<4. Multiplying Y_next/Y_i=(3+c/Y_i)/2^e_i
proves the product bounds. An exponent-one row rises and every higher
exponent row falls; the strictly increasing lift preserves that order.
The profile is simple because all its ranks are distinct. Thus every
admissible source is included in the enumerated necessary-condition graph.

These give a finite exact graph test at each fixed d. The retained
[exact graph enumerator](../../../research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/util/central_graph.py) enumerates simple vertex cycles, then expands
parallel exponent labels only after the height and minimum-exponent
filters. It exhausts d=1,2,4,8,16; no candidate survives. At d=2,4,8,16 there
are respectively 1,2,13,461 vertex cycles with minimum exponent total
below 2K, and their best height slacks `2K+4d-1-Hmax` are -4,-18,-14,-44.
The filters permit some impossible product totals, which only enlarges
the checked set. This is author-level finite evidence, not a bound for
unexamined d. Primitivity is not used in these small-scale exclusions.

WRAP also gives a small universal-in-scale unit result. For K<=12,
Hmin<=17.5; combined with Hmin=3 mod4 and Hmin nonzero mod3 this
leaves only 7 or 11. At any dyadic d>=8, Hmax<=4d+23 and the row
congruence and actual rise/fall directions force the ordinary profile
paths

    7 -> 11 -> 17 -> 13 -> 5,
    11 -> 17 -> 13 -> 5.

For example a different successor of 7 would be 11+6d*k, outside
the positive profile range; 17's successors are 13+3d*k and must be
below 17; 13's are 5+(3d/2)*k and must be below 13. For d>=8 only
the displayed successors can meet those conditions, and 5 is below
Hmin. The actual exponents are 1,1,2,3, because they are below the
two-adic exponent of 12d. For d<8 use the finite graph test above.
Thus nonzero central unit loss with full floors is excluded for K<=12
at every dyadic scale. This does not address zero loss, or central
loss for arbitrary K. It does not assume Collatz convergence for an
unbounded collection of smaller integers.
