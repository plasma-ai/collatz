---
name: theory/g1_tower/L12576_pd_endpoint_deposit_budget/_proof
title: The pd-endpoint deposit budget — argument
desc: |
  The exact pd-run identity gives cofinal deposit density at most 3/7; a bounded-mass literal H1 word has pre-run density 9/17.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# The pd-endpoint deposit budget — argument

***

This proves [[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|L12576]] at author standing. All displayed finite prices concern the complete coefficient arrays and the original source.

For an infinite binary word with finite constant runs, the depth at a position
is its remaining odd-run length, zero at an even position. Its score is
3 times depth minus 2 times position. A position is pd if its score is a
maximum over its future. Assume these maxima are attained. H1 says that
for each bound V, every sufficiently late pd position has depth greater
than V. Set rho=2/3 and beta=log2(3/2). The complete literal coefficient
at odd ordinal k is 2^E(2^r-1) for an even block of length r after E earlier
even letters, and zero when no even block occurs there.

**Endpoint budget.** H1 supplies a cofinal deposit-count budget with
constant 3/7. It is a counting statement, not a selected-height estimate.

Discard an initial segment after which all pd depths exceed 1, so in
particular there are no even pd times. List consecutive pd odd-run anchors
s_i, with run lengths r_i and first even exits e_i=s_i+r_i. Let

    p_i=3r_i-2s_i,
    G_i=s_(i+1)-e_i,
    Q_i=3r_(i+1)-2G_i=p_(i+1)+2e_i.              (P6)

The future score maximum after e_i is p_(i+1). Otherwise a point attaining
that larger maximum would be pd; an odd pd point pulls back to a pd anchor,
giving a pd anchor before s_(i+1), or contradicting that s_(i+1) is itself pd.
An even maximizer is excluded on the chosen tail. A point of depth d inside
run i has score 5d-2e_i. Consequently the minimum pd depth in that run is
ceil(Q_i/5). In particular Q_i>5 on this tail, and full H1 gives Q_i->infinity.
This explicitly uses the interior-run quantifier, not just r_i->infinity.

In the gap from e_i to s_(i+1), let A_i be the total number of odd letters,
B_i the number of intervening (non-pd) odd runs, and E_i the number of even
letters. Then A_i>=B_i and E_i>=B_i+1. This interval completes exactly
D_i=B_i+1 even blocks, hence D_i distinct literal coefficient deposits. The
odd count from the end of pd run i through the end of pd run i+1 is
O_i=A_i+r_(i+1). Since 2(A_i+E_i)=3r_(i+1)-Q_i,

    3O_i-7D_i
      =Q_i-5 + 5(A_i-B_i) + 2(E_i-B_i-1) >0.      (P7)

This is an equality with nonnegative slack terms. Summing it, and adding the
fixed initial run and prefix, proves

    D_<U <= (3/7) U + O(1)                        (P8)

at the cofinal odd ordinals U immediately after pd odd runs, before their
following even block. Here D_<U counts nonzero COMPLETE coefficients c_k
with k<U. For N=2 floor(U/2), m=N/2+1, monotonicity and U-N<=1 give

    D_<N <= (3/7)N+O(1) = (6/7)m+O(1).           (P9)

The constant 3/7 is sharp over literal full-H1 words. The already recorded
gap-one word 1^(4s)0(10)^(3s-ceil(sqrt(s))) by blocks attains it. The following word also attains it at run endpoints. No assertion of an
ordinary infinite realizer is involved in sharpness.

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] checks the exact identity and interior-pd criterion on
7,293 finite windows, including randomized structural words and both explicit
H1 families. The algebra (P6)-(P7), rather than this finite check, proves the
general assertion. No external density theorem is being used as a premise.

## Endpoint density does not hold at every cut

The inference that (P9) holds at ALL sufficiently late contact cuts is false,
even for a literal full-H1 word with finite real source mass. This matters:
qualitative cofinal escape and a cofinal cheap-cut set cannot simply be
intersected.

**Proved countercontrol.** Let s>=1,

    r_s=4 ceil((3/2)^s),
    b_s=floor((3r_(s+1)-5s-3)/4),
    word = product_s [1^(r_s) 0 (10)^(b_s)].       (P10)

The clearance from the first even exit of deep run s to the next deep anchor
is

    Q_s=3r_(s+1)-2(1+2b_s),
    5s<Q_s<=5s+4<5r_s.                           (P11)

Deep-anchor scores strictly decrease, by Q_s-5r_s. The intervening depth-one
anchors have score at most 1 relative to the preceding exit, below Q_s, and
even scores are no larger. Later deep scores are smaller than the next one.
The score tends to minus infinity. Thus the future maxima are attained,
exactly the deep anchors are pd anchors, and the minimum pd depth in run s
is ceil(Q_s/5)>=s+1. This proves the complete H1 condition.

Every even block has length one, so the number of even letters equals the
number of deposits. At the end of deep run s, and just BEFORE deep run s+1,
respectively, the cumulative ratios obey

    D/O -> 3/7,
    D/O -> 9/17 > 1/2.                            (P12)

For example, writing R=r_(s+1), geometric summation gives, just before that
next run,

    O=(17/4)R+O(s^2), E=D=(9/4)R+O(s^2).

At the preceding deep-run endpoint the leading counts are
O=(21/4)r_s+O(s^2), D=(9/4)r_s+O(s^2), equivalently
O=(7/2)R+O(s^2), D=(3/2)R+O(s^2).

This word also has finite weighted mass. Its clock after the filler is

    2^E rho^O
      =2^(-((17 beta-9)/4) r_(s+1)+O(s^2)).        (P13)

Here 17 beta-9>0 because 3^17>2^26. Within a filler the post-10 clocks grow
by 4/3; summing its geometric deposit weights bounds the whole block's
deposit mass by four times its final clock. Equation (P13) is summable, so
sum c_k rho^k is finite. The long odd runs give arbitrarily long zero blocks;
the infinite nonzero deposit sequence is nonrational by the recurrence test
that an eventual recurrence would propagate one sufficiently late long zero
block forever. The infinitely many positive deposits exclude that outcome.

Thus even bounded real mass does not extend the good pd-endpoint density to
every normal order. The control neither produces an ordinary infinite C nor
refutes aligned selected escape for actual H1. That latter input is UNKNOWN
here. The selected normal image may vanish at some orders; cofinal presence
alone does not prove presence at the cuts in (P9).

The exact generator, finite pd computations and asymptotic-count checks are in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] and [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]]. The stated infinite H1 and mass
claims follow from (P10)-(P13), not from fitting the finite ratios.
