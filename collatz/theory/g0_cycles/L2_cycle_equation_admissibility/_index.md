---
name: theory/g0_cycles/L2_cycle_equation_admissibility
desc: |
  L2 (cycle equation + admissibility): the exact T-cycle equation
  x_0 (2^n - 3^k) = rho_n = sum_i 3^(k-i) 2^(q_i), derived from the
  parity-vector orbit formula, with the admissibility consequences:
  k >= 1 on the nonzero integers, positive cycles force 2^n > 3^k,
  sharp rho bounds with equality characterizations, and
  minimum-element normalization. The Diophantine engine of the
  cycle area. Proved; map: shortcut T.
tags: []
sources: []
id: L2
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  nonzero integers: a T-cycle traversal x_0, x_1, ..., x_n = x_0 of
  period n >= 1 (not necessarily minimal) with k odd steps at
  positions 0 <= q_1 < q_2 < ... < q_k <= n - 1 satisfies the exact
  cycle equation x_0 (2^n - 3^k) = rho_n = sum_{i=1}^{k} 3^{k-i}
  2^{q_i}. Consequences: (a) k >= 1 and n >= 1 for every cycle on
  the nonzero integers; (b) positive cycles force 2^n > 3^k (all
  elements negative forces 2^n < 3^k); (c) for any admissible
  position set, 3^k - 2^k <= rho_n <= 2^{n-k} (3^k - 2^k), with
  equality on the left iff q_i = i - 1 (all odd steps first) and on
  the right iff q_i = n - k + i - 1 (all odd steps last); (d) a
  minimal-period cycle on Z+ rotated to start at its least element
  x_min has x_min odd, q_1 = 0, and x_min = rho_n / (2^n - 3^k)
  within the bounds transported from (c). The equation is a
  necessary condition; realizability of an arbitrary parity word by
  an actual positive cycle is not claimed sufficient from
  integrality alone. [map: shortcut T]
status: proved
tier: 2
lean: Collatz.L2.claim
depends_on: []
created: 2026-07-23T16:35:50Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L2_cycle_equation_admissibility

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2_cycle_equation_admissibility/_proof|_proof]]: Proof of L2 (cycle equation + admissibility): the orbit formula
by induction, the cycle equation by closing it up, the four
consequences, and the integrality-forces-parity-match remark.

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/_index|evidence/]]: Machine evidence for L2: the orbit formula on random words and
true orbits, the cycle equation on all four known cycles,
exhaustive rho-bound and sharpness checks, minimum normalization,
and the integral-realizer scan.

***

**Significance.** This is the Diophantine engine of the cycle area: it
converts "T-cycle" into the exact exponential-Diophantine equation
x_0 (2^n - 3^k) = rho_n, on which every counting, valuation, and
approximation argument downstream operates. The admissibility consequences
fix the standing conventions -- positions indexed from 0, exponents 3^{k-i},
minimum rotation with q_1 = 0 -- used by the whole area, notably the product
identity [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] and the packaged
algebra of [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6]], the
cycle algebra package. Conclusions transfer to the charter map via
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]], the cycle bijection.

**Fidelity notes.** The statement is the engine of the classical cycle
literature (Steiner's, Simons--de Weger's, and Hercher's arguments all work
from equivalent forms), re-derived from scratch to fix conventions; no
novelty is claimed for the theorem itself. Three boundary details are part
of the statement's exact shape: the traversal period need not be minimal
(the equation holds for every period); the domain is the nonzero integers
(consequence (a) fails at 0, where every k = 0 equation degenerates); and
the kernel form states clause (d)'s value pinning division-free,
through the equation x (2^n - 3^k) = rho_n together with positivity of the
bracket, rather than as a quotient. The kernel packaging also covers the
formal statement at n = 0 and non-minimal periods -- a strict superset of
the prose; nothing here depends on excluding them.

**The realizability caveat, sharpened.** The equation is necessary, not
sufficient: an arbitrary parity word v in {0,1}^n with k ones defines the
rational fixed point x(v) = rho(v) / (2^n - 3^k) of the affine composite
prescribed by v, but x(v) is an actual T-cycle element only under further
conditions. A 2-adic remark in [_proof.md](_proof.md) pins down where the gap
lives: if x(v) is a nonzero *integer*, the true parities of its iterates
necessarily match v (a mismatch sends the 2-adic valuation of the iterates
strictly and irreversibly negative, so the affine loop could not close on
an integer). The residual gap for cycle exclusion on Z+ is therefore
integrality and sign, not parity fidelity: x(v) can be non-integral, and it
can be a negative integer (the word (1, 1, 0) realizes -5). This gap is
precisely where uniform-in-m exclusion must live -- see
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]], the
real-relaxation barrier, for the statement of what any uniform exclusion
must consume.

**How to verify.** [_proof.md](_proof.md) is self-contained (induction for
the orbit formula, then closing the loop; each consequence is a short
argument on top). `evidence/main.py` checks the orbit formula as a formal
affine identity over exact rationals on seeded random parity words and
against true shortcut orbits, the cycle equation and both rho forms on all
four known cycles (positive and negative), the rho bounds and both equality
characterizations exhaustively over every admissible position set for all
n <= 12, minimum normalization on the positive fixture, and the
integral-realizer scan supporting the 2-adic remark (every nonzero integral
realizer with word length <= 14 is parity-faithful). Runtime well under a
second (`--quick` trims the exhaustive ranges).

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with green machine evidence. Holding at tier 2: an independent
fresh-context refutation campaign — an
integral-realizer scan of all parity words to n = 17 (exactly 59 nonzero
integral realizers, all parity-faithful, all rotations or multiples of
true cycles), the formal-orbit identity exhaustive to n = 12 with two
independent rho implementations, and both directions of clause (c) to n =
13 — failed to refute the claim; and the declaration named in the `lean:`
field exists in the Lean corpus, passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide), and renders the
whole statement faithfully, confirmed by a non-author statement audit. No
record of that statement audit (revision, scope, verdict) is retained in
this repository; the tier rests on this card's assertion until a record is
filed under `evidence/verify/` or the tier is revised.
Chaining the kernel forms of L1 and
L2 requires the cycle-encoding bridge noted on
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]].

**Literature.** Consistency-only, as the fidelity notes state: the
statement is the engine of the classical cycle literature --
[[library/hercher_2023_no_mcycles_91/_index|the cycles shelf's Hercher card]] and
[[library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger card]] hold the arguments that work from equivalent
forms -- while the derivation here is from scratch to fix
conventions, with no source on the proof path.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's Diophantine engine: the exact
cycle equation on which every counting, valuation, and approximation
argument of the area operates]].

## Roadmap

Closed -- nothing open; a tier-2 kernel-warranted engine whose
realizability caveat is part of the statement, not a gap.

- [x] Proved; tier 2: the declaration `Collatz.L2.claim` passes the
  axiom audit and renders the whole statement faithfully, confirmed by
  a non-author statement audit. No record of that statement audit
  (revision, scope, verdict) is retained in this repository; the tier
  rests on this card's assertion until a record is filed under
  `evidence/verify/` or the tier is revised.
- [x] Survived an independent fresh-context refutation campaign
  (integral-realizer scan to n = 17, exhaustive formal-orbit and
  rho-bound checks).
- [x] Evidence green: orbit formula, cycle equation on all four known
  cycles, rho bounds and sharpness exhaustive to n <= 12, the 2-adic
  integral-realizer scan.
