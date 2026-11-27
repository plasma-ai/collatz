---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/window_limits
desc: "Fixed-window smallness fails before exceptional-subspace counting on a slow ramp, while growing fixed-bank returns retain their length gap."
tags: []
sources: []
created: 2026-10-28T21:52:00Z
updated: 2026-10-28T21:52:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/window_limits

***

These are author-recorded scope bounds for the complete sketch, not a
proof of the cofinal supplier.

## Fixed windows and small hyperplanes

For two complete edges use their three positive summands as a point in
P^2; for three edges use four coordinates in P^3. Exact enumeration
from independent point tuples finds no hyperplane with primitive
coefficient sup-norm at most 2^20 containing four distinct points in any
of the six declared histories. The P^3 check also finds no eligible
rank-two triple. The data and bounded-domain algorithm are retained in
the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|portable evidence]].

The valuation prefilter is exact: a nonzero integer coefficient with
absolute value at most 2^20 has ternary valuation at most twelve. If all
successive coordinate ternary gaps are at least thirteen, any nonzero
coefficient vector gives a unique term of least valuation, precluding a
relation. If the gaps tend to infinity, every fixed rational hyperplane
eventually misses the windows. This requires growing D gaps, not merely
growing binary clocks K.

Neither fact puts these windows in the small-value region of the Subspace
Theorem. Fix r consecutive edges beginning at i, with their clocks o(N_i)
and log2 m_i>=cN_i for c>0. Their full common gcd g is prime to six and
divides m_i and every window toll: the coordinate smooth factors are
units outside two and three. The floor gives log2 g=o(N_i). Write L for
the total binary clock of the window. Using the total sum as height, the
pre-epsilon excess for its primitive positive equation is exactly

    Ex=L-log2 m_i-sum_window log2 C+(r+1)log2 g
      <=-cN_i+o(N_i).

Indeed its source and toll outside product is m_i product C/g^(r+1),
while the primitive endpoint outside factor is m_end/g; dividing its
total height 2^L m_end/g by their product gives the displayed expression.
Using the largest summand as height only decreases Ex. Thus these
points fail the required smallness before any count of exceptional
subspaces could help. A bound on their number also supplies no bound
of 2^20 on their coefficient heights.

The regular-ramp two-edge maximum excess is approximately -904.097607
bits and the shallow-burst maximum approximately -76.002025. The phase-four
K6, phase-four K8 and original-source-one histories have respectively
one, two and five positive finite excesses. Those still owe the epsilon
height term and the theorem constant; they prove no contradiction.

## A chronological construction paying every joining height

Starting at endpoint j, repeatedly take the last earlier endpoint whose
clock is at most half the current clock. Reverse the resulting cuts
0=b_0<...<b_r=j. Then r<=1+log2 N_j and sum_l N_(b_l)<=2N_j.
At its chronological merge the primitive height is

    H_l=2^(N_(b_l)-N_(b_(l-1))) m_(b_l)/g_l,
    g_l=gcd(m_(b_(l-1)),B_(b_(l-1),b_l)).

The fixed-source envelope gives

    sum_l log2 H_l<=(2a-1)N_j+O_(M,c)(log N_j).

This pays the original joining banks. Its actual outside cost still
contains log2 m_(b_(l-1))+log2 B_(b_(l-1),b_l)-2log2 g_l at each merge.
No useful upper bound on the sum of those terms follows. The stronger
all-tree height account in L3817 makes height control automatic whenever
that outside cost is linear.

## Arbitrary-length fixed-bank returns

At a fixed bank m_e=b put A=K_(e-1) and L_t=N_(e+t)-N_e. Positivity and
the complete word bounds give, for every t>=1,

    log2 m_(e+t)>=log2 b+a D_e-L_t
       >=log2 b+.049 A-a K_e+2a-1-L_t.

At an actual return to b the first inequality is strict because its
intervening toll is positive. With L3811's conditional K_e=o(A), this
forces L_t>(.049-o(1))A. It supplies no fixed ratio growth of N_e when
A/N_e tends to zero. A growing union of small windows can meet the
required total length. Consequently arbitrary-length PC_h(b) remains
open on every route through L3797. No finite U_infinity or uniform
growing-support Evertse constant is assumed. The bank-divergent and
macroscopic-jump cases remain separate open inputs too.
