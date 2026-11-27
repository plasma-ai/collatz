---
name: theory/models_computation/guarded_mod8/L1211_aperiodic_accepted_support_obstruction
desc: "Actual-marker relevance and aperiodic lower support obstruct bounded automatic upper resets."
tags: []
sources: []
id: L1211
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n, let E4 be
  the positive integers with T^i(n)=7 modulo 8 for some 0<=i<=4,
  and let Omega_H={n>=H: 3 does not divide n and n is outside E4}.
  Let U be a finite-valued nonnegative integer binary automatic function and let Y be a
  nonnegative integer weighted binary automaton with support monoid S.
  Suppose every support SCC without a killing word has bounded internal
  products and every local group in the minimal ideal of S is trivial.
  Form the joint unflagged monoid of U, numeral residue modulo 3, any
  finite digit labels, and the Boolean supports of Y. Suppose it has a
  nonempty binary idempotent marker P in its minimal ideal, with Y
  projection e, for which the following actual-marker condition holds:
  some parity word beta0 over {10110110,10110110110} has low s-bit Terras
  residue yPz, 7<=s<=|beta0|, and some state h in a killed SCC has
  M_omega(h,h)>=2 for a nonempty binary word omega, with h reachable
  from alpha^T B(1)e and coreachable to eB(z)beta. Then (U(n),Y(bin n))
  is not lexicographically weakly decreasing on every T step with both
  endpoints in Omega_H, for any H. Reachability allows arbitrary finite
  binary words. The labels are folded into the automaton states, and
  canonical binary numerals are read most significant bit first.
status: proved
tier: 0
depends_on: ["L1201", "L1209", "L1210"]
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T19:52:16Z
---

# theory/models_computation/guarded_mod8/L1211_aperiodic_accepted_support_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1211_aperiodic_accepted_support_obstruction/_proof|_proof]]: Flagged minimal ideals, exact corner acceptance and the conditional source-to-target contradiction.

***

The [proof](_proof.md) constructs a flagged heavy window separately
from the ordinary binary marker. A trivial local support group makes its
heavy contribution accepted for every intervening target configuration.
The periodic source bound and the finite upper minimum then contradict
lower weak descent.

Write Y(w)=alpha^T M_w beta and B(w)=support(M_w). In Boolean
expressions the initial and final vectors mean their positive supports.
For a parity word of length m, its Terras residue is the unique class
modulo 2^m realizing those shortcut parities.

## Standing and scope

Author-recorded, tier 0. The actual-marker condition is a hypothesis,
not a consequence of global trimming. A killed SCC has some word whose
matrix product restricted to it is zero. Bounded internal products mean
a uniform entry bound over all restricted word products.

The proof consumes
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201's finite-family and fixed-word occurrence inputs]],
[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_index|L1209's endpoint minimum and conditional regular transfer]], and
[[theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_index|L1210's periodic source-tail estimate]],
all at their author-recorded standing. It does not consume L1205 or L1207.
An unbounded-upper extension keeps the additional L1205 source premises
explicit in the research sketch.

## How to verify

Read the finite minimal-ideal argument and then the actual-marker
application. Run from the repository root
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The exact small support calculations test the lift, local group and
six-state obstruction; the written argument proves the quantified claim.

## Roadmap

The stated implication has an author proof. Its relevance hypothesis and
trivial-group hypothesis are substantive. The
[[research/models_computation/guarded_mod8_termination/accepted_support|nontrivial-group example and joint-support gap]]
explain the missing general extension. No termination conclusion follows.
