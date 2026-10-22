---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/profile_pumping
desc: |
  Actual positive depth-two segments give an expanding cycle after
  every finite binary-window profile is identified. An odd-multiplier
  lattice proof rules out arbitrary coercive readouts of those profiles,
  choosing ordered word maps over larger signed envelopes.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/profile_pumping

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
target]] still concerns one actual positive orbit and every finite
depth ceiling. This result decides between two proposed word bounds:
finite-window count envelopes fail at every memory, whereas ordered
word products retain information the obstruction discards.

## The attempted whole-word repair

L924 chooses the source component bounding an output component from
a fixed low prefix. A less restrictive signed maximum could choose
that source after seeing the entire word. The exact comparison can
be tested without imposing the fixed policy: on a carry graph, one
output component exceeds every input component precisely when their
linear profile differences are simultaneously positive on an accepted
path. Integral nonnegative edge counts, unit boundary balance and
connected rooted support characterize such a path by an Euler trail.
Connectivity is essential; an arbitrary balanced flow can add an
unreachable cycle.

The held depth-one certificate is a positive control for that comparison. At depth
two, counterexample-guided signed maxima with a binary-length baseline
can instead hide a failing step behind an increasing constant plateau.
The concrete three-component, two-bit-memory attempt did this even
after imposing the homogeneous constraints of every simple carry
cycle. These discovery outcomes alone do not prove infeasibility.
The next test therefore examines what *every* readout of the same
profile must identify, rather than searching larger coefficients.

## The uniform obstruction

Let `P_K(n)` record the first bit, all length-`K` memory transitions
and the final memory state when the canonical binary word is read
from low to high. The memory update is `q -> 2q+b modulo 2^K`.
The function may also see the full numerical low residue modulo any
fixed `2^s`. In
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958]],
Plasma AI proves at author tier 0 that no function

\[
 R(n)=F(P_K(n),n\bmod2^s)                            \tag{1}
\]

can be coercive and weakly decrease on every positive guarded step
at depth two. There is no regularity, sign, dimension or coefficient
condition on `F`. A strict rank into a well-founded order is also
impossible. Thus the whole-word source choice, arbitrary finite maxima,
longer fixed windows and fixed low-residue refinements do not repair
this class. The same obstruction applies at every larger depth cap.

The proof uses the actual positive family

\[
 n=2^S A-5,\qquad T^3(n)=9\,2^{S-3}A-5,
 \qquad S\ge\max(K+7,s+3),\quad A\ge1.              \tag{2}
\]

The three input parities are `110`, with odd depths two and one.
The endpoints are both `-5 modulo 2^s`. After their fixed low
prefixes, multiplication by nine starts with all-one memory and
carry eight. Appending the complete final carry gives the exact
positive endpoint.

[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|L957]]
supplies the uniform algebraic step. For every odd multiplier and
every finite binary memory, the paired input/output circulation image
has finite index in all equal-length circulation pairs. Its input
projection is onto over the integers. An elementary step-function
jump calculation proves the rank assertion; periodic binary words
prove integral surjectivity. This is not extrapolated from matrix
ranks at small memory and uses no outside cohomology result.

For multiplier nine, a positive cycle of leading-prefix boundaries
comes from normalized real multiplication by `9/8`. This real
calculation only chooses finitely many admissible end boundaries;
it is not an infinite Collatz orbit. A finite quotient of the integral
circulation lattice then gives a cycle of matching signed profiles.
Adding the same positive circulation on every leg makes all edge
counts positive while preserving their matches. Each Euler trail
becomes a finite positive integer segment of (2).

If `e_*` is the all-one window self-loop, these actual segments obey

\[
 P_K(y_i)=P_K(n_{i+1})+b_i e_*,\qquad
 \sum_i b_i=D>0.                                    \tag{3}
\]

Inserting `r` all-one loops adds `r e_*` to both profiles while
preserving the exact segment and the low residue. The cyclic parameter
updates `r -> r+b_i` can be kept nonnegative and gain `D` on each
circuit. A rank of form (1) is nonincreasing along this growing
sequence of integers, contradicting coercivity. For a strict rank,
the same construction gives an infinite descending chain.

The integers identified at the joins in (3) need not be equal.
Accordingly this is a contradiction about the proposed rank's loss
of information. It proves no divergent orbit and excludes no
bounded-depth divergent class.

## Retained checks and scope

The [[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence/_index|positive-word
witness]] has memory three, low-prefix length ten, retained residue
modulo 128 and four `110` segments. Its input bit lengths are
62154, 61620, 61926 and 61930; the profile offsets are
534, -306, -4 and -223, with total one. The asset holds only exact
integer edge multiplicities and endpoints. The checker reconstructs
every positive integer, checks all intermediate guards, matches every
non-pump profile coordinate, flushes the carry and rejects altered
flows, endpoints and gain. The all-memory proof is analytic.

The [[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/evidence/_index|carry
controls]] check incidence, connectivity, uniform circulations and
exact finite ranks for multipliers `3,5,9,15` and memories one through
five. Neither those finite ranks nor the explicit four-segment witness
replace the uniform proof. All checks are author checks.

## Post-mortem and supported choice

The whole-word envelope attempt fails for a structural reason:
recording transition totals identifies finite positive integers that
cannot be substituted for each other in an actual orbit. Positivity,
integral path realization and the exact boundary do not prevent those
profile identifications. The finite quotient is needed to make the
matching flows integral; merely scaling rational unit-boundary flows
would not have produced single paths.

Increasing the memory or the number of additive components therefore
does not reopen this proposal. Reopening it requires an additional
whole-future language restriction proved for the same hypothetical
positive orbit, or a rank that retains information outside (1).

The distinct replacement is
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
max-plus word products]]. Its internal state may change while reading
the word, so its value need not factor through any finite-window
profile. The exact carry machine and finite positive boundary remain.
Its depth-one simulation calibrates correctly; the needed depth-two
construction and parameterized family for every finite cap remain
open. A concrete ordered alternative based on the two longest runs
is separately rejected by
[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_index|L959's
explicit positive word construction]], which does not consume the
lattice theorem. General ordered products remain possible. This is
the live SAT obligation, not an assertion that an obstruction has
solved SAT.
