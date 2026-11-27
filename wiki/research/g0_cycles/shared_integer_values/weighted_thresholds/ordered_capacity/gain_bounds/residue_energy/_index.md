---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy
desc: "A nonlinear residue energy reduces three ascents to one exact tail valuation; ordinary least-cycle flatness and flat closure exclusion remain open."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T20:40:27Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|evidence/]]: Default-full exact checks for the counterexample cone, residue energies, tail valuations, failed repairs and native-cycle witnesses.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/scope|scope]]: Record multiplicity, height quantifiers and actual integer occupancy delimit the remaining whole-cycle suppliers without claiming a structural impossibility.

***

## The source estimate and its exact remaining input

The open [[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|three-ascent bound]]
concerns one ordinary prefix $1^a,e,1^b,f,1^c$.
Its least source is $2^{a+1}v-1$, where

$$
P=3^{a+b+2},\quad B=2^{b+e+f},\quad
C=3^{b+1}(2^{e-1}-1)+(2^{f-1}-1)2^{b+e},\quad
Pv+C=B2^cw.
$$

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|nonlinear energy theorem]]
proves contraction of $J=[(3/2)^{b+c-2a}/v^2]^5w^3$ under extension
of the final run. Its large-residue bound covers every $v\ge B/16$.
Thus a failure must occur before the first lift of the least residue.
Writing

$$
r=[-C/P]_B\in\{1,\ldots,B-1\},\quad
W=(Pr+C)/B,\quad\ell=\nu_2(W),
$$

the whole three-ascent estimate is equivalent to

$$
\ell\ge1,\quad b+\ell>2a
\quad\Longrightarrow\quad
3^{b+\ell-2a}\le2^{b+\ell-2a}r^2.                         \tag{V}
$$

The remaining possible failure can be normalized to $r<B/16$ and
$3\nmid r$. The same positive odd middle cofactor occurs in both
descent equations; it is never replaced by an independent residue.
The source then has exactly $\ell$ final ascents. The missing input
is a uniform valuation/source estimate on this actual integer state.
It is open, not an automatic consequence of naming the state.

## What is established and what failed

- [[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_index|The counterexample cone]]
  makes all parameters finite at fixed first-run length.
  [[theory/g0_cycles/L10330_three_ascent_first_run_slice/_index|Its complete slice through first-run length 32]]
  holds for all later lengths and descent exponents.
- [[theory/g0_cycles/L10335_initial_three_ascent_energy/_index|The initial-energy bound]]
  would imply the full estimate but remains open after its finite test.
  The valuation reduction (V) needs no stronger initial assumption.
- [[theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_index|Fixed nonnegative cofactor monomials]]
  cannot simultaneously contract on all initial first-run extensions
  and bound every initial state by one. Both zero and positive lifts
  can increase $J$, although all positive lifts land below one.
- [[theory/g0_cycles/L10332_one_bit_ascent_charge/_index|A one-bit charge]]
  fails even with any fixed multiplicative constant, on an explicit
  infinite ordinary family. That family is already in the proved
  large-residue region and does not refute (V).

The finite valuation test covers 991,232 tuples with $a\le64$,
$b\le128$, $2\le e,f\le12$, including 252,121 relevant valuations.
All satisfy (V); the maximum ratio is $27/4232$, at
$(a,b,\ell;e,f;r,W)=(1,2,3;2,2;23,88)$.
The stronger $2^{b+\ell-2a}\le r^2$ passes that same finite test
with maximum $8/529$, but is not assumed as a required supplier.
All finite domains, literal paths and control witnesses are recomputed
by the [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|exact evidence]].

## Connection to the whole-cycle sketch

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|whole argument]]
still has two gaps: exclude nontrivial ordinary flat-record closure (F),
and prove that the least nontrivial ordinary cycle has a flat record
([[theory/g0_cycles/L10326_least_cycle_flat_record/_index|S_min]]).
The full cycle target implies S_min vacuously; no strict weakening has
been proved or independently confirmed.

The three-ascent estimate is an auxiliary source-cost input. Even a
proof of (V) leaves arbitrary descent strings, unbounded ascent-run
counts and the cycle-conditioned gain supplier open, as well as F.
There is no whole-cycle exclusion in the energy theorem.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/scope|scope analysis]]
explains the failed record-multiplicity repair, correct height
quantifiers, and the remaining use of ordinary integer closure.

## Controls and next test

At offset five the base source $(a,b;e,f;r,W)=(2,3;2,3;1,12)$
has $\ell=2$ and violates (V) by $R=3/2$; the corresponding unit
source has $r=205$, $W=1752$, $\ell=3$ and passes.
Negative offset reverses the constant's sign in the contraction;
multiplier five changes the integral shift and contraction constants.
The trivial unit orbit has no ascent runs. Rational unit scaling of
an offset cycle loses the positive integer cofactor bounds.

The next arithmetic test is a uniform joint estimate of $\nu_2(W)$
and the small canonical $r$, retaining both descent equations and
$3\nmid r$. Its first finite test survives. The fixed monomial and
one-bit repairs have exact counterexamples and should not be silently
reintroduced as premises.

The [[theory/g0_cycles/L10339_three_run_positive_size/_index|positive two-descent estimate]]
gives a necessary failure region for (V), and the
[[theory/g0_cycles/L10338_exact_run_valuation/_index|exact run law]]
preserves its valuation without eliminating the ordinary source condition.
The [[theory/g0_cycles/L10337_window_repeat_energy_supplier/_index|rational combined witness]]
passes every actual local energy inequality and cofactor lower bound
while retaining an excessive global gain. It has no shared integer
occupancy, so it refutes a real-inequality propagation step rather
than (V). The [[theory/g0_cycles/L10340_linear_run_energy_sum/_index|fixed linear summation obstruction]]
also leaves nonlinear integer-sensitive propagation open.
