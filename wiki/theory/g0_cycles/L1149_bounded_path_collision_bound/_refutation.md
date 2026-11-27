---
name: theory/g0_cycles/L1149_bounded_path_collision_bound/_refutation
desc: "The uniform collision certificate fails even for positive integer paths confined to their full numerator height window."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1149_bounded_path_collision_bound/_refutation

***

Take \((N,K)=(46,29)\). Then

\[
D=1738366812781,\qquad B=5174657,\qquad N(N-1)=2070.
\]

The exact input `evidence/assets/collision_witness.json` contains
1198 distinct positive starting integers, grouped by their
displacement. All starts are at most 78372. Replaying each 46-step
integer trajectory verifies weight 29 and all 47 states in
\([1,B)\). Its 486 nonsingleton displacement groups give

\[
\sum_d h_{\rm subset}(d)(h_{\rm subset}(d)-1)=2070.
\]

Counts in the full family are no smaller, refuting the strict
inequality. Every listed displacement is nonzero, in the range
\([-1918,104]\), and coprime to \(D\). Thus every associated
rational word has full reduced denominator \(D\), by
\(\rho=Da+2^N\delta\). Removing small-denominator words cannot
remove this witness. Since \(\gcd(46,29)=1\), all these words
are primitive. The largest retained group has six starts.

The witness was obtained by increasing the starting integer and
stopping when the accumulated collision total reached 2070;
singleton groups were then omitted. Its validity requires only
replay of the retained integers, not discovery-search coverage.

An actual primitive integer N-cycle would indeed contribute
\(N(N-1)\) collisions at displacement zero. That sufficient
implication is valid; the asserted upper bound is false. The
counterexample is not an integer cycle and does not refute L526,
a maximum-multiplicity bound, a partition by cyclic run composition,
or a statement restricted to a separately specified smaller slope
range beyond a verified minimum cutoff.
