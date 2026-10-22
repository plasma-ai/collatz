---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching
desc: |
  Opposite triangular max-plus maps retain repeated internal switching.
  A uniform obstruction rejects a unit ceiling on zero diagonals.
  Raising both digit slopes still permits an exact comparison test,
  but local relations and fixed-window selectors fail. A separate
  provisional premise rejects the same complete scalar reader.
tags: []
sources: []
created: 2026-10-21T16:02:37Z
updated: 2026-10-21T16:02:37Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching

This is a concrete coefficient construction in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
SAT sketch]], outside the ordinary arithmetic rejected by
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|L962]].
It uses canonical positive words throughout. The sought product is a
weakly decreasing coercive rank, not merely a comparison algorithm.

## Sparse switching with exact boundaries

Use dimension three, memory one and max-plus arithmetic over rational
numbers with an absent-path value `-infinity`. The memory q is the
previous input bit. A zero digit uses a full upper triangular matrix
and a one digit uses a full lower triangular matrix:

\[
 A_{q,0}=\begin{pmatrix}
  1&a_q&b_q\\-\infty&c_q&d_q\\-\infty&-\infty&e_q
 \end{pmatrix},\qquad
 A_{q,1}=\begin{pmatrix}
  1&-\infty&-\infty\\f_q&g_q&-\infty\\h_q&i_q&j_q
 \end{pmatrix}.                                \tag{1}
\]

Every displayed letter is a finite rational number. Initial rows have
first coordinate one and terminal columns first coordinate zero;
all their other coordinates are finite rational numbers. The rank is
the whole-word product as in the ordered sketch. Its persistent state
zero path proves `R(n)>=bitlength(n)` independently of the signs of
the other weights. The scalar ordering is ordinary real order.

Both triangular directions are used, so a path can change its internal
state arbitrarily often as the input digits alternate. This differs
from a common upper triangular support, in which each path changes
state at most twice. It also differs from a finite maximum of additive
window costs. No successful depth-two coefficients are asserted.

The complete comparisons retain the numerical low prefix, the last
input bit one, the entire output carry, and shorter canonical inputs.
A nonincreasing rank on every allowed input n>=2 would imply
`bitlength(T^t(n))<=max(2,R(n))` on every capped orbit. A certificate
for every finite cap would exclude both growth cases of SAT. A
fixed-cap certificate alone would not finish that implication.

For the depth-one calibration, set every finite matrix entry to one,
use initial rows `(1,1,1)` and `(1,2,2)`, and zero terminal columns.
The maximum path weight is exactly length plus parity: every step
adds one, and the state with greatest initial value has a self-loop
at every digit. An even step loses one binary digit and adds at most
one parity unit. An allowed odd input is one modulo four, so its
output is even and gains at most one digit. Thus the rank decreases
weakly on every guarded depth-one step. The same support therefore
has an exact positive control before the depth-two attempts.

## The unit-diagonal attempt cannot work

Setting every diagonal in (1) equal to one makes constant-bit powers
easy to compare. Subtract one from every finite entry of a digit
matrix. The resulting triangular matrix has zero diagonal, and any
path has at most two strict changes of state. Its powers stabilize
after two factors: any shorter path can be padded with zero loops,
and no longer path can add another strict change.

This simplification also destroys a necessary supply of rank. Put

\[
 n_0=2^{S+3m}-5,\qquad n_m=9^m2^S-5,
 \qquad S\ge8.                                \tag{2}
\]

These are joined by m actual guarded `110` segments. Their intermediate
endpoints are `9^j2^(S+3(m-j))-5`. The low-first input word is
`110` followed by `S+3m-3` ones. With unit diagonal on the steady
one matrix, its normalized powers stabilize, so

\[
 R(n_0)=S+3m+O(1).
\]

The coercive path gives
`R(n_m)>=bitlength(n_m)=m log_2(9)+O(1)`. Since `9>8`, the
output eventually exceeds the input rank. This is one actual finite
positive segment for each m, with no merging of different integers.
It rejects the unit-diagonal construction in every finite dimension
with triangular steady one powers, independently of the local
simulation conditions.

More generally, if such a product has asymptotic one-run slope gamma
on these inputs, a necessary condition is

\[
 \gamma\ge\frac{\log_2 9}{3}.                  \tag{3}
\]

This is a necessary slope, not a sufficient decrease criterion.
An exact whole-word synthesis with unit diagonals produced twelve
finite sample fits, each defeated by an actual guarded input of at
most eight bits. The analytic argument (2) rejects every possible
repair inside that unit-diagonal class; those finite failures alone
would not have done so.

**Post-mortem.** Unit slopes made the comparison finite at the price
of eliminating the payment required by a long maximal-depth run.
Increasing the number of sample constraints cannot repair that
choice. A higher one slope is necessary. Its interaction with the zero
slope must also be checked; raising that diagonal alone does not work.

## Raising only the one slope fails uniformly

Impose instead

\[
 c_q,e_q\le1,\qquad j_q\ge\max(1,g_q).           \tag{4}
\]

The first state has greatest diagonal weight for a zero, and the last
state has greatest diagonal weight for a one. Each can reach every
output coordinate in its triangular direction. The steady one slope
is j_1, which can satisfy (3). A rational lower normalization such as
`j_1>=17/16` is a sufficient slope choice for a search, not a necessary
bound and not a proof of decrease. Indeed `2^51>9^16` shows that this
rational exceeds the right side of (3). Twenty exact finite sample fits
with zero diagonals one and one diagonals `(1,1,4/3)` each have a
retained actual positive counterexample.

The analytic obstruction is stronger than those twenty failures.
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|L963]]
rejects every finite memory and dimension with the opposite full
triangular supports, a persistent state-zero length path and all zero
diagonals at most one. The one diagonals and all other finite weights
are unrestricted real numbers. It therefore rejects (1), (4).

Its deciding test uses actual multiplier loops. At every odd period
length L at least the memory, a weak rank would equate the max-plus
cycle rates of w and `9w mod (2^L-1)`. The word with one isolated one
has rate at most `L+O(1)`, uniformly in L, because all other factors
are upper triangular with diagonal at most one. Powers of nine exhaust
the residues one modulo eight at each power-of-two modulus. One such
power can have an arbitrarily long prescribed low one-run. A path
enters a state with steady one slope gamma>1, collects its excess on
that run, and returns to the persistent state-zero path for all
remaining bits. Its rate exceeds `L+O(1)`, contradicting the periodic
equality. If no such higher one slope exists, the long actual segment
(2) already contradicts coercivity. Both arguments use canonical
positive finite segments; neither constructs an infinite positive orbit.

**Post-mortem.** Paying for long one-runs while keeping all zero slopes
at the length baseline is inconsistent with exact positive carry
dynamics. More memory, states, coefficient magnitude or sample words
cannot repair that template. Raise the zero slope as well, change the
support, or replace universal guarded-step decrease by a proved
whole-future condition. The first alternative is tested below.

## A construction with both endpoint slopes free

Use instead

\[
 A_{q,0}=\begin{pmatrix}
  \alpha&a_q&b_q\\-\infty&1&c_q\\-\infty&-\infty&1
 \end{pmatrix},\qquad
 A_{q,1}=\begin{pmatrix}
  1&-\infty&-\infty\\d_q&1&-\infty\\e_q&f_q&\beta
 \end{pmatrix},\qquad \alpha,\beta\ge1.        \tag{5}
\]

The diagonal parameters are independent of q; the finite off-diagonal
weights are arbitrary rationals. Take every initial coordinate at
least one and every terminal coordinate zero. Staying in any fixed
state gives at least one per digit, hence the whole product is again
coercive. A two-state variant deletes the middle state. Raising alpha
above one removes L963's zero-ceiling hypothesis. No decreasing
coefficient set is claimed for either dimension.

For every fixed rational choice in (5), whole-word comparison reduces
to a finite graph. The endpoint with the greatest diagonal can reach
every coordinate in its triangular direction. The following argument
retains unequal slopes instead of imposing the rejected unit ceiling.

Normalize a finite row by subtracting its first coordinate. A product
of a full upper and a full lower triangular matrix, in either order,
has every entry finite. For a finite matrix P and any finite row v,
the difference between output coordinates j and zero lies between
the minimum and maximum of `P_(ij)-P_(i0)` over i. Thus every change
between matrix-read digits resets the normalized row into a fixed
bounded box, independently of the incoming row. A change at the second
input digit acts on one of the fixed initial rows and also gives a
bounded set. Only finitely many such products occur, because the
memory has two states.

Between changes, after the first digit the same triangular matrix A
is repeated. Let lambda be its greatest diagonal, attained at the
endpoint state t that can reach every coordinate. Let M bound the
absolute values of its finite entries. In h factors any path changes
state at most twice, and its diagonal weights are at most lambda.
For h>=1, therefore,

\[
 \begin{split}
 (vA^h)_j&\le\max_i v_i+h\lambda+4M,\\
 (vA^h)_j&\ge v_t+(h-1)\lambda+A_{tj}
           \ge\min_i v_i+h\lambda-2M.
 \end{split}                                   \tag{6}
\]

The same bound covers the initial constant run, whose incoming row
is one of two fixed rows. The bounded box after every change and
(6) give a uniform bound on all relative coordinates, independent
of the word length. Clear the finitely many rational denominators.
All normalized rows then lie in a bounded integer lattice, hence
in a finite set. This proof does not require equal run slopes.

For a candidate, combine the two normalized rows with the exact input
and output carry state, recording the difference of their first-coordinate
increments as the edge cost. Include the actual prefix cost and the
complete flushed terminal cost. A negative accepting path refutes the
candidate. A reachable negative cycle can be repeated until it gives
such a path: from every reachable state, appending an input one gives
a canonical accepting input and a complete output flush. If neither
exists, shortest-path inequalities prove the full guarded comparison.
A computational state limit is no verdict.

## Actual coefficient attempts and their post-mortems

The full support (1), without (4), was first tested using the ordered
sketch's sufficient local comparison matrices. An unbounded rational
run and a run with digit and boundary entries confined to `[-3,3]`
both supplied no verdict. Their sufficient comparison relations need
not exist even when whole-word decrease holds. The replacement therefore
tests the word comparisons directly; enlarging a coefficient box would
not resolve that logical difference.

The [retained exact inputs](evidence/assets/sparse_word_counterexamples.json)
and [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/evidence/_index|checker]]
record the following actual-word tests. Each candidate fits every allowed
input `2<=n<32`, except the final row, which fits `2<=n<64`.
Within each row it also fits all earlier counterexamples. Arithmetic
is rational throughout, and the refuting steps satisfy the depth-two
guard.

| Construction | Retained candidates | Actual failures |
| --- | --- | --- |
| Three states, all diagonals one | 12 | Inputs of at most eight bits; the whole class fails by (2). |
| Three states, zero diagonals one and one slopes `(1,1,4/3)` | 20 | Inputs of at most twelve bits; L963 rejects the parameter repair. |
| Two states, both endpoint slopes `4/3` | 1 | `R(121)=12<40/3=R(182)`. |
| Three states, both slopes free and at least `17/16` | 2 | `R(73)=133/16<67/8=R(110)`; then `R(4194310)=97/4<3105/128=R(2097155)`. |
| Three states, free slopes and complete even controls | 1 | `R(73)=443/52<999/104=R(110)`. |

The rational bound `17/16` is a sufficient search choice for the
necessary one slope in (3), not a necessary restriction on (5).
For the last row alpha is only required to be at least one. The
additional even controls are the componentwise inequalities

\[
 u_0 A_{0,b}\ge u_b,\qquad b\in\{0,1\}.       \tag{7}
\]

They prove `R(2n)>=R(n)` for every positive n: after reading the
first bit b of n, both words have the same memory, suffix and terminal
column, so monotonicity carries (7) through the entire remaining word.
The retained last candidate satisfies (7) exactly. Its odd failure
therefore remains after the even branch has been handled uniformly.

**Post-mortem.** Larger slopes on both digits escape the uniform
zero-ceiling proof but have not supplied the needed odd-word coupling.
The even failure in the second free-slope candidate motivates (7);
the resulting odd failure shows that this repair alone is insufficient.
The three-state coefficient attempts then supplied no further verdict.
The finite failures reject their exact coefficients, not the family
(5). No solver infeasibility report is used as a class exclusion.

## Remaining implication and next discrimination

The finite fits alone do not settle the existence of decreasing
coefficients in (5). A full comparison would need (7), every carry
state, shorter word and terminal flush. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling|structural
local coupling]] is decided: when alpha,beta>1, carry one and
its two constant continuations force every relation entry into two
different input rows. No relations of the ordered criterion's form
exist. This does not refute whole-word comparison, which can choose
different maximizing input paths for different continuations.

Increasing the local relation supports or coefficient range cannot
repair that contradiction. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|anticipatory
test]] rejects fixed-window input-path selectors and states a separate
provisional obstruction to the complete scalar reader (5), including
its two-state version. Conditional on that stronger premise, a new
comparison certificate for the same universal reader cannot suffice.
A different ordered reader or a theorem restricting the actual
whole-future language is needed. Neither is supplied by the local
or finite-fit arguments on this page. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|unequal-time
coalescence replacement]] constructs actual smaller capped paths on
selected classes, but leaves the required arrival and size control
on a fixed orbit open. A larger finite sample supplies none of these
missing implications.

After a depth-two success, a parameterized construction for every
finite B remains. A finite fit, a larger state exploration and a
complete comparison procedure do not by themselves advance that
all-depth coefficient link. The whole-future alternative also remains
open and would require a proved restriction on one positive orbit.

All arguments are author-recorded by Plasma AI. No new divergent-orbit
case is excluded.
