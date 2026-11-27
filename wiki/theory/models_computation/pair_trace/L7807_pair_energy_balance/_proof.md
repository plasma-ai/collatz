---
name: theory/models_computation/pair_trace/L7807_pair_energy_balance/_proof
desc: "Proof of L7807: The square of endpoint clock sums obeys an exact source-pair gain and positive-carry loss identity."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7807_pair_energy_balance/_proof

***

For fixed depth \(M\), put
\(S_M(x)=\sum_{T^M(y)=x}c_M(y)\). The complete incoming guards give

\[
S_{M+1}(x)=\tfrac12S_M(2x)
 +\tfrac32\mathbf1_{x=2\ (3)}S_M((2x-1)/3).
\]

Since \(S_0=1\), induction yields \(S_M\le2^M\), and hence
\(s_M(x)=S_M(x)/x\le2^M/x\). This proves square summability
at every finite depth. Since each \(s_M(x)^2\) includes all its
nonnegative diagonal terms, \(\Pi_M\ge H_M\).

At a merge reached from an odd input \(u\), the other predecessor
is the actual even integer \(3u+1\). The two incoming normalized
clock sums are \(g(u)s_M(u)\) and \(s_M(3u+1)\). Expanding
their square, and retaining all single-input endpoints, gives

\[
\Pi_{M+1}-\Pi_M
 =2\sum_{u\text{ odd}}g(u)s_M(u)s_M(3u+1)
  -\sum_{u\text{ odd}}(1-g(u)^2)s_M(u)^2.
\]

The separate sums converge: the loss is bounded by \(\Pi_M\),
and the cross term by the sum of the corresponding squares. Thus no
conditionally convergent subtraction is involved.

For each odd integer source \(n\), the sources \(n\) and
\(3n+1\) coalesce after one step and their synchronous clocks differ
by a factor 3 thereafter. They remain separate summands in the square.
Likewise, \(19\to29\to44\to22\to11\) and
\(56\to28\to14\to7\to11\) have clocks \(9/16\), \(3/16\).
The identity does not replace overlapping inverse-word rectangles by
disjoint tiles. Neither \(\Pi_M\)'s uniform boundedness nor a
divergent accumulated gain is asserted.
