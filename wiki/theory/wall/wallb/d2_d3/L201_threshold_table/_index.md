---
name: theory/wall/wallb/d2_d3/L201_threshold_table
desc: |
  L201 (door-3 anchor-family threshold table): every
  polynomial-in-log rate delta(x) = c/t(x)^p still contradicts MARF
  schedule-validity on the anchor (CLIMB) family alone, for every MARF
  on the kill-cone side E_C >= 0; the exact
  survival boundary of the anchor face is the correction scale
  Theta(1/x) — a necessary ceiling with an achievable witness, not a
  sufficient class. Map: T, q = 3.
tags: []
sources: []
id: L201
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions; general-q displays use T_q(x) = (qx+1)/2 for odd x,
  q odd >= 3, L_q = log2 q, and carry no general-q claim). MARF
  class over a template (K, m, U) as in L167:
  R(x) = alpha*log2 x + sum_{u in U} beta_u nu2(u(x)) +
  gamma_{x mod 2^m}, with U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}
  committed (general finite U over the block aggregates
  B1 = sum of beta_u over u = c(x+1), B0 = sum over u = cx, under
  the genericity proviso of L167's proof section "General finite U:
  genericity, correctly scoped"). SCHEDULE
  VALIDITY: delta is ANY function {n >= n0} -> (0, infinity) — no
  decay rate, no monotonicity, no shape or vanishing assumption;
  R is delta(.)-valid above n0 iff R(T^K(x)) - R(x) <= -delta(x)
  for every x >= n0. Scaling note (the named escape coordinate):
  R is lambda*delta(.)-valid iff lambda^{-1} R is delta(.)-valid,
  so the positive-schedule class is closed under the fixed-delta
  kill's normalization move, but a NON-CONSTANT shape cannot be
  normalized to delta = 1 — the schedule genuinely leaves the
  hypothesis class L167 killed. Log-scale convention:
  t(x) := floor(log2 x) = bit_length(x) - 1.
  ANCHOR (CLIMB) FAMILY: x_0 == -1 mod 2^t (t >= K + m + 6),
  parity word 1^K, exact endpoint identity
  2^K x_K = 3^K x_0 + c_K with c_K = 3^K - 2^K; realized window
  response EXACTLY Delta R = E_C + alpha*eps_C(x_0), where
  E_C := alpha*K(L3 - 1) - K*B1 (the climb limit expression),
  eps_C(x_0) := log2(1 + y_C), y_C := c_K/(3^K x_0) rational and
  Theta(2^{-t}); the increment vector is constant in (t, w) and
  Delta gamma = 0.
  THEOREM (i) — every polynomial-in-log rate contradicts. Let
  delta(x) = c/t(x)^p with c > 0 rational, p >= 0 integer (s1 is
  p = 1, s2 is p > 1, p = 0 the fixed reference). For every MARF
  whose climb limit expression satisfies E_C >= 0 (the kill-cone
  side; both alpha signs occur), the anchor family produces
  windows violating delta(.)-validity above every n0, by three
  exact cases: E_C > 0 — any member with |alpha|*2*y_C(x_0) < E_C
  violates (Delta R >= E_C - |alpha|*2y_C > 0 > -delta(x_0), by
  the adverse upper bound log2(1+y) < 2y), and all sufficiently
  deep members qualify since y_C = Theta(2^{-t}); E_C = 0 with
  alpha >= 0 — EVERY member violates (Delta R = alpha*eps_C >= 0
  > -delta); E_C = 0 with alpha < 0 — Delta R = -|alpha|*eps_C
  < 0, and depth t is a witness as soon as delta(x_0) >=
  |alpha|*2y_C(x_0), which holds at every
  t >= max(4p^2, 2*log2(8|alpha|/c), K + m + 6) via the two power
  bounds 2^{t/2} >= t^p (t >= 4p^2) and 2^{t/2} >= 8|alpha|/c,
  combined with y_C < 2^{1-t}. Witness depths are shallow: on the
  committed grid (K in {2, 4, 8, 12}, c in {1/100, 1/2, 1, 4,
  100}, p in {0, 1, 2, 3, 5}; 100 cells) every witness sits at
  t <= 33 (the maximum at c = 1/100, p = 5), each re-verified at
  t + 60 and at a member exceeding 2^180; every cell reads
  CONTRADICTS.
  THEOREM (ii) — the survival boundary of the anchor face is the
  correction scale. NECESSITY: any schedule the anchor family
  cannot refute at the cone boundary (E_C = 0, alpha < 0)
  satisfies delta(x) <= |alpha|*eps_C(x) < |alpha|*2*y_C(x) at
  every member, i.e. delta = O(1/x) = O(2^{-t}) pointwise along
  the family — so every c/t^p rate (all of s1 and s2) sits above
  the scale and dies. ACHIEVABILITY: the exhibit schedule
  delta_C(x) := |alpha|*y_C(x)/(1 + y_C(x)) (rational, positive,
  vanishing, Theta(1/x)) satisfies delta_C(x) < |alpha|*eps_C(x)
  at EVERY member (the adverse lower bound log2(1+y) > y/(1+y)),
  so the cone-boundary instance — canonically alpha = -1,
  B1 = -(L3 - 1), B0 = 0 — is delta_C(.)-consistent with the
  ENTIRE anchor family. The threshold is two-sided: a necessary
  ceiling with an achievable witness, NOT a sufficient class (a
  large enough Theta(1/x) constant re-crosses |alpha|*eps_C at
  every member). The schedule never touches R's response — the
  anchor response stays affine in the recession parameters; the
  schedule only moves the constraint's right-hand side, and (i)
  shows it never moves it enough at any polynomial-in-log rate.
  The full-system kill at every remaining rate, including the
  anchor-surviving ones, is L202.
status: proved
tier: 0
depends_on: []
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T22:44:17Z
---

# theory/wall/wallb/d2_d3/L201_threshold_table

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L201_threshold_table/_proof|_proof]]: Proof of the door-3 anchor-family threshold: the elementary
one-sided logarithm bounds, the exact anchor endpoint identity
and response formula, the three-case contradiction at every
c/t^p rate with explicit witness-depth arithmetic, and the
two-sided correction-scale boundary (necessity by the adverse
upper bound, achievability by the exhibit delta_C).

[[theory/wall/wallb/d2_d3/L201_threshold_table/evidence/_index|evidence/]]: Fresh machine evidence for L201 on the shared harness: enclosure
selftest, anchor family structure on the 432-entry G2 grid,
the cancellation identity at q in {3, 5, 9}, the 100-cell threshold grid (all
CONTRADICTS, witnesses <= 33, persistence at t + 60 and past
2^180), witness-depth arithmetic, the survival exhibit as an
exact identity, and a runtime cross-check against the canonical
evaluator in L167's landed evidence. Runtimes: --quick ~0.1 s;
full ~0.1 s. Exit 0 = green.

***

**Significance.** The quantitative half of the door-3 closure: the
vanishing-schedule door asked "below what decay does the climb family
stop contradicting?", and this row answers it exactly — the anchor
face's survival boundary is the correction scale Theta(1/x) =
Theta(2^{-t}), exponentially below every polynomial-in-log rate. Both
of the door's registered shapes (s1 = c/t, s2 = c/t^p with p > 1) sit
above the scale and die on the anchor family alone, with shallow
committed witnesses. The boundary exhibit delta_C is a threshold
witness, not a candidate: what survives the anchor face still dies
under the schedule-uniform kill
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]], which
closes the class at every pointwise-positive schedule through the
DESC and jump families.

**Conventions.** Map convention T (shortcut), q = 3 fixed; general-q
displays (L_q = log2 q) are mechanism notes at q in {3, 5, 9}, never
a general-q claim. Exact arithmetic only: integers and rationals;
"CONTRADICTS" means an explicit window violating schedule-validity,
certified by exact rational and integer-power arithmetic; verdict
words are spelled out and no inequality is displayed in decimals.
Sign decisions on limit expressions a + b*L3 route through a
certified enclosure ladder p/s < L3 < (p+1)/s re-proved from the
big-int computation of 3^s at every evidence run (strict since 3^s
is odd) — fail-loud, never guessed. Member-level inequalities in the
correction eps(x) = log2(1 + y) use the one-sided rational bounds
log2(1+y) < 2y and log2(1+y) > y/(1+y) (elementary; proved on
_proof.md), always taken on the adverse side of the decision being
certified.

**The four families.** The anchor family above is one of four exact
member families over the template (the recession directions of
L167's kill, re-derived fresh): CLIMB (the anchor; word 1^K, exact
endpoint identity, response E_C + alpha*eps_C with vanishing
correction), DESC (x_0 = 2^t(2w+1), word 0^K, response
E_D := -K*alpha - K*B0 EXACTLY with zero correction), JUMP_X1
(x_0 = 2^K y with y a CLIMB member: word 0^K, zero correction, the
potential-form coordinate jumps by nu2(y + 1) >= t while every other
coordinate stays constant in t), and JUMP_X (x_0 = 2^{K-1} z with
3z + 1 = 2^{t+1} v, v odd: word 0^{K-1} 1, the nu2(x) coordinate
jumps by t - (K - 1)). The cancellation identity
E_C + (L3 - 1)*E_D = -K*B1 - K*(L3 - 1)*B0 holds identically in
(alpha, B0, B1) — per-coordinate exact in the ring of linear
expressions over Q[L3], machine-verified also at q in {5, 9}. This
row consumes only the anchor family; the identity and the other
three families carry L202's kill and are stated here because the
threshold's "anchor face alone" scoping is meaningful only against
them.

**Budget and forcing (the scissors).** What the schedules would have
forced, budget-phrased over named profile inventories — no claim
about which profiles real orbits realize. Along any T-orbit staying
above n0, one T-step raises the log-scale by at most 1, so window
starts satisfy t(x_{jK}) <= t(x_0) + jK. For p <= 1 (all of s1) the
depletion budget sum_j delta(x_{jK}) >= sum_j c/(t_0 + jK) DIVERGES
along EVERY above-n0 orbit — s1-validity would have forced
R -> -infinity with no profile exceptions, fixed-delta-strength
forcing: s1 died at the bar carrying full forcing, so the weakening
never bought anything where it mattered. For p > 1 (s2) the budget
converges along every positive-log-drift profile (the profile the
anchor family itself realizes at maximal drift) — the forced
conclusion degrades to a finite total decrease: nothing forces
there; profiles with sub-polynomial scale growth keep an infinite
budget, and the quantifier ranges over growth profiles, not
proven-realized orbits (inventory fence explicit). At the
anchor-surviving scale Theta(1/x) the budget sum 2^{-t(x_{jK})} is
finite along every geometric-growth profile and infinite only on
maximally-lingering sub-geometric profiles: distinctness of orbit
values caps a level's visits at ~2^L/K windows, making the per-level
budget Theta(1/K), which sums to infinity over levels. The scissors:
rates slow enough to force (p <= 1) are killed by the same cone that
kills fixed delta; rates fast enough to survive the anchor face
force nothing on geometric-growth profiles — and L202 kills every
pointwise-positive rate regardless, so the blades close with no gap.
The program-ledger verdict line, verbatim: p <= 1 forces yet dies by
the same cone; anchor-surviving Theta(1/x) forces nothing.

**Fences.**

- The threshold is a statement about the ANCHOR FACE ALONE: theorem
  (ii)'s survival is survival of one family's constraints, not
  validity of any certificate — the full system kills the surviving
  scale (L202, through DESC exactness and jump
  schedule-blindness).
- Necessity in theorem (ii) is pointwise along the anchor family at
  the cone boundary; no uniform constant across members is claimed,
  and no claim is made for MARFs off the kill-cone side E_C >= 0
  (those die on other faces; L202 disposes of them uniformly).
- q = 3 is the committed statement; the mechanism (families,
  identities, witness arithmetic) is machine-checked at
  q in {3, 5, 9} with climb gain K(L3 - 1) generalizing to
  K(L_q - 1), and no general-q theorem is claimed.
- The budget analysis is phrased over named profile inventories
  (geometric-growth, positive-log-drift, maximally-lingering
  sub-geometric); which profiles real divergent orbits realize is
  an orbit-structure input no certificate in this program supplies.
  A fence-bounded not-found is a fence datum, not a non-existence
  datum.

**Scope.** The MARF class, the block aggregates B1/B0, and the
genericity proviso for general finite U are L167's (cited bare, as
is the fixed-template kill this row's schedules tried to escape).
The threshold consumes nothing in-cluster; it is consumed by
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]] (which
shares the family and identity infrastructure) and by
[[theory/wall/wallb/d2_d3/L203_s3_confrontation/_index|L203]] (whose
potential-indexed schedules subsume through L202). The door-2
growing-window stratum (L301, L246, L247, L248 in this lane) is
disjoint terrain: there the window LENGTH grows with the start;
here the window is fixed at K and only the schedule's right-hand
side moves.

**Area frame.** [[theory/wall/_index|The wall chapter's threshold discipline
run to both sides: the vanishing-schedule question gets an exact
boundary — every polynomial-in-log rate dies on the anchor family alone
while the surviving Theta(1/x) scale forces nothing — so the scissors
close with no gap and the sliver is walled where it stands]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes. Author-recorded (tier 0): this card describes a second
independent verification pass whose contract-complete report the
commissioning grader graded against the frozen statement at the pin of
2026-07-26, with the verdict `refutation-failed / contract met`. The
verifier was charged to refute the row, mapped every statement clause,
re-ran the frozen author evidence, and preserved structurally disjoint exact
arithmetic attacks at the mathematical sign-site: the `x+1` anchor read and
the endpoint correction `c_K = 3^K - 2^K`. The attacks found no substantive
failure. The only load-bearing external premise, L167's MARF template and
block genericity proviso, stood at tier 1 at verdict filing (L167 reads tier
0 in the live ledger since it was lowered on 2026-09-17). Neither that
report nor its grade is retained: the report commit and the claim pin are
not in this repository's history, and the verification home says so, so the
verdict and grade exist only in this paragraph, which is not a record. What
is retained under
[[theory/wall/wallb/d2_d3/L201_threshold_table/evidence/verify/_index|evidence/verify/]]
is custody only and asserts no tier and no refutation: the second pass's
keeper legs `l201_anchor_leg.py` and `exactlog2.py`, the first pass's
`leg_a_disjoint.py` (its report was graded void on a reporting-ceremony
omission), and the plain-file snapshot of the reviewed pages at the pin
under `evidence/assets/frozen_subject/`. On 2026-10-07 two steps of the
proof's witness-depth arithmetic were corrected (`_proof.md`, Theorem (i),
case E_C = 0, alpha < 0): "square both sides of 2^{t/(2p)} >= t" became
"raise both sides to the p-th power at p >= 1, p = 0 trivial", and
"t(x_0) = t at the canonical member" became "t(x_0) = t - 1 at the
canonical member 2^t - 1 (the evidence's `climb_member(t, 0)`), so the
comparison holds a fortiori"; the conclusion is unchanged. On
2026-10-07 the statement's locator "L167's Blocks note", which no L167
page carries, was corrected to L167's proof section "General finite U:
genericity, correctly scoped"; the mathematics is unchanged.

**Later-refutation trigger.** If L201 is later refuted, re-audit every other
pass by the same second verifier.  That batch verification supplied no
other surviving pass: L301, L246, and L249 were refuted as stated during the
same grade.

## Roadmap

- [x] The polynomial-in-log contradiction and the two-sided
  `Theta(1/x)` anchor-face boundary remain the proved content.
- [x] Second independent verification pass described in Standing: verdict
  `refutation-failed / contract met` at the frozen pin, graded by the
  commissioning grader; neither the report nor the grade is retained.
- [x] Verifier-owned keeper legs adopted under `evidence/verify/`; adoption
  is custody only and asserts no tier, and the graded report they came
  from is not retained.
- [x] Later-refutation re-audit trigger booked beside the described pass.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: the second
  verifier's report (subject pin, paths, verdict) with its grade by a
  separate grader, or a disposition record in the verification home
  carrying that verdict and grade, with L167 reading tier at least 1 at
  filing (it reads tier 0 in the live ledger). Until then the grade
  described in Standing is a card sentence, not a record.
- [ ] The corrected G2 endpoint note (largest grid member
  2^247 + 2^186 - 1) is stated in prose but ungated; a one-line max
  assertion in the G2 leg is a separately scoped decision:
  [[research/wall/wallb/d2_d3/threshold_table_l201/leads/g2_max_note_ungated/_index|g2_max_note_ungated]].

## Research

Approaches and exploratory work concerning L201 are collected in
[[research/wall/wallb/d2_d3/threshold_table_l201/_index|its research collection]].
