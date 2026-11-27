---
name: theory/g2_divergence/L4003_distinct_tail_three_content_bound/_proof
title: A distinct-tail selector and its all-span three-content bound — proof
desc: |
  Complete author-recorded proof of L4003, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# A distinct-tail selector and its all-span three-content bound — proof

***

**Verification record.** Author-recorded proof; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

Use the phase-class stage definitions of [[theory/g2_divergence/L4002_phase_selected_primitive_supply/_index|L4002]], including
beta=log2(3), delta=beta-1, alpha=6beta-9 and D_j=j+8.

The coverage assertion that any eligible selector either has a
prefix-growth deficit or must supply equal terminal zero runs
used in [[theory/g2_divergence/L4002_phase_selected_primitive_supply/_index|the two-selector supplier]] is false on the formal H2/DIV* class.
The following exact construction has neither feature. It does not refute
a claim restricted to positive integer realizations, and does not bound
all primitive periodic forms.

## A finite matching certificate gives the infinite construction

Partition the stages into consecutive blocks of 51. At a block beginning
with depth D, let

    (6D+6)beta-D = 2n+u,  0<=u<2,
    K=2n-6D-12.

For relative stage h in {0,...,50}, eligible c in {3,...,66} gives

    r=(u+h alpha+c delta) mod 2 in [3/4,1),
    e-K = 2h+2 floor((u+h alpha+c delta)/2).        (11.1)

There is a matching of all 51 stages to distinct even lengths among the
63 slots

    K+20, K+22, ..., K+144                         (11.2)

for EVERY u in [0,2). This is a finite, author-checked computational
claim, with the full coverage reduction and matching witnesses retained
in `evidence/assets/contact_matchings.json` and `evidence/util/contact_avoiding_selector.py`:

- Exact power comparisons give
  50508/31867 < beta < 125743/79335.
- Eligibility changes only on the finitely many phase boundaries
  u=3h-(6h+c)delta+3/4 or 3h-(6h+c)delta+1 modulo 2.
  The rational beta enclosure strictly orders their 1432 distinct values
  in (0,2). No boundary is omitted or crosses 0.
- In each of the 1433 resulting cells the program retains 51 offsets
  furnishing a matching into (11.2). A second author-written checker
  validates the saved selections with Fraction arithmetic, without using
  the matching search or its integer-scaled eligibility calculation.
  It checks the complete set of boundaries, each domain condition,
  eligibility, window membership, and distinctness of all selected slots.
- A boundary carries only entrance events or only exit events: the two
  kinds differ by 1/4 and cannot coincide for irrational delta. At an
  entrance, r=3/4 is allowed; at an exit, r=1 is excluded. Thus the graph
  at every boundary is exactly its right-hand graph. The first graph
  also covers u=0. Cell checks therefore cover endpoints too.
- The ordering is uniform over the certified beta interval. Moving beta
  from its rational midpoint to its true value preserves every cell's
  graph. This is why a midpoint computation is an exact finite reduction,
  not a floating-point sampling argument.

Select any matching supplied by that graph, for example the deterministic
augmenting-path rule in the script. For consecutive blocks, K increases
by 126 or 128: the unwrapped phase increases by

    51(6beta-1)=408+51alpha in (433,434).

Hence n increases by 216 or 217, and K by twice that number minus 306.
The next window starts at least at K+146, strictly beyond K+144. The
selected e_j are distinct within each block and across all blocks.

This defines a single infinite eligible tape with pairwise distinct
terminal zero lengths. The same bounds as [[theory/g2_divergence/L4002_phase_selected_primitive_supply/_index|the phase-class bounds]] give

    lambda_j >= 2^eta, eta=11/4-beta>1,
    P_j >= 2^(eta*j),  0<c_stage,j<2.

Put beta=log2(3), alpha=6beta-9 and delta=beta-1, as in the phase class.
The first-deep all-odd score is at most 8-(eta-1)j, so the successful
growth-deficit argument of [[theory/g2_divergence/L4001_distinct_depth_primitive_supply/_index|the fixed-total supplier]] fails on this tape. Its shallow and
all-zero scores obey (7.2)-(7.3) too. It is H2: choose the first depth-two
anchor in each stage j>=55; every future stage i>=j+1 has maximum depth
i+74 and begins at least 3(i+8) steps later, so its pd score is at most
174-3i<=6. Within the current shallow/zero tail the score is at most six
as well. Stage multipliers and all intermediate multipliers stay above
the stage-start multiplier, proving DIV*. Unbounded depths ensure
nonperiodicity. These are formal properties, not a positive realization.

The complete 204-stage first test uses four disjoint windows. All its
selected lengths are distinct. Thus it tests the actual full-prefix
construction, in addition to the finite matching proof of infinite
availability. A merely monotone selector was also tested and fails at
stage 14: greedily selecting the smallest eligible e larger than the
previous e reaches offset 66, e=88 at stage 13 and has no permitted next
choice. The matching construction repairs that specific failure by
allowing distinct lengths to occur in a different order.

## Full three-primary accounting for all whole-stage periods

There is a stronger precise limitation than just absence of equal tails.
At any stage start j>=1, take a period consisting of any k>=1 complete
stages. Let g_3 be the full power of three dividing its original-prefix
coefficient pair, and let

    h_3=(|A0|+|B0|)/g_3,
    S_3=t_(j+k)+D_j-log2 h_3.

Thus h_3 has divided out all three-primary content, but has NOT discarded
the possible prime-to-three content. Put rho=7/4-beta>0. On the
contact-avoiding tape one has the uniform bound

    S_3 < 15-rho*j                 for every k>=1.       (11.3)

Here is the proof, including the long-period case. If q is the start of
a plateau of r depth-two blocks followed by e zeros, its final deposit is

    E_end=9^r(E_q+4*2^q)+2^(q+3r)(2^e-5).

Consequently E_end/2^end is congruent to 1-5/2^e modulo 3^(2r).
For the pulled pair of a k-stage period, normalize B0 by its power of two.
The old prefix plateau has r=D_j, and the final plateau has r>=D_j.
Since the period's odd count is at least 2D_j, subtraction gives

    B0/2^t_(j+k) == 5(2^(-e_(j-1))-2^(-e_(j+k-1)))
                      modulo 3^(2D_j).                 (11.4)

The two e values are distinct even integers. Let Delta be their
difference. Whenever 1+v3(Delta)<2D_j, the elementary identity
v3(4^m-1)=1+v3(m) gives

    v3(g_3)=1+v3(Delta),   g_3<=3|Delta|.                (11.5)

One may prove the identity by binomial expansion for m divisible by
three and by reducing 1+4+...+4^(m-1) modulo three for m coprime to three.
The prefix odd count exceeds 2D_j for j>=1, so the first coefficient
does not truncate (11.5). In general it always gives g_3<=3^O_j.

The eligible-stage formula bounds

    |Delta| < 3k+38,   O_j<=3j^2+116j.

Take K_j=6j^2+232j+20. For k<=K_j,

    3k+38 <= 18j^2+696j+98 < 3^(2j+15)=3^(2D_j-1).

The final inequality holds at j=0 since 98<3^15 and propagates because
the polynomial at j+1 is less than nine times its value at j: their
difference is 144j^2+5532j+70. Thus (11.5) applies throughout this case,
and g_3<9k+114. Positivity and the stage multiplier lower bound give

    |A0|+|B0| >= 2^t_(j+k) P_j (2^(eta*k)-1).

It follows that

    S_3 < 9-rho*j-eta*k+log2(9k+114)
        <=8+log2(123)-rho*(j+k) < 15-rho*j,

using 9k+114<=123*2^(k-1) for k>=1.

For k>K_j, use g_3<=3^O_j instead. The same height lower bound yields

    S_3 <=9-rho*j-k+beta*O_j
         <-11-rho*j-(2-beta)O_j <15-rho*j.

This proves (11.3) for all k, not only the tested period lengths. At j=0
the three-content is one and the elementary bound S_3<9-eta*k suffices.

## What remains after this precise failure

If g_perp is the remaining part of the full gcd, coprime to three, the
actual primitive score is exactly

    S=S_3+log2 g_perp.

Thus (11.3) is NOT a primitive-supplier barrier. It forces any repair
using these whole-stage periods to pay for genuinely new numerical
content: a score at least B at stage j requires

    log2 g_perp > B-15+rho*j.                         (11.6)

Other cuts, other periods, and combinations of forms remain outside
(11.3). No assertion that all formal primitive supply fails is made.

The first test of the numerical-content repair uses full primitive pairs,
with the same original prefix and exact nonzero mismatch valuations. In
204 stages the tested spans 1,2,3,8,32 have maximum primitive score upper
bounds 12,8,7,1,-29. Their largest factors coprime to three are respectively
95,71,1295,431,97. These finite bounds establish no asymptotic exclusion
or supplier. They show exactly what the successful common-tail proof
does not supply once its occurrence is removed.

The larger class's proposed coverage alternative is therefore false as a
formal statement. Its restriction to divergent positive integer histories
is unknown, and no step here turns the matching construction into a
positive integer orbit. The named content-to-occurrence link for L528
remains open at that restriction. The meaningful remaining arithmetic
question is an estimate such as (11.6) forced on a fixed integer history,
or a different form family with its own height and nonzero proof. Neither
is supplied by the formal H2 constraints, by the held fixed-group S-unit
statements, or by the finite favorable forms already retained.
