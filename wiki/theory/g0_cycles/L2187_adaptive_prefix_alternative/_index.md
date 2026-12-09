---
name: theory/g0_cycles/L2187_adaptive_prefix_alternative
desc: >-
  L2187: a logarithmic-length actual orbit prefix forces an exact zero
  or a signed subunit-core detector; a slope bound eliminates the zero
  branch at sufficiently large reduced denominator.
tags: []
sources: []
id: L2187
statement: >-
  Let a primitive positive rational cycle 3y_i+1=2^e_i*y_(i+1) have
  K distinct states, every e_i>=1, all y_i>1, minimum y_0=a and common
  reduced denominator q. If 1<=r<=K and (4/3)^r>4(a+1), there is a
  nonzero c in {-1,0,1}^r for which x=sum_(j<r)c_j*y_j is either zero
  or satisfies 0<abs(x)<2^(r-1) and v_2(x)>=r-1, hence has two-prime
  core below one. Put S_0=0, S_j=sum_(h<j)e_h and
  H=sum_(j<r)3^j*2^(S_(r-1)-S_j). If q>H the zero alternative is
  impossible, so a detector exists on that prefix. Equivalently the
  conclusion is a signed prefix detector or q<=H. The local subset-sum
  condition sum_(j<r)y_j<2^(r-1) does not by itself exclude exact zeros:
  it holds in a primitive positive rational unit cycle with an exact
  zero, and in an ordinary integer literal-unit transient with an exact
  zero. These examples concern the local density step, without claiming
  the stronger geometric hypothesis for the rational example.
status: proved
tier: 0
depends_on: [L2186]
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2187_adaptive_prefix_alternative

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2187_adaptive_prefix_alternative/_proof|_proof]]: Geometric prefix growth, subset residues, the nonzero dyadic slope and two literal exact-zero counterexamples isolate the remaining branch.

***

The [proof](_proof.md) supplies the short-prefix density directly from the
literal rows and keeps every exact zero. It rejects the rational witness
of L2185 at r=44, without enumerating its 2^44 subset sums. The
[[research/g0_cycles/shared_integer_values/adaptive_arity/evidence/_index|exact
evidence]] checks the inequalities and both kinds of zero witnesses.

**Standing.** Complete author-recorded proof, tier 0. No independent review
or formalization is claimed. The theorem is unconditional; the optional
period-based prefix bound in the
[[research/g0_cycles/shared_integer_values/adaptive_arity/_index|research
argument]] has its separate logarithm premise.

**Scope.** The branch q<=H contains every hypothetical integer cycle.
A 27 transient refutes local nonvanishing, not a theorem using whole-cycle
closure. The theorem supplies no contradiction in the integer branch,
and does not prove L526 or an independently confirmed weaker keystone.

## Roadmap

A full exclusion needs an additional global use of the positive literal
unit matching to resolve its small-denominator exact zeros. Enlarging a
finite sample of large-denominator cycles does not supply that step.
