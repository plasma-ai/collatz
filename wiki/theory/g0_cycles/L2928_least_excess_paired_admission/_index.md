---
name: theory/g0_cycles/L2928_least_excess_paired_admission
desc: "One lexicographic rank combines literal block folds and half targets; seven paired-exponent families admit the changing-height domain."
tags: []
sources: []
id: L2928
statement: |
  Rank primitive nontrivial positive ordinary odd 3x+1 cycles by
  (A-K,m) lexicographically, where K is the odd period, A the total
  exponent, and m the number of exponents above one. A literal
  nontrivial ordinary target with the same presented K,A and fewer
  blocks strictly lowers this rank, as does any ordinary target in
  the (K/2,A/2) cell. Suppose a cycle of globally least such rank
  decomposes into (1^s,k,(2k-1)^r,k), with fixed k>=2 and s,r>=0.
  Put q=2^k+3. It has gcd(q,2^A-3^K)>1. If this gcd has a prime
  divisor p with v2(ord_p(2))<=v2(k-1), then K,A are even.
  For each k in {2,3,5,7,9,13,17}, every prime divisor of q has
  that property and the source has nonconstant absolute half
  discrepancy. Hence a half-cell target would contradict the same
  least rank, without a globally least-period hypothesis. No such
  target is supplied.
status: proved
tier: 0
depends_on: [L1082, L2927]
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2928_least_excess_paired_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2928_least_excess_paired_admission/_proof|_proof]]: Excess and block rank, the two-primary normalizer criterion, and the constant-height bound.

[[theory/g0_cycles/L2928_least_excess_paired_admission/evidence/_index|evidence/]]: Exact prime orders, the coprime nineteen-normalizer guard, and the native rank control.

***

**Standing.** Author-recorded, tier 0. This is a coverage and composition
result for the [[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection|ordinary paired-source construction]].
It proves no uniform target existence and no strictly weaker keystone.

**Dependency roles.**
[[theory/g0_cycles/L2927_paired_exponent_normalizer/_index|L2927 supplies the literal fold and its normalizer denominator]].
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082 excludes the constant absolute heights through twenty]],
which cover the seven stated values of k. The rank and multiplicative-order
arguments are elementary and given in the proof.

The rank also accepts L2926's same-count literal block targets. It does
not automatically accept a maximum-only descent or an arbitrary smaller-block
target with increased A-K. Those operations retain their own rank obligations.

The k=4 word with run lengths (8,8,8,9) has coprime totals (41,65),
minimum above 313 and a surviving normalizer nineteen. It is rational,
and guards the scope of the arithmetic admission rather than refuting an
integer-source assertion.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2928_least_excess_paired_admission/evidence/main.py`.

## Roadmap

The stated admission and rank comparison are proved at author standing.
Constructing an ordinary half target from the admitted source remains open.
Other paired parameters can retain normalizer primes outside the order
criterion; arbitrary source grammars remain separate coverage obligations.
