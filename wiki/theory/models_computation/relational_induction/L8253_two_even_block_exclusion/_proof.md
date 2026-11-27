---
name: theory/models_computation/relational_induction/L8253_two_even_block_exclusion/_proof
desc: "An exact complete finite box excludes full-guard heads with at most two even blocks, including finite price intervals."
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# theory/models_computation/relational_induction/L8253_two_even_block_exclusion/_proof

***

Use [[theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction/_index|L8252's full-carry prefix reduction]]
with g=287, E=171, J=460, W0=2^168, original price
n=kappa W+eta, and reachable Ystar from its source family.
Write y=Ystar-5. This proof excludes words integral on the full
ternary guard, not words selected on a deeper subprogression.

Remove a maximal trailing O block. Leading E letters in the remaining
prefix can be deleted: their native images are smaller positive heads
with the same endpoint and no new ternary guard. A prefix with no O
letters cannot pay by the total-odd-count inequality k>R. Adjacent
E blocks separated by zero O letters combine. Thus prefixes with at
most two nonempty E blocks reduce to

    P=O^a E^e, or P=O^a E^e O^b E^f,

where every displayed exponent is positive. They meet
T^i(n0)=3^i W/2^i-1, with 0<=i<=460. In each case the
largest odd count permitted by the full guard minimizes the slope and
the lower bound from L8252.

## One even block

Here e<=171. The necessary total odd inequality gives a>i. Before
the variable term has exhausted its factor 3^i, the anchor of the
inverse E^e is -2^e; therefore i<=v3(2^e-1). The largest possible
odd count on the full ternary progression is

    a_max=min(g+i,v3(2^e*3^i*y+(1-2^e)*2^i)).

Its slope relative to W is alpha=2^e*(2/3)^(a_max-i).
There are exactly 297 pairs (e,i) in the complete stated range.
Exact integer and rational evaluation gives minimum alpha=2, and in
every case

    alpha>kappa,
    (alpha-kappa)*W0-2^e-eta>0.                 (1)

The full-carry lower bound h>=alpha W-2^e proves h>n on every
W>=W0. Smaller a only raises that lower bound. Values a_max=0
may be retained as a harmless overestimate of the candidate set.

## Two even blocks

Here e+f<=171. For each 0<=i<=460 and 1<=f<=170, put

    q1=2^f*3^i*y+(1-2^f)*2^i,
    b_max=min(v3(q1),g+i).

For every 1<=b<=b_max and 1<=e<=171-f, put

    z1=2^b*(q1/3^b)-2^i,
    q2=2^e*z1+2^i,
    a_max=min(v3(q2),g+i-b).

These formulas are exact inverse E^f,O^b,E^e,O^a arithmetic
with the common power-of-two denominator cleared. The ceilings g+i
and g+i-b are the valuations of the progression differences. Thus
they describe the entire allowed ternary guard, including the cases in
which the displayed representative has extra valuation. Each zero
odd count is discarded; a_max+b-i<=0 is impossible for a paying
head by L8252.

The remaining slope and whole-value bound are

    alpha=2^(e+f)*(2/3)^(a_max+b-i),
    h>=alpha W-2^(e+f).

The retained executable evidence traverses all 4832899 quadruples
(i,f,b,e) in this finite box, without an anchor-pruning assumption.
For every candidate with a_max>=1 and a_max+b-i>0 it checks

    alpha>kappa,
    (alpha-kappa)*W0-2^(e+f)-eta>0.              (2)

The minimum slope is 2048/729 at (i,a,e,b,f)=(1,4,1,3,4).
Equations (1) and (2) use exact fractions. The executable finite
calculation, together with the proved exhaustive bounds, is the
author-recorded warrant for these arithmetic inequalities. It is not an
independent examination or a formal proof.

Because W>=W0, the inequalities exclude the original price even on
a bounded interval of actual integer members. They exclude no prefix
with three or more E blocks, no deeper ternary guard, and no meeting
after the odd-run exit. In particular this finite complete class
exclusion is not a convergence obstruction for the actual source.
