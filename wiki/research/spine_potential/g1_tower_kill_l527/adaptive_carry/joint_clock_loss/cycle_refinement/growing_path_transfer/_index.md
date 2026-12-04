---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer
desc: Exact transfer failures and finite-length binomial constructions leave the growing-clock integer-path problem open.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/binomial_repairs|binomial_repairs]]: Reverse smooth parameters and nonaligned transitions expose the precise limits of an aligned integer-path construction.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/evidence/_index|evidence/]]: Exact finite graph bounds, full cycle witnesses, a fixed-source path and binomial-family menus with their precise limitations.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/finite_cycles|finite_cycles]]: Finite unit-toll graph maxima have rational upper certificates; constant-multiplier catalogues retain found cycles only.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/transfer|transfer]]: Paid boundaries and grouped repetitions fail to preserve the pointwise toll floor, leaving a fixed-source transfer gap.

***

The generalized-cycle supplier **L3789** asks for one integer $h\ge1$
and one finite $A$ bounding
$$
\frac{.99\sum_iK_i-\sum_i\log_2C_i}{t}
$$
for all positive integer cycles $2^{K_i}m_{i+1}=3^{D_i}m_i+C_i$, whose
banks and tolls are prime to six and whose exponents satisfy $D_i,K_i\ge h$.
Unbounded means at every fixed $h$ would refute it. No such family, and no
uniform bound, is established here.

The growing-path statement **L3797** instead asks whether there exists
one integer $h\ge2$ for which there is **no** infinite sequence starting
at one fixed positive integer $M=m_0$, with all banks and tolls prime to
six, satisfying
$$
2^{K_i}m_{i+1}=3^{D_i}m_i+C_i,\quad D_i,K_i\ge h,\quad K_i\longrightarrow\infty,
$$
$$
C_i^{1000}\le2^{951K_i},\qquad
\log_2m_j-\log_2M\le(\log_2 3-1)\sum_{i<j}K_i+c
$$
for one finite real constant $c$. A refutation must construct a path for
every $h$; its source $M_h$ may depend on $h$ but not on the finite
prefix. The bank sequence is one compatible integer sequence, not a
collection of finite words with separately chosen sources.

The separate conditional consumers of these statements are not proved
or re-examined here. In particular none of the results below is a proof
of [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

## Sketch and exact failure points

1. Whole-word closure determines positive integer banks exactly through
   divisibility of a weighted toll sum. The
   [[theory/g1_tower/L8487_unrestricted_closure_toll_minima/_index|unrestricted-bank optimizers]]
   solve fixed-data minimization, not selection of growing exponent words.
2. [[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_index|Constant-depth unit-toll cycles]]
   form an included family with loss greater than $.99d\log_2 3$.
   **[GAP 1]** At every floor, constructing such cycles for unbounded $d$
   remains open. [Finite cycle checks](finite_cycles.md) supply exact
   witnesses and finite graph maxima, with no scaling conclusion.
3. The [[theory/g1_tower/L8485_uniform_path_cycle_equivalence/_index|unrestricted path/cycle equivalence]]
   uses paid entry and closing edges.
   [[theory/g1_tower/L8492_pointwise_boundary_preservation/_index|The canonical closing edge does not preserve the pointwise floor]].
   Repeating a fixed cycle leaves bounded clocks, while grouping whole
   turns eventually violates the floor. **[GAP 2]** A transfer to L3797
   needs floor-preserving access and return, clocks tending to infinity,
   and the same fixed source and growth envelope. None is supplied by
   the unrestricted equivalence; see [the transfer calculation](transfer.md).
4. An explicit smooth-binomial parametrization does produce exact integer
   edges while increasing the binary valuation.
   [[theory/g1_tower/L8491_aligned_binomial_path_finiteness/_index|Its aligned paths have finite length]]
   from every fixed parameter under the pointwise floor. Reversing the
   smooth base spends a second finite exponent. The tested switching and
   nonaligned relaxations supply no replenishing parameter law.
   **[GAP 3]** They require an explicit compatible infinite family or a
   proved replacement invariant; see [the repairs](binomial_repairs.md).
5. An order-free bound on smooth parts cannot fill a uniform dimension
   cost: [[theory/g1_tower/L8490_order_free_smooth_sum_loss/_index|distinct smooth sums give counterexamples]].
   This refutes that specified shortcut, not a genuinely ordered estimate.

The target remains open at exclusion or construction of a compatible
infinite integer path satisfying all three restrictions. The exact
transfer link is broken, and the aligned replacement is finite. The
first-tested relaxations have no demonstrated construction that repairs
that link. Enlarging their finite menus would not itself move it.

## Integrality, controls and standing

The closure criterion, edge replays, rational graph certificates and
parameter identities use ordinary positive integers. Native and
negative-three use units modulo six; natural-five uses units modulo ten.
The sign is retained in every decisive equation. None of these generalized
objects is asserted to be an actual orbit cycle, and the controls do not
supply an actual-orbit consumer.

All arguments and checks here have author-recorded standing. The
[evidence](evidence/_index.md) supports the precise finite assertions;
it supplies neither an infinite path nor a proof of the full target.
