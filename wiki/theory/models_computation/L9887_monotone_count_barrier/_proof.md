---
name: theory/models_computation/L9887_monotone_count_barrier/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9887_monotone_count_barrier/_proof

***

Author argument, not independently examined. This is an obstruction to
a specified certificate algebra, not to the Collatz conjecture.

Let C(n) be the complete vector of transition counts of one fixed complete
finite ternary DFA reading the canonical word, and let H(n)=bitlen(n).
Let g(n) be any finite-valued auxiliary data and let b(n) be finitely many
defined 2-adic-centre valuations. For each fixed g,b, let

    G_(g,b): N^(1+number_of_transitions) -> an ordered set

be coordinatewise nondecreasing. A finite tuple of such functions may be
ordered lexicographically. Then G_(g(n),b(n))(H(n),C(n)) cannot strictly
decrease on every halted positive ternary-unit edge. Adding a finitely
supported function of (g,H,b) does not change this conclusion. Nor does
adding a function which, with g,b fixed, is nondecreasing in H.

The theorem does NOT allow an arbitrary local Phi(g,H,b) with unrestricted
oscillation in H. It does NOT cover signed centered energies merely because
they are bounded below. The words 'nonnegative quadratic repair' here
refer to nonnegative coefficients in the ORIGINAL nonnegative variables,
not to every positive semidefinite quadratic form.

## Joint ascending endpoints

Use the [literal climbing construction](../L9886_uniform_lipschitz_readout_barrier/literal_climbs.md)
and the deterministic head and periodic-tail estimates retained with L9886.

Choose a canonical prefix entering a reachable closed strongly connected
component S of the count machine. Fix the high-prefix interval so that
every measured endpoint starts with that SAME prefix, at its own length.
All transitions outside S therefore have exactly the same counts at all
endpoints. Inside S the uniform-input stationary flow gives each transition
t a strictly positive rational mean mu_t.

Fix a parity prefix avoiding the finitely many valuation centres. Give
every measured endpoint that prefix, using the one-source construction.
All the b values are consequently exactly the same. No separately chosen
valuation, terminal-state or quotient realizer is introduced.

For the finitely many count readouts, the climbing estimate is

    C_t(n_i)-C_t(n_(i-1))
      >= delta_t*j_i - A_t*J_(i-1) - O(1) + o_P(s),

with delta_t>0. Indeed the newest tail mean tends to mu_t and the free
head loses (log_3 2)*j_i digits, leaving coefficient
(1-log_3 2)*mu_t>0. Binary length increases by
(log_2 3-1)*j_i-O(1). Choose all tail denominators from a fixed sufficiently
large finite set, then the fixed escalation ratio R large enough, and
finally the scale s large enough. There are only finitely many readouts
and endpoints, so the joint head estimate chooses ONE ordinary positive
integer on which all these strict inequalities hold simultaneously.
Every intermediate iterate stays above one and is a ternary unit.

Take more blocks than the size of the finite range of g. Two measured
endpoints n_s,n_t, s<t, have equal g and equal b. All their C coordinates
are nondecreasing and H is strictly increasing. The proposed G value,
or each coordinate of the proposed tuple, cannot have decreased. Strict
payment along the intervening literal orbit would require the opposite.

A finite local lookup vanishes once H exceeds its largest listed H, which
the construction can ensure at every endpoint. This proves the stated
extension without any extrapolation of finite fitted offsets.

## Consequence for the tested algebra

The tested nonnegative monomial algebra has, away from a finite local lookup,

    sum c_t C_t + sum d_tu C_t C_u + H sum a_(q,t) C_t,

with every coefficient nonnegative. For fixed q this is a coordinatewise
nondecreasing function of H,C. Thus the whole finite-lookup algebra is
excluded, regardless of the values or support of its coefficients.
Maximum/minimum guards that preserve coordinatewise monotonicity do not
repair it; neither does increasing the polynomial degree while retaining
nonnegative coefficients. A new sample fit in that cone cannot pay all
native edges.

The conclusion is stronger than the individual native counterexamples,
but narrower than a theorem for arbitrary nonlinear reserves. An arbitrary
nonnegative Phi(q,H,b) need not be monotone in H and is not covered merely
by its sign. The next repair must change the algebra, not just its finite
training set.

## Controls and positive-integer use

The source, all quotients, and all endpoints are from one canonical positive
integer satisfying the entire composed parity word and halt guards. The
exact signed and quinary control cycles still obstruct every globally
strict rank by telescoping. This theorem is stated for ternary readouts
of 3x+1; no invalid transfer of its ternary periodic-tail lemma to 5x+1
is used. The lower bound of a proposed rank is not needed for this
certificate-class contradiction.
