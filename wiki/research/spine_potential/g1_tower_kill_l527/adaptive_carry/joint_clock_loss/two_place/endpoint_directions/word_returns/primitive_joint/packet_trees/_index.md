---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees
desc: "Automatic positive packet-tree heights reduce the fixed-dimensional route to a cofinal outside-cost construction on the same integer word."
tags: []
sources: []
created: 2026-10-28T21:52:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/endpoint_elimination|endpoint_elimination]]: The two-endpoint identity keeps an exact source congruence, while its intervening toll can disappear into a fully charged primitive gcd.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|evidence/]]: Portable exact checks replay ten original integers and verify packet-height identities, root lifts, source lattices and ordering counterexamples.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/finite_controls|finite_controls]]: Exact original-word controls for packet costs, internal content creation, complete-root lifting, and sign-sensitive point heights.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/window_limits|window_limits]]: Fixed-window smallness fails before exceptional-subspace counting on a slow ramp, while growing fixed-bank returns retain their length gap.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
The results here are author-recorded. The positive packet consumer is
proved; its cofinal upper-cost construction, arbitrary-length fixed-bank
obligation, and upstream reduction premises remain open.

## One original path and the complete argument

Keep every letter between consecutive retained deep checkpoints of one
ordinary positive integer orbit. Normalize its complete stretches as

    2^K_i m_(i+1)=3^D_i m_i+C_i,
    N_j=sum_(i<j)K_i, S_j=sum_(i<j)D_i, M=m_0,
    U_j=2^N_j m_j/3^S_j, a=log2(3).

The path sought in the conditional reduction has positive prime-to-six
banks and tolls, D_i,K_i>=h, K_i tending to infinity,
C_i^1000<=2^(951 K_i), and log2(m_j/M)<=(a-1)N_j+c for one fixed c.
The full-prefix row has source 3^S_j M and tolls
2^N_i 3^(S_j-S_(i+1))C_i. Packet trees add disjoint positive subsets of
these leaves. Every leaf is used once, and all primitive divisions use
the full gcd.

1. [[theory/g1_tower/L3794_pointwise_normalized_path_reduction/_index|L3794 supplies the conditional reduction]], retaining its stated lower-orbit premises. Consecutive grouping preserves [[theory/g1_tower/L3810_actual_word_phase_windows/_index|L3810's actual-word phase coupling]]. [GAP 1] Those upstream premises are not proved here.
2. Put delta_i=C_i/(2^K_i m_(i+1))<=2^(-.049 K_i). Then log2(U_j/M)=sum -log2(1-delta_i)=o(j)=o(N_j). A finite limit of U_j is not assumed. The positive source and every original toll remain in the row.
3. [[theory/g1_tower/L3817_source_path_height_account/_index|L3817 proves an automatic height account]] for every tree. At active nodes, where kappa=v2(A+B)-min(v2(A),v2(B))>0, put H=(A+B)/g, Q=out(A/g)out(B/g), g=gcd(A,B). All active nodes lie on the source path; their kappas sum to N_j. With V=sum_active log2 Q and H_star=sum_active log2 H, one has H_star<=V+N_j+log2(m_j/M)<=V+a N_j+c. Thus a linear outside cost already pays all point heights and phase reuse.
4. Evertse's fixed two-coordinate Theorem 2 gives N_j<=V+epsilon H_star+j C_2(epsilon). Since j=o(N_j), it follows uniformly over all trees that liminf min_tree V/N_j>=1. Forms and coefficients are fixed; no growing-support constant or moving-field independence is assumed.
5. [GAP 2: SUP-bare] On cofinal prefixes of this same qualified infinite history, construct trees with V<=(1-delta)N_j for a fixed delta>0. This would contradict step 4. The stronger estimate V<=log2 M+sum log2 C_i+o(N_j) would suffice by the floor. Neither estimate is proved. A hypothetical-history implication of this strength is not refuted by the lower consumer; the pair would exclude that history.
6. [[theory/g1_tower/L3818_packet_root_price_comparison/_index|L3818 transfers any such cheap tree to its complete root]], P_root<=V+o(N_j). A root with first omitted toll p can be lifted with at most two active nodes at cost V_lift<=P_root+log2 m_p+log2 C_0. [GAP 2-root] Produce a root satisfying P_root+log2 m_p<=(1-delta)N_j. An early omitted clock N_p=o(N_j) pays the bank automatically, but existence of a cheap root with that position is unproved.
7. [[theory/g1_tower/L3814_positive_partition_source_position/_index|L3814's complete-root bounds]] and [[theory/g1_tower/L3815_word_content_recoloring_packing/_index|L3815's word-content transport]] give necessary restrictions on a slow path. A cheap root requires a macroscopic ternary gap in its source group and 2 log2 out(g)>=log2 m_j+delta N_j-o(N_j). These restrictions allow sparse cofinal selection and macroscopic recoloring; they do not supply a divisor in the actual source class.
8. The parallel joint-center construction retains both endpoint heights and full content. [[theory/g1_tower/L3819_two_endpoint_source_integrality/_index|L3819 identifies the source congruence lost by two-endpoint elimination]]. [GAP 2-signed] A cofinal small-price intersection with the one original source remains unproved. Algebraic compatibility alone separates neither sign nor multiplier.
9. [GAP 3] Any route through L3797 retains PC_h(b), the arbitrary-length fixed-bank floor-cycle obligation. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/window_limits|Growing departure and fixed-window estimates]] do not settle it. Both bank-divergent slow ramps and macroscopic jumps remain. Conditional on the missing arithmetic input and L3794's upstream premises, L1453's closing coefficient .99-.6 log2(3)>0 applies.

## What the height argument changes

Applying the theorem indiscriminately at every tree node pays an avoidable
loss. At an inactive node the exact normalized three-term functional is
-log2 Q. It contributes no positive binary excess. Applying the theorem
only at active nodes retains the original binary clock while removing
that overcharge. Positivity then supplies the exact telescope

    H_star=V+a D_active+E_active-W_active,
    V+a S_j+log2(U_j/M)-H_star
      =a D_inactive+E_inactive+W_active>=0.

This resolves the independent accumulated-height and phase-selection
obligations. It does not resolve the outside-cost supplier. In particular,
the explicit one-active tree has V=N_j+log2 m_j+O(1): it reaches the
critical rate when log2 m_j=o(N_j), without a fractional improvement.

## Exact failures and continuing construction

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/finite_controls|The actual integer controls]] show that an inactive
addition can create an outside prime consumed by a later active merge,
even when it divides neither an original coefficient nor the final bank.
Thus intermediate contents cannot be substituted for final-root contents.
[[theory/g1_tower/L3820_chronological_packet_optimality/_index|L3820 refutes chronological optimality]], and
[[theory/g1_tower/L3821_prefix_first_packet_optimality/_index|L3821 refutes optimal-prefix-first equality]].
Their valid replacement is the fully charged lift of L3818, without any
optimality assertion.

The next construction to attack is a cofinal root with simultaneously
large outside gcd, an early first omitted clock or a paid joining bank,
and an old enough last source-group carry. The exact first test enumerates
all such root positions on the same six histories and reconstructs every
lift. On the source-one eight-edge control the best root price differs
from the best full tree price; on the deep ramps the original bank remains
expensive. These tests leave the construction open. A new estimate must
use the actual word/source congruence to select a divisor, rather than
inferring its existence from upper bounds on reuse. The two-endpoint
lattice gives an alternative precise place to seek that selection.

The scope of the older failures remains exact: unrestricted smooth sums
of L1457 lack the strict row valuations, raw-grouping failures do not price
the primitive full gcd, and separate primewise choices need not assemble
into one tree. No implication to an independent recognized open problem
is known beyond the conditional Collatz reductions. For suppliers restricted to hypothetical divergent H1 histories, the
conditional reduction and the lower consumer give equivalence to L527,
with the reverse implication vacuous. This supplies no estimate and no
strength classification of the unrestricted loss U. No independently confirmed
keystone is claimed.

## Controls and standing

Seed seven remains admissible and forces a positive theorem constant.
The repeated positive cycle has a linear active-node count. Negative tolls
break the positive point-height substitution, while multiplier five keeps
the positive account but reverses the closing coefficient:
3^60<2^99<5^60. The decisive remaining upper supplier must use the
ternary-positive word; the algebraic identities supply no such separation.
All ten finite histories are controls, not changing-source approximations
to an infinite H1 orbit. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|evidence entry point]]
retains their exact original integers, word letters through every edge,
full primitive costs, and normal-form minima.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|The complete rational-center construction]] gives a parallel
finite parameterization with every height and denominator retained.
It closes the chronological small-target exception in all clock regimes,
computes complete finite minima, and retains the cofinal word-dependent
selection as an explicit open input.
