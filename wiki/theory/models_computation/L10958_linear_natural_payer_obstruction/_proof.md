---
name: theory/models_computation/L10958_linear_natural_payer_obstruction/_proof
title: "No linear-growth natural binary payer — proof"
desc: "Argument, imported premises, and exact scope."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# No linear-growth natural binary payer — proof

***

Standing: author proof with the published finite-ambiguity premise identified
below. No independent examination, no Collatz proof, and no exclusion of
quadratic or higher polynomial readers is claimed.

## Statement and dependencies

There is no finite nonnegative-integer binary representation f, gated to
canonical odd units greater than one, such that

    f(n)>=f(oddpart(3n+1))+1

on every odd unit n>1 and f(n)=O(1+log n). Thus the zero-exponent reduction,
if accepted, leaves polynomial degree at least two. This covers general
linear N-rational series, including terminal gates and nondeterministic
regular contexts; it is not restricted to scalar deterministic additive
readers. The coefficient-two restriction is not needed for this obstruction.

Arithmetic inputs are L10954's literal periodic inverse lift and its proved
rational-period window count, and the elementary modular coverage lemma in
L10956. The automata inputs are the published IDA and
IDA_d characterizations in Weber and Seidl, On the degree of ambiguity of
finite automata, Theoretical Computer Science 88 (1991), 325--349,
Theorems 3.1 and 4.2. Their states p_i,q_i must be distinct. Theorem 7.1 in the
published Waldmann (2010) is a pointer to the degree criterion, but its
displayed wording omits that distinctness condition; the original statement
is the premise here. Its converse is imported as a published theorem, not
claimed as re-proved. The lower-bound/pumping direction and the application
below are explicit.

## 1. Linear N-rational series have a finite additive path representation

Trim a representation of uniform word growth O(N). Its entries have the
same bound: fixed positive access/exit collars turn each entry into a lower
bound on an accepted scalar value. Recurrent edges therefore have weight one,
and each SCC is unambiguous; closing an internal ambiguity would give
exponential growth. Ignoring the remaining edge weights changes path counts
only by a fixed factor, because a path crosses each such edge at most once.

The skeleton has ambiguity degree at most one. Assign to a state the maximum
number of successive IDA pairs on a path ending there. The degree criterion
makes this rank zero or one. Ordinary edges cannot decrease it, and an IDA
pair strictly increases it. Each induced rank subautomaton has no IDA pair,
so by the finite-ambiguity criterion its path counts are bounded uniformly
in the word. Restoring the bounded transitional weights preserves boundedness.
Hence the two diagonal integer semigroups are finite. In block form write

    A_d = [[L_d, C_d], [0, R_d]],

with the L and R word semigroups finite. Empty rank classes cause no problem.
For a word w=d_1...d_N the output is a bounded term plus

    sum_i a_0 L_(d_1...d_(i-1)) C_(d_i) R_(d_(i+1)...d_N) b_1.

Build a finite unambiguous automaton with states (l,r), where l and r range
over these two finite semigroups. Its digit-d transitions are

    (l,r) -> (l L_d,r'),       r=R_d r'.

Initial states have l=I, final states have r=I. There is exactly one accepting
path for every word: the prefix products are forced from the left, and the
suffix products from the right. Give the edge the nonnegative integer cost
a_0 l C_d r' b_1. The bounded original terms are the initial cost a_1 r b_1
and final cost a_0 l b_0. Thus f is exactly the sum of finite edge and end
costs on the unique accepting path. Trim this *cost automaton*.

Its unweighted word matrices H_w have every entry at most one. Two paths
with the same endpoints and label could be surrounded by fixed accepting
collars, contradicting unambiguity. In particular its full unweighted matrix
semigroup is finite. This construction is why the proof covers terminal
gates such as length times an even-ones flag.

## 2. Normal binary periods force the finite-state stationary frequencies

Call an SCC of the cost automaton complete when H_w restricted to it is
nonzero for every word w. The matrix H=H_0+H_1 on a complete SCC has Perron
root2: the average restricted word norm is bounded above and below by positive
constants. An incomplete SCC has a killing word and Perron root less than2,
by the disjoint-block killing argument in L10957.

Fix a complete SCC, with positive Perron vector v, Hv=2v. On a labelled edge
i --d--> j put

    P(i,d,j)=v_j/(2v_i).

The sum over outgoing labelled edges is one. This finite irreducible Markov
chain has a unique stationary edge measure pi. All allowed edges have positive
pi. This is defined on edges, even when the automaton is nondeterministic.

Consider any cyclic state path whose input period has every fixed b-bit
window asymptotically uniform. Let mu be its empirical labelled-edge measure
and mu_i its state marginal. Flow balance holds. Its relative entropy from P is

    D(mu || mu_i P)=log2-H_mu(edge | initial state),

because the average of log(v_i)-log(v_j) telescopes on the cycle. Choose a
uniform random position on that cycle. The entropy of its b input digits is
at most log(number of states)+b H_mu(edge | initial state): add the initial
state and the b edges, then use the chain rule and discard conditioning.
If the b-window entropy is b log2-o(1), this gives

    D <= log(number of states)/b + o(1)/b.

First take the rational-period denominator exponent to infinity for fixed b,
then b to infinity. Every limit has D=0, so mu_i P is stationary and mu=pi.
Thus the edge frequencies converge to pi, uniformly over the finitely many
possible SCCs and over arbitrary cyclic state paths with those input periods.
The mean edge cost converges to r_C=sum_edge pi(edge)*cost(edge).

This uses only the proved finite rational-period block counts. It is not an
assumption about powers of3 or an infinite irrational. Cyclic state paths
may repeat the input period several times; that leaves its window counts
unchanged. In particular it retains parity and other finite group phases.
For nondeterministic components the entropy must include the next state;
using just H(digit | state) would be false.

## 3. Payment bounds every cycle mean by a stationary mean

Put R=max_C r_C over complete SCCs. At least one complete SCC exists: the
cost automaton accepts every word and its word matrices are bounded, so
their average cannot have spectral radius less than2. Suppose a directed
cycle has positive cost mean gamma. Fixed accepting collars and repetitions
of that cycle give f(y_t)=gamma*bitlength(y_t)+O(1). For large t the output
is positive, so the original gate implies that y_t is one canonical odd unit
greater than one; positivity cannot occur on invalid words.

Apply L10954's actual inverse lift at fixed depth e, refining t as there.
The source length is bitlength(y_t)+O_e(1), and its long binary period has
reduced denominator d_0*3^E with d_0 in a fixed finite list and E tending
to infinity with e. For sufficiently large e that period contains the
killing word of every incomplete SCC.

For fixed e, expand the finite cost automaton by the position in this input
period. Every cycle in the expanded graph lies in a complete SCC, since an
incomplete component cannot read an entire repeated period. Removing cycles
from any path bounds its cost by its length times the largest such cycle
mean, plus O_e(1). Section 2 says that all those means are at most R+o_e(1).
Payment, followed first by t->infinity and then e->infinity, yields
gamma<=R. Zero-cost cycles also satisfy this, since R>=0.

Thus every cycle of the whole cost automaton has mean at most R. Remove
cycles from an arbitrary accepting path: its adjusted cost cost-R*length
cannot increase when those nonpositive adjusted cycles are reinserted.
The remaining path is simple. Including bounded end costs, there is one
constant C such that

    f(w)<=R*|w|+C                 for every binary word w.

If R=0 this is bounded, contradicting payment on n=2^(2m+1)-1, whose first
2m odd steps have valuation1 and all vertices are positive units exceeding
one. Hence R>0.

Choose a complete SCC C_* with r_(C_*)=R. Its stationary flow is positive
on every edge. Every cycle has mean at most R. If any cycle in C_* had mean
strictly below R, remove a small positive multiple of that cycle from the
stationary flow and decompose the remaining balanced flow into cycles. All
remaining means are at most R, giving total mean strictly below R, a
contradiction. Therefore every cycle in C_* has mean R.

There is consequently a potential phi on its states with

    cost(i --d--> j)=R+phi(i)-phi(j).

For example, define phi differences by path sums of cost-R; strong
connectivity and zero sums on every cycle make them independent of the path.
Every path of length L inside C_* has cost R*L plus a bounded endpoint term.
This is the leading-mass transfer that degree transfer alone did not provide.

## 4. Equal-matrix choices and a shorter ordinary source contradict payment

The restricted matrices of C_* form a finite {0,1}-matrix semigroup. Choose
distinct words a,b of the same length m with H_a=H_b=T. No power of T is
zero. On a fixed eventual progression of t, one fixed entry of T^t is one.
Choose accepting low and high collars Q,R_0 for those two states. For every
choice w_1,...,w_t in {a,b}, the cost identity gives

    f(val(Q.w_1...w_t.R_0))=R*L+O(1),     L=mt+|Q R_0|,

with one constant independent of t and all choices. For large t it is
positive, so every displayed word is an ordinary canonical odd unit.

Let D=val(b)-val(a)!=0 and s=v_3(D). The modular coverage lemma chooses
t=O(e^2) on that progression and one choice target y for which
2^(K-1)y=-1 mod 3^e, with K bounded independently of e by its condition
mod 3^s. The literal inverse lift (and the optional one-edge unit correction)
gives one ordinary unit source n on a path to y of e or e-1 odd steps, with

    bitlength(n)=L-(log_2(3)-1)e+O(1).

The global upper bound and the target identity now imply

    f(n)-f(y) <= -R*(log_2(3)-1)e+O(1),

which is negative for large e. This contradicts P. All end, unit, carry,
halt and positivity guards are retained by the original gate and the literal
lift. No density assertion supplies an orbit.

## Tests, scope, and the next gap

finite_state_periods.py checks exact cyclic frequencies on rational periods
through 3^9 for parity, two parity bits, residue5, and a nondeterministic
unambiguous two-state component. It also rechecks the exact bounded-window
discrepancy. linear_bimachine_test.py compares the block-matrix formula, the
marked-position formula and the unique additive path on 1023 words for a
nondeterministic three-element left monoid, a suffix parity group and
coefficient 2 crossing edges. The parity-gated length family in degree_examples.py has a
full-degree collision; linear_gate_lift.py supplies a literal two-step
counterexample family for it. These tests do not replace the entropy proof
or the published finite-ambiguity criterion.

The native 3x-1 and5x+1 cycle obstructions remain the full-edge telescoping
controls in L10956's complete native-cycle replay. This argument builds no rank for either control.

The remaining polynomial degree is at least two. Its regular marked counts
have interacting mark positions. The finite-state frequency lemma supplies
first-order stationary data, but no theorem here converts all ordered
multi-mark leading coefficients into an additive cycle cost, nor bounds
their maximum by a stationary maximum with a bounded next-order error.
The twelve-state degree-two division-moment calculation is a successful
first test of that remaining mechanism, not a universal degree-lowering
argument. No all-source payer or complete paying cones have been constructed.


The source edition and reading depth for the published ambiguity premise are
recorded by [[../library/weber_seidl_1991_degree_ambiguity/_index|the Weber–Seidl source card]].
The criterion's converse is imported at published strength. No independent
review of this new application is claimed.
