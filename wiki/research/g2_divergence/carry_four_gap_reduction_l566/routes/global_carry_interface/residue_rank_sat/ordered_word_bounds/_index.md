---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds
desc: |
  Ordered max-plus products preserve digit order beyond finite window
  counts. Joint readouts, complementary ordinary mixtures and every
  single positive two-state product fail. Sparse switching with a unit
  zero-slope ceiling also fails. With both slopes raised, local
  coupling and fixed-window anticipatory selectors fail. A separate
  provisional obstruction also rejects the same universal scalar reader.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T22:19:19Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling|carry_coupling]]: Constant continuations force incompatible input states in a local
max-plus simulation at carry one. This rejects that certificate for
the both-slope family. The argument alone does not reject its scalar
whole-word reader.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/evidence/_index|evidence/]]: A rational max-plus depth-one certificate checks complete carry-graph
coverage and coercivity. Exact ordinary-matrix carry loops check
spectral conflicts, and retained dense and sparse candidates have
exact positive counterexamples with all boundary digits included.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|lookahead/]]: One future bit resolves the sparse support conflict at carry one.
But any finite collection of fixed-window input-path selectors loses
word order again and cannot certify the odd comparisons, even with
uniform even-step control. A separate provisional whole-reader
obstruction requires a different reader or a whole-future domain.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative|multiplicative]]: Ordinary products retain digit order, but every single strictly
positive two-state product fails on actual words. Specified finite
mixtures also fail; sparse pairs, larger dimensions and general
noncomplementary mixtures remain outside the arguments.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|sparse_switching]]: Opposite triangular max-plus maps retain repeated internal switching.
A uniform obstruction rejects a unit ceiling on zero diagonals.
Raising both digit slopes still permits an exact comparison test,
but local relations and fixed-window selectors fail. A separate
provisional premise rejects the same complete scalar reader.

***

This is the replacement construction in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]] after
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958's
all-memory obstruction to profile readouts]]. The object is still
one canonical finite positive binary word. Internal matrix states
can change during its reading, which preserves information beyond
the totals of its fixed-length blocks.

## Ordered interpretation and sufficient inequalities

Fix a cap `B`, memory `K>=1`, dimension `d>=1`, and
`S>=max(K,B+1)`. Work over the max-plus semiring
`Q union {-infinity}`: addition is maximum and multiplication is
ordinary addition, with the usual absent-path convention. Order is
componentwise ordinary order. Choose `d` by `d` matrices `A_(q,b)`,
initial rows `u_b`, and terminal columns `h_q`, where
`q modulo 2^K` records the last read bits and `b` is a bit.

For the canonical low-to-high word `b_0,...,b_(ell-1)`, set

\[
 R(n)=u_{b_0} A_{q_0,b_1}\cdots
       A_{q_{\ell-2},b_{\ell-1}} h_{q_{\ell-1}},
 \quad q_0=b_0,\quad q_i=2q_{i-1}+b_i\bmod2^K.      \tag{1}
\]

Designate state zero as a binary-length path:
`u_b[0]=1`, `A_(q,b)[0,0]=1` and `h_q[0]=0`.
Then (1) is finite and `R(n)>=ell`. All other finite coefficients
may be signed rationals; absent entries are permitted.

Use the exact even and odd carry graphs of
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer|the
canonical simulation]]. For an even input the fixed prefixes are
`(0,b)` and `(b)`, and the common continuation updates the same
memory on both sides. For an odd input, fix every allowed numerical
residue modulo `2^S`, consume its `S` input bits and `S-1` output
bits using `T(2p+1)=3p+2`, and use all reachable carry states.
An edge reads input `e`, emits output `f`, and updates both memories
and the exact carry. Acceptance requires the actual last input bit
to be one; the complete carry is appended to the output.

For each comparison graph and each state `z`, choose a max-plus
matrix `P_z`. Let `v_i,v_o` be the row values of the two fixed
prefixes. At an accepting state let `H_o(z)` be the output column
obtained by processing the entire final carry and then the terminal
column. Require every entry of the following inequalities:

\[
 \begin{aligned}
 v_i P_{z_0}&\ge v_o,                              &&\text{initial},\\
 A_{q_i,e}P_{z'}&\ge P_z A_{q_o,f},                 &&\text{each edge},\\
 h_{q_i}&\ge P_z H_o(z),                            &&\text{each acceptance}.
 \end{aligned}                                     \tag{2}
\]

Also compare (1) directly on the finitely many allowed odd inputs
`3<=n<2^(S-1)` whose canonical words are shorter than the fixed
prefix. No padding zero is silently accepted as a positive boundary.
These are exactly the local inequalities tested, with no coefficient
bound and with explicit finite supports for absent entries.

The proof of sufficiency is direct. After each pair of prefixes,
maintain `v_i P_z>=v_o`. The edge inequality gives

\[
 v_i A_{q_i,e}P_{z'}\ge v_iP_z A_{q_o,f}
                         \ge v_o A_{q_o,f}.         \tag{3}
\]

Monotonicity of max-plus multiplication justifies both comparisons.
At acceptance, the terminal inequality gives `R(n)>=R(T(n))`.
The fixed prefixes, complete reachable graphs, accepting endpoints
and short-word comparisons cover every guarded step with input
`n>=2`.
Thus an entire capped orbit is bounded by its initial rank through
`bitlength(T^t(n))<=max(2,R(n))`. The extra two covers an initial
one and the ordinary `{1,2}` continuation; the comparisons exclude
the direct initial step `1 -> 2`. Both growth cases are covered.

For any fixed finite rational coefficient certificate, the maximum
weight of a length-`ell` path is at most `C ell+C_0` for suitable
constants. Consequently this route would give a polynomial excursion
bound at that cap. This is a sufficient statement stronger than
nondivergence, not a theorem that (2) has a solution.

## Why the obstruction does not already decide this class

Diagonal matrices in (1) only give a finite maximum of additive
costs, and L958 rules them out for `B>=2`, independently of any
simulation choice. General products can do more. A three-state
upper triangular automaton can have value

\[
 \operatorname{bitlength}(n)+
 \text{length of the longest zero run in its binary word}.          \tag{4}
\]

To see this, let the states mean before, inside and after a chosen
zero run. Every read bit has weight one. Entering or remaining
inside the run is possible only on zero and gives one extra unit;
exiting it gives no extra unit. Start before the run and accept in
any state. Staying before throughout supplies the length baseline.
This describes fixed rational max-plus matrices, with no variable
number of states.

For any proposed finite window `K` and residue width `s`, take
`N>=max(K,s)`. The two low-to-high words

\[
 1\,0^N\,1\,0^{N+2}\,1,
 \qquad 1\,0^{N+1}\,1\,0^{N+1}\,1                 \tag{5}
\]

have the same first and final states, all the same `K`-memory
transition counts, and the same low residue modulo `2^s`.
Moving one zero between the two runs changes only occurrences of
the zero self-loop, whose total stays fixed. Yet (4) differs by one.
Hence the ordered class is not contained in any class L958 excludes.
The example (4) is only a separation of classes: it increases on
the allowed step `3 -> 5` and is not a SAT bound.

## The longest-run construction fails on actual words

The run-tracking example (4) suggests using both longest zero and
one runs to pay for multiplication. This is a distinct ordered
proposal outside L958. Its strongest readout version nevertheless
fails by
[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_index|L959]],
proved directly without the circulation-lattice premise. For every
fixed low-residue width `s`, it constructs a fixed `r` such that
every sufficiently large length `L` has an actual positive `110`
segment with endpoint statistics

\[
 (L,r,r,-5\bmod2^s)\longmapsto
 (L+1,r,r,-5\bmod2^s),                             \tag{6}
\]

where the entries are binary length, longest zero run, longest one
run and the low residue. Four explicit carry blocks set the maxima
on both sides; carry loops of lengths three and four supply every
large length; the full carry flush supplies the extra output bit.
All intermediate inputs are actual positive integers of depth at
most two.

Every coercive function of these four statistics, including arbitrary
finite maxima or nonlinear readouts, would consequently have to be
nonincreasing as `L` grows. That is impossible. The
[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence/_index|exact
block controls]] also check the positive boundary, complete flush
and common residue.

**Post-mortem.** Retaining one kind of digit order is not sufficient
by itself. A proposed payment from the longest zero or one run can
be fixed in a bounded part of the word, while an arbitrarily long
middle continuation keeps those maxima unchanged. The actual
three-step comparison still gains one bit. More coefficients,
nonlinear readouts or a larger low-residue modulus cannot repair
this stated family. General weighted automata may depend on the
middle continuation and remain outside the result.
Neither L958 nor L959 alone excludes a *joint* readout of window
counts and longest runs: each proof preserves only its own specified
data. The separate construction in
[[theory/g2_divergence/L960_joint_profile_run_rank_obstruction/_index|L960]]
does preserve the joint data. It uses a complete Euler circuit as
its pump, and realizes the signed flows by bounded-length decorated
circuits after a common run-setting walk. Both longest runs stay
fixed while the profiles gain a common positive circulation. This
rejects arbitrary readouts of the joint data at every memory and
fixed low residue, without identifying successive integers.

## Calibration, other probes and the remaining link

An exact `B=K=1`, `d=S=2` diagonal certificate satisfies all of
(2). Its value is binary length plus parity. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/evidence/_index|retained
replay]] checks every graph state, edge and flushed boundary using
exact rational arithmetic. This calibrates the orientation and the
positive-language coverage; it does not provide a depth-two instance.

At `B=2`, probes of (2) used rational finite weights without a
coefficient box. Two-dimensional upper triangular digit matrices
at `K=1` returned infeasible without a retained infeasibility
certificate. Two-dimensional dense matrices at `K=2`, and
three-dimensional upper triangular matrices at `K=3`, supplied no
verdict. In these probes every permitted triangular or dense entry
was finite, while the support of each relation `P_z` was variable.
No claim about all supports, dimensions or ordered ranks follows.

**Post-mortem.** The block-profile failure is a reason to retain
order, but it does not construct an order-sensitive decreasing
quantity. The depth-one certificate checks the simulation direction;
the depth-two probes have isolated no exact inconsistent subsystem
and found no certificate. The local matrix simulation itself may be
stronger than comparison of the two whole-word values. These are
separate unresolved questions, not a failed positive-integer interface.

The joint candidate tested by L960 is

\[
 R(n)=\max\bigl(\operatorname{bitlength}(n),
       \max_j\{C_j(P_K(n))+\beta_j Z(n)+\gamma_j O(n)\}\bigr),
 \qquad \beta_j,\gamma_j\ge0,                       \tag{7}
\]

with rational signed additive costs `C_j`, and `Z,O` the two longest
runs. A product of two three-state run automata computes each
nonnegative weighted run sum; additive window costs can be carried
on its edges. A disjoint choice of finitely many such components
and the length path realizes (7) as an ordered max-plus product.
This fixes an actual finite support pattern, but L960 rules out
even its unrestricted whole-word comparison. The failure therefore
does not arise from the sufficient simulation inequalities (2).

**Post-mortem.** Adding maxima to transition counts still permits
the expanding profile identifications. Constant-bit pumping was
insufficient to prove this: it changes the longest run. A complete
carry circuit supplies the different pump, and distributing the
remaining simple cycles among bounded decorations supplies the
essential run control. Increasing window memory, the number of
components, or the two run coefficients cannot repair (7). The
replacement must depend on the order within the long middle word,
or use a proved whole-future restriction.

One direct attack on genuinely switching products removes the extra
local relation matrices entirely. For dense rational two-state
matrices, normalize a row `(v_0,v_1)` to its difference `d=v_1-v_0`.
Reading a matrix `A` changes it to

\[
 d'=\max(A_{01},d+A_{11})-\max(A_{00},d+A_{10}).     \tag{8}
\]

This lies between `A_(01)-A_(00)` and `A_(11)-A_(10)`.
After clearing the finitely many coefficient denominators, the
reachable differences belong to a finite integer interval. Keep
the added first-coordinate weight as an edge cost. The exact
comparison of input and output ranks then uses their two finite
difference states, the carry, the window memories, and the complete
terminal flush. A negative accepting path or a reachable negative
cycle supplies an actual positive counterexample. Every reachable
comparison state has an accepting continuation: append an input one
and flush the complete output carry. Thus a negative cycle can be
repeated sufficiently often before that exit. If neither a negative
accepting path nor a reachable negative cycle exists, shortest-path
inequalities prove the entire guarded comparison.
The positive last-bit boundary and shorter canonical words remain
part of this test. Exhausting a state limit supplies no verdict.

This enables synthesis against actual words in place of the stronger
matrix simulation. The proposed construction uses the persistent
length path and arbitrary rational dense two-state entries, with
window memory, initial rows and terminal columns as in (1).
The hard link is a set of coefficients that passes the complete
comparison at depth two and then a family for every finite cap.
Finite sample fits and a complete counterexample oracle do not
themselves construct that family. More general ordered products
remain outside the joint-data obstruction.

The exact dense two-state depth-one calibration uses
`A_(q,b)=[[1,1],[0,1]]`, initial rows `(1,1)` and `(1,2)`, and
zero terminal columns. Its difference remains zero or one, so its
value is again length plus the numerical parity. Direct graph
comparison covers every guarded input. At depth two and memory one,
unbounded rational coefficient synthesis with actual-word comparison
found six sample fits, each defeated by a positive input of at most
ten bits; the next optimization supplied no verdict. The optimization
minimized the largest coefficient magnitude, with no imposed box.
The exact oracle rather than the finite samples rejected those fits.
This is not a no-existence proof for dense two-state matrices.

**Post-mortem.** Removing (2) changes the construction problem and
can check a candidate without its extra simulation debt. It has not
produced a depth-two bound. Sample fits still omit actual words,
and a large constant transient can obstruct an arbitrary fixed
unrolling limit. The analytic bounded-difference reduction is
sound, but a finite state limit or a solver timeout leaves the
coefficient problem unresolved. Constructing successful coefficients
remains the required supplier.

A genuinely different arithmetic is tested in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative|ordinary
matrix construction]]. The common-norm argument of
[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_index|L961]]
rejects arbitrary finite mixtures of its nondegenerate complementary
two-state pairs and positive shears. Two exact positive carry families
make a largest-rate component attain its rate on output while every
input component loses a strict factor. It is independent of (2), and
is not obtained by combining separate failures. Noncomplementary
ordinary products, complementary pairs with kappa zero, and more
general switching max-plus constructions remain outside L961.

The single-product ordinary proposal is separately rejected by
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|L962]],
for every strictly positive two-state pair, including singular pairs
and without complement symmetry. Exact periodic multiplier permutations
force spectral equalities, and a two-state characteristic-polynomial
argument reduces the rank to uniform exponential growth in length.
One long actual guarded segment then contradicts decrease. General
finite mixtures, sparse ordinary pairs and higher dimensions are
outside this separate argument.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|sparse
switching construction]] is a distinct supplier: dimension three,
full upper triangular zero maps and full lower triangular one maps,
over signed rationals in max-plus arithmetic. Unit diagonals fail
analytically because the rank on `2^(S+3m)-5` grows only as `3m`,
while one actual sequence of m maximal-depth macros reaches an input
with at least `m log_2(9)+O(1)` bits.
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|L963]]
rejects the wider repair with a unit ceiling on all zero diagonals,
in every finite memory and dimension. Periodic positive carry
permutations and arbitrarily long prescribed one-runs force the
contradiction. Raising both endpoint slopes removes that ceiling and
still gives bounded normalized rows, hence complete comparison for
each fixed rational candidate. The tested two- and three-state
coefficients fail on retained actual inputs. A further candidate
satisfies sufficient inequalities for every even step, yet fails
the odd step `73 -> 110`. A
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling|structural
continuation test]] rules out the local relation matrices (2) for
this family when both slopes exceed one. At carry one, a zero tail
requires input state zero and a one tail requires input state two.
Whole-word maximization may select those states differently, so that
local proof alone does not reject the scalar reader. A separate
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|provisional
whole-reader premise]] rejects this same complete two- or three-state
family as a universal guarded-step rank. It is carried without an
independent warrant; the local proof does not depend on it.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|anticipatory
replacement]] supplies a valid one-bit support choice. Its proposed
weight comparison nevertheless fails for every finite collection of
fixed-window input selectors: their maximum is a finite-profile
function, and odd domination together with the complete even controls
would contradict L958's actual `110` profile cycle. A strategy
responding to the output path or carrying additional ordered state
remains outside that selector argument. Conditional on the separate
whole-reader premise, however, such a strategy must also change the
reader or restrict its domain by a theorem about actual whole futures.
No decreasing whole-word coefficients are supplied.

The distinct
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|positive
coalescence construction]] supplies smaller capped predecessors on
explicit classes at every finite B>=2. It supplies no arrival theorem
for a fixed divergent orbit. Its fixed endpoint and first nonmaximal
block proposals have exact counterexamples, so neither supplies the
missing whole-future restriction.

After any depth-two success, a parameterized construction for every
finite `B` is still required. Alternatively a whole-future restriction
must be proved on one fixed positive orbit and used to weaken the
admissible language. No such restriction, all-depth construction or
new exclusion of divergent positive orbits is supplied here.
The global CARRY argument retains its separate DEEP and CT links.
All statements and checks on this page are author tier 0.
