---
name: theory/g0_cycles/L6_cycle_algebra_package
desc: |
  L6 (cycle algebra package): the parity-vector algebra of the
  generalized-sign shortcut map T_d on the odd-denominator
  rationals -- composition formula, unique rational fixed point,
  realization of EVERY parity vector as a rational T_d-cycle,
  integrality criterion, product-form pinch with cousin flip, exact
  floor dead test with column decision, and the C<->T bridge with
  the negative-min trap pinned. Independent of L1/L2 by design.
  Proved; map: shortcut T_d + C bridge.
tags: []
sources: []
id: L6
statement: |
  For d in {+1, -1} let T_d(x) = x/2 (x even), (3x + d)/2 (x odd) on
  the odd-denominator rationals Q_odd (parity = numerator parity),
  and C_d(x) = x/2 (x even), 3x + d (x odd); T_{+1} is the shortcut
  map T. Package: (i) s-driven iterates satisfy 2^n x_n = 3^k x_0 +
  d rho(s), rho(s) = sum_{s_j = 1} 3^{a_j} 2^j, a_j = #{i > j :
  s_i = 1}; (ii) for n >= 1 the s-driven map has the unique rational
  fixed point x_0(s, d) = d rho(s) / (2^n - 3^k); (iii) x_0(s, d)
  lies in Q_odd and its genuine parity-driven T_d-orbit has parity
  vector exactly s -- EVERY parity vector is realized by a rational
  T_d-cycle; (iv) that cycle is integral iff (2^n - 3^k) | rho(s),
  and every integer T_d-cycle arises this way; (v) a positive
  integer T_{+1}-cycle satisfies 2^n = prod over odd steps
  (3 + 1/x_j), hence 3^k < 2^n <= (3 + 1/x_min)^k, with right
  equality iff the orbit is the trivial cycle traversed repeatedly;
  negative T_{+1}-cycles (equivalently positive 3x-1 cousins) force
  2^n < 3^k; (vi) under floor hypothesis H(V), (3V + 1)^k <=
  V^k 2^n excludes every nontrivial positive integer T_{+1}-cycle
  with n steps and k odd steps, deadness is monotone in n, and
  the single test at n_min(k) = min{n : 2^n > 3^k} decides the whole
  column k; (vii) contracting odd steps is a bijection between
  C_d-cycles and T_d-cycles on nonzero integers with N = n + k,
  K = k, minimum element preserved for positive cycles but NOT
  necessarily for negative ones. [map: shortcut T_d + C bridge]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:15:00Z
updated: 2026-10-07T20:11:06Z
---

# theory/g0_cycles/L6_cycle_algebra_package

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L6_cycle_algebra_package/_proof|_proof]]: Proof of L6: all seven parts of the cycle algebra package,
re-derived in the exact rational form machine code consumes, with
the bridge minimality-transfer step done in full.

[[theory/g0_cycles/L6_cycle_algebra_package/evidence/_index|evidence/]]: Machine evidence for L6: composition and fixed-point identities,
exhaustive realization for short words, integrality fixtures,
pinch and cousin flip, the certified floor dead-test sweep, and
the C<->T bridge on all four known cycles. Run: python main.py
[--quick].

***

**Significance.** This is the cycle area's algebra in the exact rational
form that machine verification consumes: every constant is an integer or a
Fraction, every inequality has an exact-integer form, and the certified-log
fast path is stated together with its exact fallback. The generalized sign
d makes the 3x−1 cousins first-class citizens — the negation symmetry
T_{−d}(−x) = −T_d(x) turns negative T-cycles into positive cousin cycles,
so every exclusion candidate can be run against the cousin fixtures where
cycles DO exist. Part (iii) — every parity vector is realized by a rational
T_d-cycle — is the exact statement of why cycle exclusion is an
integrality problem, the same boundary
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] draws on the
Archimedean side.

**Tandem independence.** Parts (i)–(iv) deliberately overlap
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]] and
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]: the package was
derived independently (different author lineage, different conventions —
s-driven maps on Q_odd rather than orbit formulas on Z), and the two
derivations are kept separate as a cross-check. Nothing here depends on
L1/L2; agreements between the two developments (the cycle equation, the
bijection's counting laws) are corroboration, not citation.

**The bridge minimality-transfer step.** Part (vii)'s subtle point is that
the expansion of a minimal-period T-cycle is a minimal-period C-cycle: a
value collision between an inserted intermediate 3x + d and a surviving
element z would force T(z) = z/2 = (3x + d)/2 = T(x) with z ≠ x,
contradicting injectivity of T on a cycle (a cyclic permutation). In the
prior development this one step had a defective provenance — the repair
was authored by the verifying party after the verification pin, so author
and sole checker coincided for that step. The proof here re-derives it
from scratch ([_proof.md](_proof.md), part (vii)); the historical flag is
recorded so that any future formalization treats this step as
requiring its own scrutiny rather than an inherited warrant.

**How to verify.** [_proof.md](_proof.md) proves all seven parts in order,
each self-contained. `evidence/main.py` exercises every part: the
composition formula and fixed point on seeded random words (cross-checked
against the shared tools implementations), exhaustive realization for all
words of length ≤ 10 (≤ 8 in quick mode) in both signs, the integrality
criterion on all four known T-cycles and their cousin mirrors, the exact
pinch with both equality cases and the cousin flip, the certified floor
dead-test sweep (no live column k ≤ 10^4 quick / 10^5 full, at both the
2^68 and 2^71 floors, certified fast path with exact fallback), and the
C↔T bridge on all four known cycles including the negative-min trap.
Runtime a few seconds in quick mode.

**Standing.** Proved by the self-contained arguments in [_proof.md](_proof.md),
with green machine evidence. Parts (v)–(vi) are classical in substance (the
pinch inequality goes back to the earliest cycle literature); the value is the
certified, code-backed, formalization-ready package, not novelty. The pinch-only
frontier question — which columns k the dead test can and cannot kill, and how
per-rung deadness propagates — graduated to its own claim,
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]], records are rungs.
Author-recorded (tier 0): no independent verification record (subject paths,
date, scope, verdict) is retained under `evidence/verify/`; the standing rests
on the proof and evidence named here. On 2026-10-07 the statement's (vi) clause
was corrected from "excludes the (n, k) class" to "excludes every nontrivial
positive integer T_{+1}-cycle with n steps and k odd steps", the claim
[_proof.md](_proof.md) (vi) proves (the trivial cycle at (2, 1) passes the test
for every V >= 1). On 2026-10-07 the integrality step of
[_proof.md](_proof.md) (iv) was corrected from "numerators d·rho(σ^j s) over
the same odd denominator" to "T_d-iterates of the integer x_0(s, d), and T_d
maps integers to integers", since a common denominator does not give each
rotation's divisibility. On 2026-10-07 the equality case of
[_proof.md](_proof.md) (v) was corrected from "for its even run a" to "a the
number of halvings from that odd element to the next (the odd step's own
included)", since the trivial cycle's even run is 1 while a = 2.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation's package page: parity-vector composition,
the cycle equation, and the counting interfaces the later strata
consume]].

## Roadmap

The mathematics is closed; a proved, author-recorded algebra package whose
frontier question graduated to
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]]. The open item is the
independent verification record.

- [x] All seven parts proved self-containedly in
  [_proof.md](_proof.md); machine evidence green on every part.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [x] The part (vii) bridge minimality-transfer step is re-derived from
  scratch, and its historical provenance defect stands disclosed: any
  future formalization owes that step its own scrutiny, not an inherited
  warrant.
