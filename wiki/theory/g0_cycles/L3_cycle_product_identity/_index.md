---
name: theory/g0_cycles/L3_cycle_product_identity
desc: |
  L3 (cycle product identity): 2^n / 3^k = prod (1 + 1/(3 x_j)) over
  the odd elements of a T-cycle; positive cycles force
  0 < n/k - log2(3) < 1/(3 x_min log 2), so n/k is a
  continued-fraction convergent of log2(3) whenever k^2 <= x_min.
  The hinge every Diophantine cycle attack turns on; the sign flips
  on the negative cycles. Proved; map: shortcut T.
tags: []
sources: []
id: L3
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  nonzero integers, let x_0, ..., x_n = x_0 be a T-cycle traversal
  of period n with k odd steps. (i) Product identity: 2^n / 3^k =
  prod over odd x_j (0 <= j < n) of (1 + 1/(3 x_j)). (ii) Positive
  cycles: if all x_j > 0 and k >= 1, every factor exceeds 1, so
  2^n > 3^k, and with x_min := min_j x_j: 0 < n log 2 - k log 3 <=
  k log(1 + 1/(3 x_min)) < k / (3 x_min) (natural logs).
  (iii) Approximation form: 0 < n/k - log_2 3 < 1 / (3 x_min log 2).
  (iv) Convergent window: if moreover 2 k^2 <= 3 x_min log 2 -- in
  particular whenever k^2 <= x_min -- then n/k equals a
  continued-fraction convergent of log_2 3. (v) Negative cycles: if
  all x_j <= -1, every factor lies in (0, 1), so 2^n < 3^k, and the
  positivity consequences (ii)-(iv) do not transfer. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L3.claim
depends_on:
  - L1
  - L2
created: 2026-07-23T16:35:50Z
updated: 2026-10-07T20:19:37Z
---

# theory/g0_cycles/L3_cycle_product_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L3_cycle_product_identity/_proof|_proof]]: Proof of L3 (cycle product identity) by telescoping the cycle
traversal, with the positivity chain, Legendre window, and
negative sign flip.

[[theory/g0_cycles/L3_cycle_product_identity/evidence/_index|evidence/]]: Machine evidence for L3: the exact product identity on all four
known cycles, the multiplicative sharp form, certified-enclosure
approximation and convergent checks, and the negative sign flips.

***

**Significance.** This is the hinge every Diophantine cycle attack turns
on: it converts the cycle equation of
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] into a statement of
rational approximation -- a nontrivial positive cycle forces n/k to
approximate log_2 3 to within 1/(3 x_min log 2), so verification floors on
x_min translate into continued-fraction constraints on the cycle's shape.
Every cycle-length bound in the classical literature (Steiner through
Hercher) runs through this mechanism or a refinement of it. Conclusions
transfer to the charter map via
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]]; note the exponents n, k are
counted in the shortcut convention.

**Citing clauses.** The five clauses carry stable names -- product
identity (i), positive-cycle bound (ii), approximation form (iii),
convergent window (iv), negative flip (v). Downstream pages should cite
by name (optionally with the numeral); a bare numeral without its name
invites transcription drift between the approximation form and the
convergent window, which package the same window mechanism at different
strengths.

**Reach of the convergent window, calibrated.** Two facts prevent
overclaiming the convergent window (iv). First, with x_min > 2^71
(the verification floor named as the conditional hypothesis of
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]], the
conditional cycle length floor),
the sufficient condition k^2 <= x_min covers exactly k <= isqrt(2^71) =
48 592 007 999, about 4.86 * 10^10: any nontrivial positive cycle with at
most that many odd steps would have n/k a literal convergent of log_2 3.
Second, conditional on BOTH of L4's named computational inputs --
the same 2^71 floor and Hercher's Corollary-29 computation, a
program-reliance leg --
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]] places
K > 1.375 * 10^11 odd
elements in every nontrivial cycle -- *above* this window. So at the 2^71
floor the raw Legendre form of the convergent window is vacuous for
surviving cycles; what bites beyond it is the sharper interval and
denominator analysis of the Hercher-style block arguments, not (iv) as
stated. Recorded deliberately: the convergent window (iv) is the
entry-level form of the mechanism, not the frontier.

**Calibration against the frontier.** The self-derived positive-cycle
bound (ii), in its approximation form (iii), reproduces the
shape of Hercher's m-independent bound (Hercher's Theorem 27, page 19 of arXiv v3,
2023: delta <
(K+L)/K < delta + (3/4) * 1/(3 X_0 log 2), with Hercher's delta = log_2 3, Hercher's
(K+L)/K our n/k, Hercher's X_0 our verification floor): the constant here is
1/(3 x_min log 2), Hercher's is 3/4 of that with x_min replaced by the floor.
Hercher's 25 percent gain comes from a block-structure case analysis, not from a
different mechanism -- which confirms the derivation and locates exactly
what combinatorial refinement buys at the m-independent level.

**How to verify.** [_proof.md](_proof.md) telescopes the traversal for (i);
(ii)-(v) are short consequences, with Legendre's convergent criterion
cited classically. `evidence/main.py` checks the product identity
(i) as an exact Fraction
identity on all four known cycles, the positive-cycle bound (ii) in its
exact multiplicative form
3^k < 2^n <= 3^k (1 + 1/(3 x_min))^k on the positive fixture, (iii) and
the Legendre distance |n/k - log_2 3| < 1/(2 k^2) on the trivial cycle
with certified rational enclosures (log_2 3 from the shared exact-log
tools; ln 2 from an exact series with tail bound), the convergent
conclusion of (iv) (2/1 is a convergent of log_2 3, computed from the
certified enclosure), the window-edge integer isqrt(2^71), the sign flips
(v) on all three negative cycles with exact factor-range checks, and a
mutation check. Runtime under a second.

The separate
[[theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/_index|fidelity evidence entrypoint]]
binds the retained report editions, frozen subject and current declarations,
then runs the Python keeper and the two standalone Lean checks.
Its default checks six explicit traversal witnesses, eight continued-fraction
convergents and the keeper's named definition bridges. It does not run the
repository build or the claim axiom audit; the original fixture entrypoint
above remains separate.

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md)
(Legendre's criterion cited classically). Kernel-checked and recorded by its
author (tier 0): the non-author
[promotion decision](evidence/verify/lean_fidelity/promotion/DECISION.json)
of 2026-09-14 held only while the Lean subtree, the retained evidence, and the
statement and Lean field stayed as filed. The Lean subtree has changed since
2026-09-17 (comments in 72 modules, an unimported module deleted, the audit
program, gate scripts and fixtures, the manifest's compiler fields and this
claim's Lean README) without touching L3's declaration modules, statement
surface or import closure, and a gold keeper subject file was edited on
2026-10-01, so by the decision's own terms tier 2 needs a fresh non-author
clean-checkout gate and a fresh decision, and the earlier refutation review
this card describes confers no tier because its report, grade and exact
reviewed inputs are not retained. The retained whole-statement fidelity
examination and accepted distinct grade, the
[completed non-author clean gate](evidence/verify/lean_fidelity/promotion/CLEAN_GATE_SUMMARY.md)
of that time and the decision stay filed with their historical wording.

An earlier independent fresh-context refutation review failed to refute
the claim: a 5n+1 stress on its three genuine cycles with independent rational
atanh enclosures and certified convergent windows, an independent e^2 < 8
certification, re-derivation of the unreduced direction (which loosens,
the correct erratum direction), the converse guard, and the 3n-1 twin.
Its primary historical report and exact reviewed inputs are not retained;
the present fidelity finding and promotion decision do not supply them.

**Lean coverage.** The
[five-clause construction](../../../../lean/Collatz/G0Cycles/L3_CycleProductIdentity/README.md)
gives universal kernel proofs of (i)-(v) for positive-length, nonzero integer
shortcut traversals. The odd-position product and actual odd-step count retain
multiplicity under repeated traversals; rotations and negative cycles are
included, and the tail after closure is unrestricted. The minimum is attained
among the displayed values. For positive traversals with at least one odd
step, the declarations prove the factor and natural-power comparisons, the
complete logarithmic chain, and its strict real approximation form. The exact
window `2 k^2 <= 3 x_min log 2` gives literal rational equality of n/k with a
continued-fraction convergent; reduction may lower its denominator. A kernel
proof of `3 log 2 > 2` supplies the `k^2 <= x_min` corollary. On negative
traversals the positive odd count is derived, each factor lies in (0,1), and
the natural-power comparison reverses. No coprimality, least-period,
distinct-values, or minimum-start assumption is added. The existing
`Collatz` declarations are assembled as `Collatz.L3.claim`, whose type is
`Collatz.L3.statement`, the conjunction of five named clause propositions in
[Statement.lean](../../../../lean/Collatz/G0Cycles/L3_CycleProductIdentity/Statement.lean).
The traversal, count and minimum definition bodies are preserved in an L3-local
[Definitions.lean](../../../../lean/Collatz/G0Cycles/L3_CycleProductIdentity/Definitions.lean)
leaf. The
[[theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/_index|retained whole-statement fidelity examination and accepted distinct grade]]
record the independent examiner and the distinct Claude Fable 5.1
grader, both fresh-context and sealed. The accepted finding covers the
shared scope, all five clauses and their conjunction: (iii)-(iv) inherit the
positive-cycle and k >= 1 hypotheses, repeated visits retain multiplicity,
and negative nontransfer concerns the loss of the positive deductions;
negative cycle ratios may still be convergents. The exact subject, the
declarations at their canonical origin revision, the report and the grade
accompany the record. The older review summary in Standing still lacks its
primary historical report and exact reviewed inputs. This new fidelity finding
is separate from that historical limitation.
The [non-author clean gate record](evidence/verify/lean_fidelity/promotion/CLEAN_GATE_RECORD.json)
records the successful build and axiom audit on the Lean subtree of its
time, and the non-author decider's
[separate promotion decision](evidence/verify/lean_fidelity/promotion/DECISION.json)
found the grader's filing conditions met and warranted tier 2 while that
Lean subtree, the statement and Lean field, and the retained evidence as
filed remained unchanged; the subtree has changed since and a gold keeper
subject file was edited on 2026-10-01, so the decision no longer holds and
tier 2 waits on a fresh non-author clean-checkout gate and a fresh decision.
The exact decision preserves the disclosed independence,
role and interpretation limits. The decider was also the lifecycle
operator, distinct from the examiner, grader and author; the decision
discloses the shared model family with the grader. The gate checked
refusal-stamp freshness and did not rerun the full refusal suite.

**Literature.** Consistency-only:
[[../library/hercher_2023_no_mcycles_91/_index|the cycles shelf's Hercher card holds
the Theorem 27 this page's frontier calibration reads]] -- the
self-derived bound (ii), in its approximation form (iii), reproduces its
shape and locates the 25 percent block-structure gain; no source sits on
the proof path.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's hinge: the product identity that
turns the cycle equation into rational approximation of log2 3,
through which every verification floor constrains cycle shape]].

## Roadmap

The mathematical claim is closed: the hinge identity is proved and calibrated,
and the frontier beyond its convergent window (iv) belongs to the
Hercher-style block arguments, not to this card. The retained whole-statement
fidelity finding, completed non-author clean gate and non-author promotion
decision are filed; the tier they warranted lapsed with the Lean subtree they
named and with the gold keeper file edited on 2026-10-01, and the card stands
at tier 0 until a fresh non-author clean-checkout gate and a fresh decision.

- [ ] Tier 2 restored: the edited gold keeper file's edit recorded in the
  record's transformation list, then a fresh non-author clean-checkout gate of
  the current Lean subtree and a fresh decision (or a fresh retained graded
  refutation review for tier 1); the whole-statement fidelity examination and
  accepted distinct grade are retained with their exact subject and disclosed
  limits.
- [x] Evidence green: the exact product identity on all four known
  cycles, certified-enclosure approximation and convergent checks, the
  negative sign flips.
- [x] Reach calibrated deliberately: at the 2^71 floor the raw
  Legendre form of (iv) is vacuous for surviving cycles -- recorded so
  the entry-level form is never mistaken for the frontier.
