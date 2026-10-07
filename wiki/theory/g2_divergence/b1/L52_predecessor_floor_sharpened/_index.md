---
name: theory/g2_divergence/b1/L52_predecessor_floor_sharpened
desc: |
  L52 (predecessor floor sharpened): on the charter map C, every
  root m not divisible by 3 has P_m(x) >= c_* (x/m)^(27/64) for all
  real x >= m, with c_* ~ 3.74e-3 an explicit certified rational --
  the 27/64 lift of L40's 9/40 floor. Mod-9 class system with
  min-over-lifts, ray-block box-closure recursion, monotone
  y-induction, exact-rational Perron certificate at
  lambda = 2^(27/64). Second rung of the ladder. Proved; map: C.
tags: []
sources: []
id: L52
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n. For m in Z+ let
  Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
  P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
  dividing m and every real x >= m:
  P_m(x) >= c_* (x/m)^(27/64), where
  c_* = 8095023335726428583502783/2166063406385685928716795904
  (~3.74e-3) is an explicit certified rational. In normal form:
  theta = 27/64 = 0.421875, c = c_*, K = 1 (threshold x >= m,
  linear), all constants absolute (independent of m). Same
  quantifiers as L40: cycle members and even roots included, no
  exceptional roots, no averaging, no convergence input. [map: C]
status: proved
tier: 0
depends_on: [L40]
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T22:39:23Z
---

# theory/g2_divergence/b1/L52_predecessor_floor_sharpened

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|_proof]]: Proof of L52 (predecessor floor sharpened to 27/64): box-closure
counts, the ray-block recursion (Lemma F), the truncated mod-9
class system with min-over-lifts (Lemma G), linear growth by
monotone y-induction from an exact-rational Perron certificate at
lambda = 2^(27/64) (Lemma H), and the six-step assembly seeding at
a designated non-cycle child. Every load-bearing inequality is an
integer power comparison.

[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/_index|evidence/]]: Machine evidence for L52: term tables re-derived from the map,
own certified weights (one-sided-safe), all six Perron-certificate
inequalities and the c_* certification in exact rationals, the
feasibility frontier (28/64 and 273/640 must and do fail), the
3n-1 mirror with bit-identical margins, Step A's designated
non-cycle child, Lemma F's recursion against exact backward-BFS
box-closure counts (184 pairs, 0 violations), and the end-to-end
floor at real-x resolution. Exact arithmetic only.

***

**Significance.** The second rung of the C-native
predecessor-pressure ladder: the exponent of the root-uniform
counting floor rises from 9/40 = 0.225
([[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]],
the elementary base rung whose Lemmas A, B, D this proof consumes as
substrate) to 27/64 = 0.421875, at the price of the constant
(1/4 -> ~3.74e-3) and of an argument that is certified rather than
hand-checked. The machinery introduced here — box-closure counts, the
ray-block recursion, fertile classes mod 9 with min-over-lifts, the
monotone y-induction, and an exact-rational Perron-style certificate
at lambda = 2^theta — is the template that the higher rungs L148
(k = 3, theta = 149/256) and L149 (k = 4, theta = 41/64) instantiate
at deeper 3-adic levels. Quantifiers are unweakened relative to L40:
every root m with 3 nmid m (odd or even, cycle member or not), every
real x >= m, absolute constants, no convergence input anywhere.

**Dependency shape.** `depends_on: [L40]` records a PROOF-level
consumption: Lemmas A (inverse step), B(i) (rays), and D (mod-9
window) of L40's proof page are this argument's elementary substrate
— a defect there would fell both floors. The THEOREM of L40 is never
consumed (the 27/64 floor does not use the 9/40 floor), so the two
statements stand or fall with the shared lemmas, not with each other.

**Honesty: a repaired defect, disclosed.** An earlier assembly of
this argument set the y-induction base at [0, smax - alpha] (the
maximal retardation) instead of [0, smax] (the maximal shift). The
induction step cannot reach back from the shorter base — the step
consumes all four certificate terms, which needs the deepest branch
node (shift 12) inside the box. The defect was caught and fixed
before this claim was recorded; it moved only the assembled constant
(candidate ~5.94e-3 -> certified ~3.74e-3, one factor 3^theta) and
never the exponent, the class vector, or the certificate. The filed
statement carries the corrected constant. The lesson generalizes to
every rung: the base interval must cover the maximal SHIFT, and the
recursion at height y may use only shifts s_i <= y (see the remark
after Lemma H in [_proof.md](_proof.md)).

**Honesty: what is NOT claimed.** 27/64 is not the k = 2 system's
capacity, let alone the truth. The certified value sits below the
J = 2 truncated-window frontier (~0.4261: the evidence shows
273/640 = 0.4265625 already infeasible for this class vector), which
sits below the J = 3 frontier (~0.4350), which sits below the
untruncated C-native k = 2 supremum — numerically indistinguishable
from the shortcut-map value gamma_2 = 0.4365880 printed in Table 2
(preprint page 16) of Krasikov-Lagarias 2003, which takes its k <= 9
values from Applegate-Lagarias (arXiv math/0205002, Acta Arith. 109;
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|the analytic shelf's held
Krasikov-Lagarias 2003 card grounds this frontier comparison --
consistency-only, not a proof dependency]]). The ~0.4261 and ~0.4350
frontiers and the agreement with gamma_2 are the estimates the
constant_polish door reports; on the frontier side the retained
evidence certifies only that this class vector fails at 273/640 and
28/64. And the true expectation
for each fixed fertile root is positive density (exponent 1). What
27/64 buys over the literature ladder is effectivity and scope:
explicit rational c_*, threshold K = 1 linear in m, charter-map
native, cycle roots included (the Krasikov-Lagarias infima exclude
shortcut-map cycle targets; Step A of the proof seats cycle roots
explicitly). Extensions beyond k = 2 are the ladder's business: k = 3
and k = 4 are filed as
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] and
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]]; k >= 5 systems
are unbuilt —
the class count triples per level while the certified increment
shrinks (~0.197, ~0.160, ~0.059 from 9/40 through 41/64), so the
ladder's certified route flattens
(see the doors of the rung claims).

**Sign honesty.** The construction is sign-blind: the 3n - 1 cousin's
class system is the exact negation relabeling of this one, and the
same certificate certifies the same exponent there with identical
margins — the evidence checks this bit-identically. No convergence
information is carried by a predecessor floor; this is backward-tree
geometry, usable inside convergence arguments but not itself one.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
three lemmas (F: ray-block recursion; G: truncated class system; H:
linear growth), the exact certificate data, and a six-step assembly.
Every load-bearing inequality reduces to a comparison of explicit
integers. `evidence/main.py` re-derives the term tables from the map,
constructs its own certified weights (independent of any pinned
table; lower bounds are one-sided-safe), verifies all certificate
inequalities and the c_* certification exactly, exercises the
frontier (28/64 and 273/640 must and do fail), tests Lemma F's
recursion against exact backward-BFS box-closure counts, runs the
3n - 1 mirror bit-identically, and checks the end-to-end floor at
real-x resolution on a battery of roots.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L52 as the ladder's first sharpened rung -- the certified 27/64 floor
that L104 transports to bad-set size and whose template L148/L149
instantiate deeper]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md);
machine evidence green in quick and full modes. Recorded by its author (tier 0).
This card describes a fresh-context refutation review -- the filed statement
matched digit-for-digit to the registry row (the exact rational c_*,
theta = 27/64, K = 1, quantifiers unweakened), the depends_on [L40] edge
confirmed non-circular (proof-level consumption of L40's lemmas, never its
theorem), every lemma re-derived hostilely (Lemma F's injection/disjointness via
the forced even descent, Lemma G's term tables by hand for two classes with the
truncation direction checked, Lemma H's real-y induction with the DECLARED base
repair scrutinized hardest and found genuinely proved and structurally
necessary, step A's at-most-one-cycle-child argument including the m = 1 corner,
and the full exponent arithmetic of steps B-F), both evidence modes green with
mutation-confirmed teeth (corrupted gamma and corrupted class vector both
convict; the c_* certification is tight to about a part per billion), and four
original attacks (two-sided TRUE-SUP margin enclosures at precision 2^-192
showing 27/64 feasibility is genuine and BOTH frontier failures -- 273/640 and
28/64 -- are genuine at sup weights rather than weight-slack artifacts; a
ground-truth lift-structure check on 7,167 fresh roots; the Lemma F recursion on
747 fresh pairs to depth 13; end-to-end real-x floors at six fresh roots to
2^20) -- that failed to refute the claim. The review's one precision finding is
recorded honestly: the main harness certifies the frontier infeasibilities with
lower-bound weights (one-sided for that purpose); the review's sup-weight
enclosures confirm both failures are genuine regardless, and that enclosure
harness is retained verbatim under
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. No record
of that review (revision, scope, verdict, grade) is retained.

## Roadmap

The delivered floor, its disclosed base repair, and the described scrutiny are
folded into the standing prose. The verification record and the doors:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader, with the dependency L40 reading tier
  at least 1 at filing (it reads tier 0 in the live ledger). The review
  described in Standing has none; the retained enclosure harness is a leg, not a
  report.

- [ ]
  [[research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/finer_class_systems/_index|finer_class_systems]]
  dormant: its main branch graduated to L148/L149; the k >= 5 tail is priced as
  diminishing returns.
- [ ]
  [[research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/constant_polish/_index|constant_polish]]
  open: J = 3 window tables (frontier ~0.4350), a smaller delta lag, and
  rationalization margin, all inside the proved architecture; ceiling ~0.4366.

**Next:**

1. Extend the tables to J = 3 -- the largest single mechanical gain
   in constant_polish (Lemmas F, G, H hold verbatim for any J).
2. Tune the delta lag and re-search the class vector with visible
   margin; constant-level polish of c_* at fixed theta is
   independent of the exponent moves.

## Research

Approaches and exploratory work concerning L52 are collected in
[[research/g2_divergence/b1/predecessor_floor_sharpened_l52/_index|its research collection]].
