---
name: theory/wall/format/L175_windowed_format_infeasibility
desc: |
  L175 (windowed format infeasibility): the C1 = 0 windowed level-3
  format admits no nonzero nonnegative T_q-feasible vector for ANY
  q >= 100663/10^5, both gauges -- the upward closure of L160's
  point pin, via strict-DAG potential perturbation, tail domination
  for q >= 21/20, negation conjugacy, and a 4-subinterval corner
  certificate chain. Hence gamma(C1=0) two-sided in [0.6092,
  0.6102], (B) in [0.1597, 0.1708], ceiling >= 0.001062 below the
  published K-L value. Proved; map: shortcut T.
tags: []
sources: []
id: L175
statement: |
  Map convention: the shortcut-form sign family T_eps(x) =
  (3x + eps)/2 for odd x, x/2 for even x, eps in {+1, -1} (the shared
  tools package fixes the definitions). Setting: the C1 = 0 windowed
  level-3 format of
  [[theory/wall/format/L160_windowed_format_recomputation/_index|L160]] --
  the operator T_q on nonnegative vectors over the 18 unit classes
  U27 = (Z/27)^x, (T_q u)(a) = sum over window slots p < 40 with
  2^p a live of q^-(64p - 37) times the minimum of u over the mod-27
  lift trio of the child class, in either sign gauge. THEOREM: for
  every rational q >= 100663/10^5 there is NO nonzero nonnegative u
  with T_q u >= u componentwise, in BOTH gauges. This closes the
  upward transfer gap that weight monotonicity cannot (the p = 0
  exponent -37 is negative, so the weight q^37 grows with q and
  L160's point certificate at 100663/10^5 does not propagate
  upward). CONSEQUENCES. (i) With L160's feasibility pin at
  q = 100662/10^5, sup{feasible q} lies in [100662, 100663]/10^5 and
  gamma(C1=0) = 64 log2(sup q) is two-sided in [0.6092, 0.6102]
  (both endpoints four-place exact by bigint powers). (ii) The
  additive-budget price (B) = gamma(C1=0) - gamma_w is UNCONDITIONALLY
  two-sided in [0.1597, 0.1708] (endpoint certificates on L160's
  named pins; this theorem supplies the ceiling side). (iii) The
  certified ceiling sits >= 0.001062 below the published
  Krasikov-Lagarias untruncated level-3 value gamma_3 = 0.6112620:
  0.6112620 - 0.6102 = 0.0010620 exactly. The K-L constant is
  literature data, not a certificate of this corpus; the comparison
  is pure arithmetic on the quoted constant. PROOF SHAPE: an integer
  potential beta with an acyclic tight graph, perturbed by depth to
  beta' = beta - d with slot slack >= 1 everywhere; the conjugate
  vector v_q(a) = q^-beta'(a) contracts T_q strictly for all
  q >= 21/20 (row ratios R_a(21/20) < 1 exactly, all exponents
  positive so the bound is q-monotone); negation conjugacy carries
  every certificate to the mirror gauge; and a chain of 4 adjacent
  exact-rational subintervals with worst-corner certificates covers
  [100663/10^5, 21/20] [map: shortcut-form windowed counting format
  on U27; no integer orbits are read]
status: proved
tier: 0
lean: Collatz.L175.claim
depends_on:
  - L160
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T19:28:35Z
---

# theory/wall/format/L175_windowed_format_infeasibility

[[theory/wall/format/_index|..]]

[[theory/wall/format/L175_windowed_format_infeasibility/_proof|_proof]]: Proof of L175: the strict-DAG potential and its depth perturbation
(slot slack >= 1 everywhere), the conjugate tail-domination
certificate covering all q >= 21/20, negation conjugacy for the
mirror gauge, the 4-subinterval worst-corner certificate chain
covering [100663/10^5, 21/20], and the consequences (two-sided
gamma(C1=0), unconditional (B), separation from the published K-L
value).

[[theory/wall/format/L175_windowed_format_infeasibility/evidence/_index|evidence/]]: Machine evidence for L175: the slot system (zero violations, 8
tight slots per gauge, acyclic tight graph, beta' slack >= 1),
exact tail ratios at 21/20, the frozen 4-subinterval corner
certificates in both gauges, the conjugacy table facts, the pin
pair, and the consequence bigints. Quick ~1.5 s; full ~5 s.

***

**Significance.** The ceiling theorem of the format pair. L160
prices the C1 = 0 control from below (feasibility at 100662/10^5)
and pins a single point of infeasibility at 100663/10^5; that point
datum does not propagate upward on its own, because the p = 0 weight
q^37 grows with q while the p >= 1 weights shrink -- a genuine
two-scale obstruction, witnessed by the self-lifts (26 at +1, 1 at
-1). This claim removes the obstruction: infeasibility holds at
EVERY q >= 100663/10^5, in both gauges. With it, gamma(C1=0) stops
being a one-sided floor and becomes a two-sided exact bracket
[0.6092, 0.6102], the additive-budget price (B) becomes
unconditionally two-sided in [0.1597, 0.1708], and the C1 = 0
control provably does NOT reach the published Krasikov-Lagarias
untruncated level-3 value: switching the additive channel off leaves
a residual format gap of at least 0.001062 to that constant, on top
of the ~0.16 the budget itself carries.

**Conventions.** Shortcut map throughout, as fixed by the shared
tools package; the windowed format, live sets, lift trios, window
length 40, and the C1 = 0 booking (O-edge factor 2/3 at grid
exponent G = -37, sound by 3^64 > 2^101) are those of
[[theory/wall/format/L160_windowed_format_recomputation/_index|L160]].
Feasibility at rate q means a nonzero nonnegative u on U27 with
T_q u >= u componentwise; the two gauges are eps = +1 and eps = -1,
exchanged by the mod-27 negation a -> -a.

**Scope.** The theorem is a statement about the windowed C1 = 0 FORMAT -- the
operator T_q -- not about integer orbits, and inherits L160's calibration
reading: nothing here claims a growth floor at exponent 0.61 for any object. The
Krasikov-Lagarias comparison in consequence (iii) is arithmetic against the
constant as printed, to seven decimal places, in the k = 3 row of their Table 2
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|the
held Krasikov-Lagarias preprint's Table 2 page supplies the printed level-3
gamma, a numerical lower bound that the paper takes for k <= 9 from earlier
work]] — a comparison input, not a proof dependency); a tree-internal
certified version of that separation would need a certified lower bound on the
untruncated level-3 Perron value (the open identity lemma recorded as this
claim's dormant door). The theorem is sign-blind by construction: negation
conjugacy transports every certificate between gauges, so the ceiling is a wall
datum, not a sign datum.

**Area frame.** [[theory/wall/_index|The wall chapter frames the
infeasibility theorem as the windowed-format family's ceiling
brick: the upward closure that makes the additive budget two-sided
— a wall datum, sign-blind by construction]].

**Standing.** Proved (see [_proof.md](_proof.md)); every certificate
is integer or exact-rational, and the q-coverage is total -- the
potential argument covers q >= 21/20 and the corner chain covers
[100663/10^5, 21/20] with exact adjacency. The machine evidence
re-derives the tables and the slot system from scratch, verifies the
frozen corner certificates strictly in both gauges, re-derives a
fresh feasibility vector at the companion pin, and certifies every
displayed digit bound by bigint powers; evidence green in quick and
default modes. A feasible vector at any q >= 100663/10^5 in either
gauge would kill the theorem outright; a negative-slack slot for
beta' or a failing corner row would kill its proof. Recorded by its
author (tier 0): the declaration named in the `lean:` field exists in
the Lean corpus as the conjunction of four named parts -- the
infeasibility theorem proper (no nonzero nonnegative u with T_q u >= u
at any q >= 100663/10^5, in both gauges) together with the gamma
bracket, the budget bracket, and the K-L separation -- and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no independent whole-statement fidelity audit of it is
retained, so the kernel proof does not lift the card above
author-recorded. The header of `Fidelity.lean` records one rendering gap
such an audit would have to rule on: the statement's "no nonzero
nonnegative u" is rendered as the positive-vector feasibility predicate
`T3RFeasible`, and the nonnegative gloss has no Lean face.

## Roadmap

- [x] Proved and kernel-checked: the declaration `Collatz.L175.claim`
  exists in the Lean corpus and passes the axiom audit.
- [ ] Tier 2 needs, beside the kernel proof `Collatz.L175.claim`, a
  retained record under `evidence/verify/` of an independent
  whole-statement fidelity audit (subject paths, date, verdict)
  graded by a separate grader, ruling on the `T3RFeasible` rendering of
  the nonnegative clause; tier 1 needs a report of an independent
  fresh-context refutation review naming its subject the same way, and
  a grade.
- [x] Machine evidence green in quick and default modes; q-coverage is
  total (the potential argument covers q >= 21/20, the corner chain
  covers [100663/10^5, 21/20] with exact adjacency).
- [ ]
  [[research/wall/format/windowed_format_infeasibility_l175/doors/kl_separation/_index|kl_separation]]
  (dormant): the tree-internal certified K-L separation, blocked on a certified
  lower bound on the untruncated level-3 Perron value -- terrain owned
  elsewhere.

**Next:**

1. Wake kl_separation the day a certified lower bound on the
   untruncated level-3 value exceeding 0.6102 lands anywhere in the
   tree; the separation then becomes a two-certificate corollary.
2. The consequence brackets (i)-(ii) consume L160's pins and L160
   stands at tier 0 -- its verification (roadmapped on
   [[theory/wall/format/L160_windowed_format_recomputation/_index|L160]])
   firms them.

## Research

Approaches and exploratory work concerning L175 are collected in
[[research/wall/format/windowed_format_infeasibility_l175/_index|its research collection]].
