---
name: theory/wall/wallb/excursion/L333_consumption_battery
desc: |
  L333 (the consumption battery): the sign-consumption test made
  machine-executable -- an instance CONSUMES the sign datum iff its
  conclusion changes when the read's c is swapped. The four
  committed sign-reads (anchor letter v_2(3+c), W1 entry germ
  v_2(v_0+c), ray fixed point x* = -c, W2/W3 orientation) all
  CONSUMING with named witnesses; the parity-word cylinder and the
  2-3 lattice floor BLIND; planted cross-fed controls both
  directions; cleaning shifts b(q,c) = c/(q-2). Proved.
tags: []
sources: []
id: L333
statement: |
  Setting: full-extraction odd chains INTO the anchor 1 at q = 3,
  both signs c = +-1 (the shared tools package fixes charter C,
  shortcut T, and Syracuse); backward walks include the loop edge at
  1. Chain words are written in ORBIT order from the root v_0, with
  partial sums E_0 = 0, E_j = e_1 + ... + e_j, the power sum
  rho = sum_{j=0}^{r-1} 3^(r-1-j) 2^(E_j) (rho never reads e_r), and
  bar_3(r) = 3^r - 2^r. The cylinder instance N1 uses the shortcut
  map T_c. All arithmetic is exact (integers and rationals).

  DEFINITION (swap semantics). An INSTANCE is a proved statement
  together with the sign datum it reads (a function of c). The
  instance CONSUMES the sign datum iff its conclusion changes when
  the read's c is swapped c -> -c; it is BLIND iff its conclusion
  object is identical at both signs. Two detectors implement the
  test: a FLIP harness (the law holds under the true read AND fails
  under the swapped read, failure witness required) and an
  INVARIANCE harness (the two conclusion objects compared for
  equality). Both detectors can fail, and each is fed a planted
  instance of the other kind: the e_loop read into the invariance
  harness is flagged NON-invariant (values (2, 1)); the cylinder
  conclusion into the flip harness is NOT flagged (no flip under
  swap).

  THEOREM (battery verdicts; each leg at exactly its printed
  window). P1, the ANCHOR LETTER e_loop = v_2(3 + c) (the L324
  read): CONSUMING at both signs. The loop identity 2^e_loop = 3 + c
  fails under the swapped letter v_2(3 - c) (witnesses: at c = +1,
  3 + 1 != 2^1; at c = -1, 3 - 1 != 2^2), and a fresh backward BFS
  (budget 3r + 4) returns the diagonals B_1^+(r) = 2r and
  B_1^-(r) = r at every r <= 8 under the true read only.
  P2, the W1 ENTRY GERM d = v_2(v_0 + c) (L316's read): CONSUMING at
  both signs. Theorem W1's clauses -- (a) d >= r implies
  rho = bar_3(r); (b) 1 <= d <= r - 1 implies
  rho >= bar_3(r) + 2^d bar_3(r - d) and v_2(rho - bar_3(r)) = d;
  (c) rho = bar_3(r) iff d >= r -- hold on an any-root forward sweep
  (r = 6, odd v_0 <= 2001, both signs, letters and rho recomputed
  from scratch) under the true read and FAIL under the swapped germ
  d' = v_2(v_0 - c), with pole-crossing witnesses in both
  directions: at c = +1, v_0 = 1 has d' infinite, predicting
  rho = bar_3(6) = 665 against the actual 3367; at c = -1, v_0 = 1
  rides at rho = bar_3(6) exactly while d' = 1 demands the clause-(b)
  floor 1087. This leg is a finite-window consumption test, not a
  re-proof of W1.
  P3, the LETTER-1 RAY FIXED POINT x* = -c (the L314 read):
  CONSUMING at both signs. The identity (2x - c)/3 = x holds at
  x = -c and fails at the swapped point x = +c (exact rationals,
  both signs); the anchor-ride prediction flips (at c = -1 a 12-step
  letter-1 self-ride at the anchor is verified; at c = +1 the anchor
  has no letter-1 preimage); and the ray 377 -> 251 -> 167 -> 111
  with its mod-3 death is re-verified, including the no-preimage
  certificate at 111 over all letters e < 30.
  P4, the W2/W3 ORIENTATION (L317's read): CONSUMING, one-sided. The
  displays -- the oriented positivity cap
  3^r (v_0 + 1) <= 2^E + 2^r, cell nonemptiness
  2^E >= 2 * 3^r - 2^r, and the band floor
  rho >= bar_3(r) + 2^B bar_3(r - B) for 2^E <= 2^B 3^r with
  B in {1, 2} -- hold on EVERY enumerated INTO-1 chain of M_+
  (r <= 5, E <= 2r + 6) and fail verbatim-transported to M_- (first
  witness r = 2, v_0 = 1, word (1, 1): 18 > 8); the minus map's
  own-shift version ALSO fails (witness r = 2, v_0 = 11) -- the
  displays are +1-only exactly as stated on their page; sharpness at
  B = 1 is re-attained at the (r, E) = (2, 4) root chain (rho = 7);
  the twin diagonal 1^r violates both W2 displays at r = 2..5.
  SWAP SEMANTICS FOR P4 (anti-strawman): W2/W3 carry no read dial
  separate from the map -- the orientation (the sign of the margin
  c rho) is consumed FROM the map -- so the honest swap is MAP-swap
  at the fixed displays; a shift-only swap on the plus map merely
  weakens the cap and passes vacuously, and is recorded as the
  reason the read-dial harness does not apply to this instance, not
  as evidence.
  N1, the PARITY-WORD CYLINDER (L118's structure; shortcut map):
  BLIND. The depth-k word map is a bijection on residues mod 2^k for
  every k <= 12, and the conclusion object (k, word count,
  bijectivity) is identical at both signs; word(x) = word(x + 2^k)
  on a residue-robustness spot sweep at both signs.
  N2, the RUNG-LATTICE FLOOR D(k) = min_n |2^n - 3^k| (L125's
  object, k <= 16): BLIND BY TYPE -- the read's input signature has
  no c slot at all; the battery's stated null-by-construction cell.

  CLEANING-SHIFT TABLE (the connective legs U0/U1). For the halved
  odd branch x -> (qx + c)/2 of M_{q,c}, the shift y = x + b with
  b(q, c) = c/(q - 2) makes the branch EXACTLY y -> (q/2) y (checked
  exact for q in {3, 5}, both signs, odd sweep x < 400); the shifted
  branch's additive residual is (c - b(q - 2))/2, so the cleaning
  shift is UNIQUE per branch, and the four maps take FOUR distinct
  values +1, -1, +1/3, -1/3. The even branch's residual under the
  same shift is b/2, with unique root b = 0: no single shift cleans
  both branches unless c = 0. In backward form at q = 3 the additive
  term per odd step is t = -c/3 and b = -3t = c. (The
  position-dependence consequence -- no single affine change of
  variable linearizes the map -- is recorded in L146's
  absorption-by-normalization prose, cited not re-claimed; the
  un-halved odd branch z -> 3z + c is conjugated by w = 2z + c to
  w -> 3w exactly.)

  TRANSPORT-STATUS GUARDRAIL. A CONSUMING verdict measures
  READ-LOAD-BEARINGNESS (the read parameter is load-bearing on each
  map separately) and is INDEPENDENT of transport status; it must
  not be read as a transport-wall breach. Per instance: P1 and P2
  are covariant pairs (the law holds at both signs with the mirrored
  read; P1's globally certified ranges differ -- all r at c = -1
  against break-at-22 at c = +1, the break verified in-corpus by
  the evidence's diagonal-break ladder, B_1^+(r) = 2r at r <= 21
  and B_1^+(22) = 43 < 44, the constant tracing to L324's tables);
  P3 is mixed (the fixed-point
  identity is a covariant pair, the anchor-ride / mod-3-death
  contrast is genuinely one-sided); P4 is one-sided (+1 only, the
  only instance whose STATEMENT is sign-asymmetric). The two axes --
  read-dial against orientation statement form, covariant-pair
  against one-sided transport -- are independent: P1/P2 are
  read-dial and covariant, P4 is orientation and one-sided. The
  one-sided cells (P4's cap, P3's ride contrast) are where transport
  itself fails: the battery's wall-facing cells.

  FENCES. Finite windows exactly as printed per leg (P1 r <= 8,
  budget 3r + 4; P2 r = 6, odd v_0 <= 2001; P3 12 ride steps, ray
  letters e < 30; P4 r <= 5, E <= 2r + 6, B in {1, 2}; N1 k <= 12;
  N2 k <= 16). Instance-level operational semantics only: no new
  orbit theorem, no uniformity claim over all arguments, and no
  claim that swap-sensitivity suffices to decide anything -- it is
  the necessary-read criterion made testable. The battery TESTS the
  cited claims' statements as stated on their pages; it does not
  re-prove, extend, or move them.
status: proved
tier: 0
depends_on: [L314, L324]
created: 2026-07-24T01:55:00Z
updated: 2026-10-07T19:29:02Z
---

# theory/wall/wallb/excursion/L333_consumption_battery

[[theory/wall/wallb/excursion/_index|..]]

[[theory/wall/wallb/excursion/L333_consumption_battery/_proof|_proof]]: Proof of L333: the swap-semantics definition and the two
detectors, the exact algebra behind each verdict (loop identity,
W1 pole witnesses, fixed-point uniqueness, orientation transport
failure), the cleaning-shift residual computation with its
uniqueness and no-common-shift corollaries, the blindness of the
cylinder and the lattice floor, and what the finite legs certify.

[[theory/wall/wallb/excursion/L333_consumption_battery/evidence/_index|evidence/]]: Machine evidence for L333: both detectors as single function
objects shared with the planted controls, the cleaning-shift
linearization and residual grid-solves, the four CONSUMING legs
with exact swap witnesses (the swapped-slope diagonal comparison
executed), the break-at-22 ladder, the two BLIND legs, and the
cross-fed controls. 26 checks; ~2 s both modes; exit 0 = green.

***

**Significance.** The stratum's sign question -- which arguments
actually READ the sign of c, and which are blind to it -- is made an
operational, machine-decidable property of each instance. The four
sign-reads that organize the wall program (the anchor loop letter,
the entry germ, the ray fixed point, the orientation of the
positivity cap) all flip their conclusions under the swap, each with
an exact named witness; the two structures the blindness results
predicted carry no sign input are confirmed invariant. The
cleaning-shift table sharpens the point algebraically: each map's
odd branch is linearizable by exactly one shift, the four maps take
four different values, and no shift serves both branches -- the sign
datum cannot be normalized away. The guardrail keeps the reading
honest: consumption is about the read's load-bearingness per map,
not about transport between the maps, and the two one-sided cells
(P3's ride contrast, P4's cap) are precisely where transport fails.
The battery is a reusable instrument: any proposed replacement read
runs through the same two harnesses and controls before it earns
theory investment (the test-shape precedent is L154's). The candidate
stream that runs it is on record at two fronts: every carrier demand
of
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/one_object_reduction/_index|L526's
one-object reduction]] carries a sign-site clause (the range shift,
the horocyclic kick, the mixed-modulus involution, the gated inverse
branch), and
[[research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/_index|L337's
perpetuity-quasimorphism lead]] requires twin-oddness -- a conclusion
that flips under the twin swap -- so both leads' candidates run
these harnesses before they earn theory investment.

**Relation to the certificate-side sign fences.** The property this
battery decides per instance -- does a read's conclusion move under
the sign swap -- is the operational form of the property
[[theory/spine_potential/L143_negation_mirror_transfer/_index|L143 forces on
every valid descent certificate over its ingredient dialect: at
least one check moved by the mirror substitution mu, necessity
proved, location never]] (that dialect writes the additive datum b
where this stratum writes c). The battery is the instrument side of
that fence turned per-obligation: a candidate mu-breaking read runs
through the two harnesses and planted controls at finite window
before it earns theory investment, and the cleaning-shift table
closes the normalize-it-away escape -- no single affine shift
removes the datum mu swaps. The localization program that would
consume such runs is held at
[[research/spine_potential/negation_mirror_transfer_l143/doors/locate_the_break/_index|L143's
locate_the_break door]]. On the counting side, the invariance
harness realizes as a standalone instrument the semantic control of
[[research/models_computation/b_blindness_theorem_l48/doors/threshold_layer/_index|the
hidden-sign audit held at L48's threshold_layer door -- flip the
sign, require identical conclusion objects]] -- hardened here by the
flip harness and the cross-fed controls that catch a failing
detector. Instrument-to-program edges, a dependency in no direction:
nothing here consumes or moves those claims.

**Conventions.** Maps as fixed by the shared tools package:
full-extraction odd chains INTO 1 (loop edges included) for P1-P4,
the shortcut map T_c for N1; words in ORBIT order from the root
v_0, rho and bar_3 as in the statement (the W1/W3 display setting);
B_1^c is the loop-edges-included backward minimum-E object of the
stratum's walk pages. Exact integers and rationals throughout; no
floats.

**Scope.** Every verdict is claimed at exactly its printed finite
window. The battery consumes the statements of
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]] and
[[theory/wall/wallb/excursion/L324_post_break_floor_law/_index|L324]] (this
stratum) as test subjects, and cites L316, L317, L118, L125, L154,
L105 part (iv), and L146 in prose as the sources of the reads,
controls, precedent, and connective values -- their truth is tested
as stated, not consumed as a premise, and nothing here moves them.

**Area frame.** [[theory/wall/_index|The wall chapter's consumption test made
machine-decidable: an instance consumes the sign datum iff its
conclusion flips under the c-swap — the four organizing sign-reads all
consume with exact named witnesses, the predicted-blind structures are
confirmed blind, and the cleaning-shift table proves the sign datum
cannot be normalized away]].

**Standing.** Proved at the stated windows; author-recorded (tier 0). The
evidence suite is a fresh implementation of both harnesses, all six instances,
the planted cross-fed controls, and the cleaning-shift algebra. This card
describes an adversarial adjudication charged to refute the claim (verdict
quoted as NOT REFUTED); its two reviewer legs are retained under
[[theory/wall/wallb/excursion/L333_consumption_battery/evidence/verify/_index|evidence/verify/]]
as a harness without a report, grade or subject revision, so they confer no
tier. Two repairs from that adjudication are folded in honestly: (1) as
originally committed, P1's detector tested the loop identity before its BFS, so
the swapped-slope diagonal comparison was dead code — the statement's "under the
true read only" rested on the identity alone; the repaired detector runs the
diagonals at both reads, and the swapped slope fails at every r <= 8, both
signs, so the CONSUMING verdict survives the stronger detector unchanged. (2)
The transport-guardrail's break-at-22 constant was imported from L324's tables
without an in-corpus check; the evidence computes it in place (first
diagonal break exactly at r = 22, 43 < 44). Both repairs are re-derived in the
retained reviewer legs. The uniqueness legs are grid-solves of the exact
residuals computed from the maps themselves ((c - b(q - 2))/2 on the odd branch,
b/2 on the even branch), so the even-branch conclusion is carried by a check
that can fail, not by a restatement. The open face -- whether a
differently-shaped flip detector could reach a different verdict on some
instance -- is recorded at
[[research/wall/wallb/excursion/consumption_battery_l333/doors/flip_detector_shape/_index|doors/flip_detector_shape]].
On 2026-10-07 the statement's locator for the position-dependence
consequence was corrected from "L146's statement" to L146's
absorption-by-normalization prose, where it is recorded.

## Roadmap

- [x] Proved at the printed windows: the swap-semantics definition,
  the four CONSUMING verdicts with exact named witnesses, the two
  BLIND verdicts, the cleaning-shift table with its uniqueness and
  no-common-shift corollaries, and the transport-status guardrail.
- [x] An adversarial adjudication charged to refute the claim is
  described in Standing (verdict quoted as NOT REFUTED); both repairs
  (P1's dead-code detector strengthened, the break-at-22 constant
  computed in-corpus) are folded in and re-derived in the reviewer
  legs retained under evidence/verify/.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject revision, paths and verdict, graded by a separate
  grader, with the dependencies L314 and L324 reading tier at least
  1 at filing (both read tier 0 in the live ledger). The adjudication
  described in Standing has none; the retained legs are a harness,
  not a report.
- [x] Evidence green: 26 checks, both detectors as single function
  objects shared with the planted cross-fed controls.
- [ ]
  [[research/wall/wallb/excursion/consumption_battery_l333/doors/flip_detector_shape/_index|flip_detector_shape]]
  open: the confounder closure is scoped to this detector shape; a
  differently-shaped flip criterion re-opens the question.

**Next:**

1. Use the battery as designed: run any proposed replacement
   sign-read through the two harnesses and controls before it earns
   theory investment.
2. A future battery with a differently-shaped flip criterion
   (graded sensitivity, conclusion distance, non-c swaps) should
   run the same six instances plus its own planted controls before
   its verdicts are compared to these.

## Research

Approaches and exploratory work concerning L333 are collected in
[[research/wall/wallb/excursion/consumption_battery_l333/_index|its research collection]].
