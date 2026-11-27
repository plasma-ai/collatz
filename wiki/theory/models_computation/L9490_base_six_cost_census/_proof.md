---
name: theory/models_computation/L9490_base_six_cost_census/_proof
title: "Proof: Complete base-six product and two-state census"
desc: "Canonical carry guards and shortest-path potentials reduce every fixed table to a rational system; exact duals cover every one- and two-state structure."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:09:53Z
---

# Proof: Complete base-six product and two-state census

## Statement and cost convention

Let a readout have a finite state set Q, initial state 0, transition table
delta(q,b) for b in {0,...,5}, nonnegative rational transition weights
w(q,b), and nonnegative rational final weights f(q). On the full canonical
LSB-first base-six word for n, sum all transition weights and the weight
of the final state, obtaining h(n). The target inequalities are

    h(n)-h(T(n)) >= 0  for every n>1 with 3 not dividing n,
    h(n)-h(T(n)) > 0   for every such odd n.

Multiplying by a common denominator turns every strict difference into at
least one. Thus it suffices to exclude the weak/one-margin system. State
reachability here is ordinary reachability by finite digit words from 0;
any unreachable state can be deleted. The result excludes at most two
reachable states, not arbitrary finite machines.

## The complete arithmetic language

For an even source x set (a,b)=(1,0), and for an odd source set
(a,b)=(3,1). Its actual target y is characterized by 2y=ax+b. In base six
the low source digit determines parity and whether 3 divides x. For paired
digits u_i,v_i, begin with c_0=b and use the integral recurrence

    c_(i+1)=(a*u_i+c_i-2*v_i)/6.

The interval [-2,a] contains the initial carry and is preserved, so the
carry alphabet is finite. Telescoping shows

    a*x_<L+b-2*y_<L=6^L*c_L.

After both words end, require c_L=0. Conversely, any literal pair with
2y=ax+b satisfies all these divisibility conditions, by reducing the
equation modulo successive powers of six. These facts prove both
soundness and completeness of the arithmetic relation.

Canonical guards use a separate END symbol. A word can end only immediately
after a nonzero digit; an ended track remains ended, contributing numeric
padding zero but no digit cost. Its final cost is charged exactly once on
the first END. Empty words are disallowed. A finite source flag records
whether the source equals zero, one, or exceeds one. Only the last case is
accepted, and its low digit must not be divisible by 3. Thus every accepted
pair is the actual edge of one positive ordinary integer, with all guards
imposed together. The one-state unit product has 21 productive states and
120 productive edges. Unreachable or nonproductive states are removed.

Cross this arithmetic product with both readout states. Every product edge
has a linear cost d_e equal to the source weights minus target weights it
consumes; a terminal edge also consumes any remaining final costs. These
coefficients are integer linear forms in the 7|Q| cost variables.

## Potentials are an exact criterion for a fixed table

Introduce a rational potential p at each productive state. Impose

    p(start)=0,
    p(v)<=p(u)+d_e     on each productive edge u->v,
    p(u)+d_terminal>=eta on each terminal edge,

where eta=1 on odd-source branches and eta=0 on even ones. Together with
nonnegativity of all cost variables these are a finite rational linear
system. Telescoping along every accepted path proves every required
literal inequality.

Conversely, fix costs satisfying every accepted-word inequality. A reachable
productive negative-cost cycle could be repeated between a reaching prefix
and an accepting suffix, eventually violating that suffix's fixed margin.
Every repeated path still represents a canonical integer pair because its
guards and carry are part of the product. Hence no such cycle exists.
Shortest-path costs from the start are finite, give p(start)=0, and satisfy
every transition bound. Appending a terminal edge to its shortest path
shows the terminal bound as well. Shortest paths have rational costs.
Therefore infeasibility of this finite system excludes the table itself,
not just a sufficient choice of potentials.

## Exhaustive table enumeration and exact contradictions

For two named states, fix initial state 0 and write the twelve transition
bits delta(q,b) in positions 6q+b of a code from 0 to 4095. State 1 is
reachable exactly when at least one of the lowest six bits is one. This
gives 4032 tables. The other 64 never leave state 0 and induce the unique
one-state transition structure, whatever their unused weights are.

For every reachable table, reconstruct the preceding system as Az<=b,
including nonnegativity and the two inequalities p(start)=0. The retained
Farkas vector lambda has rational nonnegative entries and satisfies

    lambda^T A=0,   lambda^T b<0.

Multiplying any purported feasible inequalities by lambda would give
0<0. The [evidence entry point](evidence/main.py) checks this identity in
exact rational arithmetic for all 4032 tables and for the one-state case,
against newly regenerated matrices. Its census check also verifies complete
and duplicate-free coverage of the twelve-bit codes. This proves the
stated bounded nonexistence result at author standing.

## Controls, scope and verification record

Both directions of accepted-pair equality through four columns are checked
against integer arithmetic, and complete-path coefficients are independently
evaluated on every source 2<=n<4096 for every retained fixed structure. These
finite calibrations test the product implementation; the complete finite
product plus exact duals establish the all-input exclusions.

The native 3n-1 shortcut cycles through 5 and 17, and the 5n+1 cycles through
13 and 17, are decoded with their own arithmetic formulas and without the
native unit filter. Their accumulated cost vectors are zero, whereas their
strict-margin sums are respectively 2,7,3,3. They therefore defeat any
all-edge paying cost. The base-six length function satisfies the universal
weak halving subsystem, providing a positive control with nonzero weights.

The [research argument](../../../research/models_computation/base_six_costs/argument.md)
states the conditional natural-tuple implication and the nonlinear replacement.
L9491 provides a separate analytic obstruction to every finite additive table. Seven further fixed unit structures have exact duals, but
those tests are not an exclusion of every structure with the same sizes.
In particular a failed four-state sample candidate and timeout reports
are not nonexistence theorems for unrestricted four-state machines.

The complete argument and executable census are author-recorded. No
independent examination, formal proof or new verification tier is claimed.
