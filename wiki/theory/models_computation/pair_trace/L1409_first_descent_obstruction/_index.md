---
name: theory/models_computation/pair_trace/L1409_first_descent_obstruction
desc: "First-descent odd-count surplus defeats every quadratic logarithm with an arbitrary finite-valued correction of the two endpoint valuations."
tags: []
sources: []
id: L1409
statement: |
  Let T be the shortcut 3x+1 map, and let A_t(m) count odd entries before
  time t. For every real polynomial p of degree at most two, every
  finite-valued function g from the pairs of nonnegative integers to R,
  and every real C, there exists a positive integer m whose first descent
  L=min{t>=1:T^t(m)<m} is finite, with y=T^L(m), such that
  A_L(m)-L/2 > f(m)-f(y)+C, where
  f(x)=p(log x)+g(v_2(x+1),v_3(x+1)). The same conclusion holds with
  log(x+1) in place of log x and with any uniformly bounded remainder
  added to f. Witnesses can have valuation pairs (2,0) at m and (0,0)
  at y, while A_L(m)-L/2 is unbounded and
  0 < (log m)^2-(log y)^2 < 6.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T22:50:00Z
updated: 2026-12-22T21:08:49Z
---

# theory/models_computation/pair_trace/L1409_first_descent_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof|_proof]]: Positive first descents with fixed valuation endpoints, bounded squared-logarithmic drop and unbounded centered odd count.

[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/evidence/_index|evidence/]]: Exact parity-residue, first-descent and valuation certificates for the scoped logarithmic block obstruction.

***

Here log is the natural logarithm and a finite-valued function may be
unbounded on its domain. The theorem permits either sign and arbitrary
nonlinear dependence on the two valuations. It excludes the displayed
first-descent payment, even with a fixed allowance per block.

The [[theory/models_computation/pair_trace/_index|adjacent-trace chapter
frames the supplier problem]]: this one-orbit obstruction tests a proposed
surplus input to the adjacent compensated-energy bound.

## Standing and significance

Author-recorded proof, tier 0; no independent verification is claimed.
The [proof](_proof.md) constructs ordinary positive integers with expanding
proper prefixes, a first descent arbitrarily close in multiplicative size,
and fixed endpoint valuation pairs. It re-derives the needed one-sided
rational approximation and parity-residue construction; there is no
imported analytic premise.

For c_t=A_t-t/2 and M(x)=sup_t c_t(x), a finite first descent gives

~~~text
M(m)=max(max_(0<=j<L) c_j(m), c_L(m)+M(y)).
~~~

Thus an induction using M(y)<=f(y) might try to pay the second term by
c_L(m)<=f(m)-f(y). This sufficient block inequality is false for the
whole displayed class. The exact one-step supersolution
f(x)>=x mod 2-1/2+f(Tx) is also impossible in this class, since it would
telescope to that block inequality with C=0.

The theorem does not refute a logarithmic bound on M itself, the Collatz
conjecture, or a supplier using the full odd unit cofactor, time, history,
or signed spatial averages. Those functions need not obey this block
condition. The
[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|refutation of the larger-endpoint window bound]]
uses a separate family of adjacent pairs. The role of L1409 in a whole-convergence
attempt is explained in
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|the
surplus bridge and its unpaid landing slack]].

## Controls and integrality

Every witness is one positive integer, with every proper prefix and its
first landing specified by exact affine arithmetic. Different witnesses
refute a uniform supplier statement; they do not constitute a divergent
orbit. The positive affine intercept and log(2)/log(3)>3/5 are used in
the construction. The argument is an obstruction, not a convergence
argument transferable to the 3x-1 or 5x+1 maps. Their explicit cycles
remain obstructions to any global coercive bounded-drift supplier, as
retained in the linked research argument.

## How to verify

Read the infinite construction in the proof. From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1409_first_descent_obstruction/evidence/main.py`.
The exact finite evidence constructs the witnesses from their parity
words, checks every proper prefix and the endpoint valuations, and
checks rational brackets that certify the small logarithmic drop. It
does not replace the infinite argument.

## Roadmap

The stated supplier class is excluded at author standing. A first-descent
repair must supply landing slack beyond a quadratic logarithm and these
two valuations, or avoid the sufficient block inequality entirely.
