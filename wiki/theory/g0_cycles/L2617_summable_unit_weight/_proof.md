---
name: theory/g0_cycles/L2617_summable_unit_weight/_proof
desc: Exact rational unit logarithms retain source negativity and uniformly reject every nonnegative-carry cycle with a positive carry.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2617_summable_unit_weight/_proof

***

## Explicit rational weights

For rational z>1 put r=(z-1)/(z+1) and

    l_n(z)=2*sum_(j=0)^(n-1) r^(2j+1)/(2j+1),
    b_n(z)=l_n(z)+2*r^(2n+1)/((2n+1)*(1-r^2)).

The positive atanh series gives l_n(z)<ln z<b_n(z), and both bounds
converge to ln z. Set z=3+1/h. Increase n until

    b_n(z)/l_n(2) - l_n(z)/b_n(2) < 1/(4h^2),

and define u(h)=b_n(z)/l_n(2). Convergence proves termination and the
stated strict error bounds; every operation in the algorithm is rational.

## Source implication and capacity dual

For literal-unit rows with Y_i>=H_i and the aligned exponent congruences
and direction of L2614,

    E=sum log_2(3+1/Y_i) <= sum log_2(3+1/H_i) < sum u(H_i).

Replacing actual exponents by their least graph labels preserves the
strict negative cost. The proof of
[[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614's shared-vertex capacity dual]]
works for any edge cost and therefore applies unchanged to w_sharp.

## Nonnegative-carry separation

Let M=12d and write the exact integer carry rows of a simple graph cycle.
Cancellation of the same positive vertex in its two incidences gives

    sum_i [ell_i-log_2(3+1/H_i)]
      = sum_i log_2(1+M*k_i/(3H_i+1)).

If all carries are nonnegative and one is positive, H_i<M and integrality
give 3H_i+1<3M. The right side exceeds log_2(4/3)>1/3,
the last inequality following from 4^3>2*3^3. Since the H_i are distinct,

    sum_i [u(H_i)-log_2(3+1/H_i)]
      < (1/4)*sum_(h=7)^infinity h^(-2)
      < (1/4)*integral_6^infinity x^(-2) dx = 1/24.

Subtracting gives sharp cost>7/24. If max H<M/3, integrality gives
3H_i+1<M, so a positive carry contributes more than one. The stronger
margin is then 23/24, in particular for the exact coarse counterprofile.

## Transfer of finite and uniform bounds

The exact inequality 3^100<2^159 gives log_2(3)<159/100. Also
log_2(1+1/(3h))<1/(2h) and 1/(4h^2)<=1/196<1/100. Hence

    u(h)<8/5+1/(2h),       w_sharp(h,v)>w_coarse(h,v).

For fixed beta>=0 and p, all sharp dual charges are at most their coarse
counterparts. All fourteen finite certificates of L2614 transfer without
new optimization. Every nonpositive sharp-cost flow has nonpositive coarse
cost, so [[theory/g0_cycles/L2616_profile_prefix_capacity/_index|L2616 supplies the same prefix capacity and outer bound]].

## Controls and precise limitation

The evidence evaluates the rational algorithm on nine retained
positive-carry cycles from the graphs at d=4096,16384,131072, checking
their exact rows and separation margins. These witnesses do not constitute
complete graph exclusions beyond d=2048. It reconstructs the huge dyadic
counterprofile compactly and checks the inequalities supporting margin
23/24. The congruent profile (271,407,611,917,361) at M=3024 has
word (1,1,1,4,2), carries (0,0,0,1,0), and positive sharp cost. It is
the profile of an offset-362881 clearing, not itself a constant-offset
362881 cycle; its unit normalization lies below it.

The 3x-1 cycles through 5 and 17 have negative sharp cost but forcing
-1 rather than +1; their reflected +1 cycles have negative vertices.
The 5x+1 cycles through 13 and 17 require log_2(5+1/h), not this weight.
The offset-five cycles through 19,23,187,347 and offset-59 cycle through
217 require log_2(3+c/h); all have positive cost with the literal-unit
weight. The trivial +1 odd cycle is outside K>=2 and h>=7.

The exact logarithm cancellation alone does not exclude native cycles:
when all k_i=0 the true cost is zero and the sharp cost is negative.
Mixed-sign carries are also untreated. The positive-carry conclusion
is compatible with the earlier negative-row localization for actual unit
sources; its role is to repair the graph relaxation after discarding part
of the coordinatewise floor comparison. No new proof of that localization,
nor a proof of the ordinary target, is asserted.
