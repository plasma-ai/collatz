---
name: theory/models_computation/moving_scale_hubs/L5439_complete_return_defect_bound
title: "An open complete-return signed-defect estimate"
desc: "The remaining input is a bound for the positive signed occupation of the actual clocked first-dip population."
id: "L5439"
statement: "With the actual first-dip masses and complete stopped occupation of L5438, and R(A)=2^ceil(5 log_2 A/8), there exist C,A0 such that max(Delta(A),0)<=C P(A) A^(1/64) for every dyadic A>=A0."
status: "open"
depends_on: ["L5438"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# An open complete-return signed-defect estimate

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

The [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|complete-return consumer and signed balance]]
prove that this estimate would imply \(\Gamma=O(A^{1/64})\), then
boundedness and \(M(m)=O(m^{42})\). They supply no estimate for its
left-hand side. If \(P=0\), the occupation and defect are zero, so
the statement includes that case without division.

The exact open expression is

\[
 \max\!\left(0,\sum_{j\ge0}
 [2j(\mu(2j+1)-\mu(2j))+2\mu(2j+1)]\right)
 \le CP A^{1/64}.
\]

The measure \(\mu\) comes only from actual selected lower endpoints,
their first ordinary dips before the odd clock expires, and their complete
subsequent exit-or-cycle paths. It is not an arbitrary positive input, a
random-word distribution or a density law. The source ages and integer
first-dip origins are available structure; their use in a uniform signed
bound is the missing mathematical step.

A weaker cofinal positive-defect condition
\(\liminf_{A\text{ dyadic}}\max(\Delta,0)/(P A^{1/32})=0\), with
ratio zero when \(P=0\), would suffice for boundedness through the
same consumer. Directly proving
\(\liminf\Gamma/A^{1/32}=0\) is another open option. No converse,
strictly weaker classification, or independent keystone ruling is supplied.

The finite positive defects at \(A=128,2048\) rule out a universal
nonpositive sign. The negative total at \(A=8192\) with large positive
increments shows that triangle bounds can discard needed cancellation.
The [[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_index|actual packet counterexample]]
also blocks a constant-one replacement of quadratic packet amplification
by one largest-packet factor. Neither test refutes the estimate stated here.

A concrete next attempt must control the signed parity imbalance from the
actual first-dip origin data, allowing the positive finite excursion defects.
Fair parity, independent branches, or changing the complete future to a
bounded time horizon would be additional unproved premises, not solutions.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

This input remains open. No converse or strictly weaker classification is proved.
