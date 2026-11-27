---
name: research/models_computation/coupled_window_refutation
title: "Integer refutations of the coupled-window rate bound"
desc: "Two exact integers refute G3 at horizon parameter 8; complete inverse-graft tests and a residue criterion delimit the failed route."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Integer refutations of the coupled-window rate bound

[[research/models_computation/_index|..]]

[[research/models_computation/coupled_window_refutation/controls|controls]]: The period-41 rational failure loses its hypotheses after integer lifting, while four exact alternate-map cycles fail finite-core convergence.

[[research/models_computation/coupled_window_refutation/definitions|definitions]]: Exact conventions for the finite-height windows, positive defect, and rate-3 supplier.

[[research/models_computation/coupled_window_refutation/evidence/_index|evidence/]]: Integer refutation certificates, rational and cycle controls, residue fixtures, and complete one- and two-reset family replays.

[[research/models_computation/coupled_window_refutation/families|families]]: Exact one- and two-reset censuses pass G3 above 1939 specified tails but omit the retained integer counterexamples.

***

The literal integer G3 assertion is false:
\(m=16408062403\) has \(x=43\), \(T=172\), minimum state \(20132507\)
through \(T\), and record gain \(526>516=3T\).
The second start \(10383226991\) has \(x=45\), \(T=169\), and
gain \(519>507\).
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|L5142 retains the exact refutation]]
with complete integer valuation certificates and two implementations.
This is author-recorded evidence, not independent verification.

## Target and scope

The [definitions](definitions.md) fix the positive odd integer map,
height horizon \(H(n)=\lfloor\log_2(n^8)\rfloor\), positive defect,
and full endpoint maximum.
[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|G3 is the proposed uniform rate-3 supplier]]
for a conditional route to the whole conjecture with a uniform
logarithmic hitting-time bound. That quantitative conclusion is an
additional obligation; qualitative convergence does not supply G3.
The counterexamples refute the supplier. They do not refute Collatz
or the algebra of the conditional implication.

Both integers retain the strict endpoint-rank drop
\(n_T^{10}2^{\lambda(n_T)}<m^{10}2^{\lambda(m)}\).
They therefore do not refute that weaker test, nor a supplier with
changed horizons or a different terminal core. No external theorem is
a premise.

## Held results and failed transfer

The [controls](controls.md) reconstruct the core-avoiding rational
cycle with word \((1^{40},25)\), its phase 7, and its least integer
cylinder lift. The rational violates G3, but its integer lift has
\(x=0\) and reaches the core within the recomputed window.
Transferring the finite word without recomputing the horizon fails.
The four specified \(3n-1\) and \(5n+1\) cycles remain nonconvergent
controls; no finite-core convergence premise is assigned to them.

[[theory/models_computation/L5140_finite_inverse_window_grafts/_index|L5140 bounds exact one- and two-reset inverse families]]
above a specified finite integer tail.
The [complete fixed-family tests](families.md) pass G3 in their
declared domains, but those domains omit the actual counterexamples.
They supply no universal warrant.

[[theory/models_computation/L5141_coupled_window_residue_criterion/_index|L5141 characterizes failures by complete words and exact integer residue conditions]].
It rejects the frozen rational horizon configuration, retains a real
integer control satisfying G3, and is realized by the counterexamples.
Its realizability is settled; it cannot be used as a general exclusion
theorem.

## Failed link and repair boundary

The invalid step in the whole-conjecture sketch is the universal
inequality \(\mu_T-\mu_0\le3T\) under its two stated hypotheses.
The first integer violates it with endpoint maximizing offset
\(u=147\le T=172\); the second has \(u=146\le T=169\).
The rational control instead has \(u>T\).
Thus excluding only long endpoint offsets would not repair G3.
Every check still needs the entire endpoint window.

The inverse construction made its fixed-tail tests finite, but its
target set was too narrow. After the first two reset blocks, the first
counterexample reaches \(4614767551\) and then \(26282543323\);
the second reaches \(26282543323\) and then \(29567861239\).
None of these reset targets belongs to the tested tail set.
This explains the compatibility of the passing panels and the refutation.

A replacement supplier needs a changed mathematical statement and its
own proof. The two exact certificates are regression controls for
such proposals: their first test, the literal horizon-8 rate-3
assertion, fails. The surviving endpoint-rank drop is a precise
distinction to preserve, not a proof of that weaker universal supplier.
No modified supplier is established here.

The [evidence entry](evidence/_index.md) states the complete executable
coverage, finite-family scope, and rerun commands.
