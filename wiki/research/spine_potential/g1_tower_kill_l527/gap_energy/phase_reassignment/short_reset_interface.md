---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/short_reset_interface
desc: A fixed-source H1 selector supplies positive depth mass at short good resets, but does not supply useful partition gcds or signed transfer residues.
tags: []
sources: []
created: 2026-10-27T12:30:00Z
updated: 2026-10-27T12:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/short_reset_interface

This conditional, author-recorded argument refines the cofinal terminal
input in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/grouping_interface|grouping interface]].
Its hypotheses concern one hypothetical divergent positive integer orbit
with pd depths d_i tending to infinity. It is not an existence claim for
such an orbit. The fixed-term input is consumed at the standing recorded
on its claim page.

Use complete exit-to-anchor stretches, with gap G_i, odd count o_i,
even count E_i=G_i-o_i, positive odd toll A_i, and

    D_i=d_i+o_i, K_i=G_i+d_(i+1),
    N_j=sum_(i<j)K_i, L_i=d_i+K_i,
    alpha=log2(3), p=(alpha-1)/alpha,
    eta=1/32, r=589/576.

Call edge i good if D_i-v3(A_i)>eta d_i. For fixed epsilon>0 let
S_j(epsilon) be the sum of d_i over good i<j satisfying
L_i<epsilon N_(i+1). Then

    liminf_(j->infinity) S_j(epsilon)/N_j
      >=(1-1/r)(2/5-p)>0.                              (1)

## Proof with fixed-dimensional constants

The complete affine toll satisfies A_i<3^o_i 2^E_i. At a bad edge,
v3(A_i)>=o_i+(31/32)d_i, so E_i>alpha(31/32)d_i. The pd exit
geometry
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]]
gives G_i<(3/2)d_(i+1). Since alpha>19/12,

    d_(i+1)>(2alpha/3)(31/32)d_i>r d_i.                (2)

Fix theta>0 and a positive integer k before letting j tend to infinity.
Let a be the first index with N_a>=theta N_j. The exit geometry also
gives sum_(h=1..j)d_h>(2/5)N_j, while the part before d_a is less
than theta N_j. Thus the depths d_a,...,d_j have total greater than
(2/5-theta)N_j. Divide them into blocks at good edges. Within a block,
successive depths grow by a factor greater than r.

A long good edge in this suffix has

    epsilon theta N_j<=L_i<d_i+(5/2)d_(i+1).

It touches a depth greater than (2epsilon theta/7)N_j. Since
sum_(h=1..j)d_h<=N_j and each depth touches at most two edges, there
are fewer than 7/(epsilon theta) such edges. Blocks ending at short
good edges have total depth at most S_j(epsilon)/(1-1/r).
From every other block retain its last k depths. Their total number is
at most k(ceil(7/(epsilon theta))+1), fixed as j grows.

The fixed-term concentration result
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]
bounds the sum of this fixed number of depths by (p+o(1))N_j.
The omitted geometric tails contribute at most
r^(-k)N_j/(1-1/r). Therefore

    2/5-theta <= S_j(epsilon)/((1-1/r)N_j)
                 +p+o(1)+r^(-k)/(1-1/r).

Take the lower limit in j first, then theta down to zero and k to
infinity. This proves (1). In particular no constant from L1452 is
silently made uniform in a growing number of depths.

## What the selector supplies

For every fixed epsilon the selected depth mass is positive. A diagonal
choice therefore gives cofinally good edges with L_i/N_(i+1) tending
to zero. There K_i, D_i and log A_i are o(N_(i+1)), while

    D_i-v3(A_i)>d_i/32 -> infinity.                    (3)

In the anchor chart all previous original terms are divisible by
3^D_i relative to the last toll's raw phase. Hence (3) makes the
last toll uniquely lower than every earlier term. The normalization
in
[[theory/g1_tower/L3831_paid_toll_normalization/_index|L3831]]
does not merge it. After the bounded original-source absorption, it
remains the last singleton and N-b_m=K_i=o(N).

This removes a separate diffuse-mesh assumption from the two-group
bound in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_accounting|signed accounting]].
A positive two-group compression retaining Phi>=delta N-O(1) would
need log out(g)>=delta N/2-o(N). The selector itself does not force
such a gcd or any useful transfer residue. Positive depth mass for one
property does not imply an intersection with a second unproved guard.

The original-bank price
[[theory/g1_tower/L3834_original_bank_lift_price/_index|L3834]]
also prevents treating A_i=2^o(N) as a free nonzero lattice value:
an outside divisor g=2^(cN-o(N)) requires an outside multiplier
at least g/gcd(g,A_i)=2^(cN-o(N)). This identifies a missing input,
not a contradiction in the positive group equation.

The use of one positive integer supplies the fixed prefix coefficients,
positive toll bounds and the actual pd geometry. The signed 3x-1 chart
does not inherit the positive-toll comparisons. For multiplier five,
the analogous 2/5-(log2(5)-1)/log2(5) is negative, so (1) supplies
no positive depth mass. These controls do not inherit the L527 argument.
