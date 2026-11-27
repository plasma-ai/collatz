---
name: theory/models_computation/moving_scale_hubs/L8711_reinforced_return_bound
title: "Uniform quadratic cost of reinforced scale returns"
desc: "An open bound on complete reinforced return masses would give a hub exponent below the boxed predecessor floor."
id: L8711
statement: "For shortcut 3x+1, define v_A, c_A and the completed boundary-return map G_A as in L8710. There exist constants A0>=8 and K0>=0 and a family of weights h_A(e) in [1,4], defined at every nonzero exit label of every dyadic A>=A0, such that, with P_A=sum_e h_A(e)v_A(e)^2, every such A satisfies sum_f h_(2A)(f)((G_A(v_A+c_A))(f))^2 <= (12/5)P_A+K0 A. The weights at a scale are the same in its incoming and outgoing inequalities."
status: open
depends_on: [L8710, L5299]
created: 2026-10-27T22:27:07Z
updated: 2026-10-28T00:18:24Z
---

# Uniform quadratic cost of reinforced scale returns

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

This is an open uniform estimate. Finite rational potentials and local
counterexamples do not prove or refute its eventual, existential statement.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_index|L8710]]
defines the complete operator and bounds the additional direct-source cost.
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299]]
supplies the conditional consumer from a cofinal subfloor hub bound, using its
author-recorded boxed predecessor premise. No independent tier is asserted.

## Conditional consumer

If the statement holds, L8710 gives
\(P_{2A}\le(12/5)P_A+(K_0+32)A\). For \(\mu=12/5>2\), iteration from
one sufficiently large dyadic \(A_*\) gives

\[
 P_{2^jA_*}\le\mu^j\left(P_{A_*}
              +\frac{(K_0+32)A_*}{\mu-2}\right).
\]

Since \(\Phi(A)^2\le P_A\), this yields
\(\Phi(A)=O(A^{\rho})\), \(\rho=(\log_2(12/5))/2\), at all those
heights. The exact inequality \(12^{16}<2^{21}5^{16}\) gives
\(\rho<21/32\). L5299 then proves boundedness of every positive integer
orbit. The supplier therefore implies the target. No converse, equivalence,
or strictly weaker keystone classification is established.

## Finite evidence and limitations

The [[research/models_computation/moving_scale_hubs/exit_returns|detailed sketch]]
keeps original masses, completed absorption, the finite rational candidate and
its failed all-integer extension. A separate
[[theory/models_computation/moving_scale_hubs/L8712_divergence_potential_obstruction/_index|finite divergence obstruction]]
rules out specific local reinforcement potentials, not the present joint
return estimate. The underlying direct-birth law also holds for the controls;
it supplies no arithmetic separation by itself.

From the repository root, the finite tests run as:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --scale-only
~~~

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence contract]]
specifies the tested finite cutoffs. It does not certify this open claim.

## Roadmap

[[theory/models_computation/moving_scale_hubs/L8716_quadratic_interval_envelope/_index|The scalar interval characterization]]
reformulates existence of coherent bounded weights, with a possible change
of the linear-error constant; it proves no all-scale energy estimate.
The
[[research/models_computation/moving_scale_hubs/pair_potential|complete source-pair construction]]
gives a specific finite coherent potential and an alternate finite-height
consumer. Its relaxed heavy-pair supplier L8715 is distinct: no
comparison of the new potential with \(4E_A\), or linear-error converse,
is proved.

Prove a uniform bound on the actual reinforced masses after all repeated
boundary returns and mergers, including their correlations with completed
absorption. The exact graph and injection formula are available; a scalar
row norm or a finite fitted potential supplies no such theorem.
