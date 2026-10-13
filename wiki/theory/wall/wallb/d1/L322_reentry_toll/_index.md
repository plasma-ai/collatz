---
name: theory/wall/wallb/d1/L322_reentry_toll
desc: |
  L322 (the re-entry toll and the second germ): no positive
  integral orbit eventually rides any periodic schedule of
  realized-corridor words (all 48 cores negative, non-integral);
  m consecutive tight re-entries pin x_0 mod 2^(mN+1), the floor
  deepening by more than 2^N per re-entry against under-1/8-bit
  payback (a >= 240x deficit); every germ(-1) instrument reads a
  corridor entry as the shallowest odd arrival -- the pricing
  datum is v_2(x + 7). Proved; map: T, q = 3 only.
tags: []
sources: []
id: L322
statement: |
  q = 3 throughout; no general-q claim. Conventions of L295/L296/
  L298/L307 bind unchanged: T is the 2-branch map T(x) = (3x+1)/2
  for odd x, x/2 for even x (the shared tools package fixes the
  definitions); SEGMENT, FUNDED, RAMP-TIGHT cell (odd O,
  N = (3O+3)/2), W*(O) = 0 1 (011)^((O-1)/2), and the affine action
  x_b = (3^k x_0 + c_u)/2^b of a parity word u are as in L307's
  statement; u(O) = 0 || W*(O) is the N-step TIGHT MAP WORD;
  "realize" is the eventual-regime sense (inside FR2's exception
  horizon nothing here applies). The REALIZED CORRIDOR is L307's
  surviving set within L298's N <= 45 census fence, as MAP WORDS:
  the six tight words u(O) at odd O = 19..29 plus the 13/14/15
  admissible census words (prefixed 0) at (24, 38), (26, 41),
  (28, 44) -- 48 words, every cell supercritical (3^O > 2^N). The
  CORE of a word u is the 2-adic realizer of u^inf,
  c_u / (2^|u| - 3^ones(u)) (L261's Theorem B; L260's T1 rigidity:
  an integral orbit eventually reading u^inf has its tail point
  EQUAL to the core). THE RE-ENTRY TOLL AND THE SECOND GERM, four
  acts plus a registration.
  TL0 (CLOSED FORM FOR THE TIGHT CONSTANT): the tight map word
  u(O) has affine constant c_u = 28 * 3^O - 10 * 2^N, every odd O.
  The identity is the anchor pair (-28, -10): -28's N-step image
  under u(O) is -10 (two halvings to -7, then (011)-blocks along
  the minus cycle returning to -7, one odd step to -10), so
  c_u = 2^N (-10) - 3^O (-28). Reproduces L307's BR-K constant
  c_u(17, 27) = 2273747284.
  TL1 (THE PERIODIC-SCHEDULE KILL): no positive integral T-orbit
  eventually reads U^inf for ANY nonempty finite concatenation U
  of realized-corridor map words. Proof shape: an eventual-U^inf
  orbit eventually reads some ROTATION U' of U; rotations preserve
  the letter totals (O_U, N_U), every factor cell is supercritical
  so 3^(O_U) > 2^(N_U) (product of the per-cell compares), and
  c_(U') > 0, so the core of U' is NEGATIVE -- but T1 rigidity
  makes the tail point equal that core, impossible for a positive
  orbit. Corridor residency is inherently INTERMITTENT: no
  periodic corridor schedule sustains. Machine data: all 48
  realized words' cores are negative AND non-integral (the (19,
  30) core has reduced denominator 88519643 = 3^19 - 2^30; the
  (28, 44) words carry six distinct reduced denominators, min
  20403885755 = (3^28 - 2^44)/259); composite spot-checks (tight x
  tight, tight x census, triple) supercritical with negative
  cores; POSITIVE control: the killed subcritical (17, 27) word's
  core lies in (447, 448) -- the sign really is criticality.
  TL2 (THE CONSECUTIVE RE-ENTRY TOLL): fix a supercritical tight
  cell (O, N), odd O >= 19, with core -a/b in lowest terms (a, b >
  0, b odd). If a positive integral orbit realizes m >= 1
  CONSECUTIVE tight-(O, N) segments from x_0 -- forced letters
  (u(O))^m || 0 by L298's WD1 at each entry -- then prefix
  rigidity pins x_0 == -a b^(-1) mod 2^(mN+1), hence x_0 >= r_m
  where b r_m + a == k 2^(mN+1) with k >= 1, so r_m >=
  (2^(mN+1) - a)/b. The floor deepens by a factor GREATER THAN
  2^N per re-entry: (2^((m+1)N+1) - a) > 2^N (2^(mN+1) - a) is
  the identity a (2^N - 1) > 0 -- while TL3 caps the segment's
  payback below one bit. Budget form: m consecutive segments from
  x_0 force mN + 1 <= log2(b x_0 + a). Consistency at m = 1:
  r_1 = 2^(N+1) - 28, L307's BR0 entry price, at every tight O in
  19..29. Worked (19, 30) instance: a = 21805902836,
  b = 88519643, gcd(a, b) = 1; r_1 = 2^31 - 28 = 2147483620,
  r_2 = 1352969444040638436 (whose 61 letters equal
  (0||W*(19))^2 || 0 letter for letter, both entry points in
  -28 mod 2^31), r_3 ~ 2^91, r_4 ~ 2^121 (exact integers pinned
  in evidence). Pointwise no-self-funding at the rungs:
  b A^m(r_m) < 2^((m+1)N+1) - a at m = 1..3 -- the m-block's end
  value sits below the (m+1)-block's entry floor.
  TL3 (PRICE-VS-GROWTH, DATA): on a tight entry, 0 < 2^N x_N -
  3^O x_0 = c_u <= 28 * 3^O, so the growth factor is bracketed
  1 < 2^N x_N / (3^O x_0) <= 1 + 28/(2^(N+1) - 28), relative
  excess below 2^-25 at the realized floor (28 * 2^25 < 2^31 -
  28). The per-segment log-gain O log2(3) - N is below ONE bit at
  every realized tight cell (3^O < 2^(N+1), odd O = 19..29) and
  at the floor cell lies in (1/9, 1/8) bits -- integer
  certificates 3^171 > 2^271 (gain > 1/9) and 3^152 < 2^241
  (gain < 1/8). Ledger: one re-entry at the floor deepens the
  toll by 30 bits and pays back less than 1/8 bit -- a >= 240x
  toll-vs-payback deficit (30 * 8 = 240).
  SG (THE SECOND GERM -- instrument blindness): (a) SHIFT
  EXCLUSION: for every x, min(v_2(x+1), v_2(x+7)) <= v_2(6) = 1
  ((x+7) - (x+1) = 6; both reads >= 2 would force 4 | 6). (b)
  TIGHT ENTRIES ARE GERM(-1)-INVISIBLE: x_0 == -28 mod 2^(N+1)
  gives the offset-2 odd core x_2 = x_0/4 == -7 mod 2^(N-1), so
  v_2(x_2 + 7) >= N - 1 >= 29 while v_2(x_2 + 1) = 1 EXACTLY and
  v = 0 at the two even offsets: in germ(-1) coordinates a
  corridor entry reads (0, 0, 1, ...) -- the SHALLOWEST possible
  odd arrival, indistinguishable in those coordinates from
  generic points. The corridor-pricing datum is v_2(x + 7), the
  minus cycle's odd core seen as a shift read; it is SIGN-VARIANT
  under L260's T2 transport (+7 on the 3n+1 side transports to -7
  on the 3n-1 side): reading the corridor IS reading the sign of
  the affine constant at the instrument's shift set. (c) Census
  (non-tight) entries anchor at their own per-word RATIONAL
  cores: lift == core residue mod 2^(N+1) for all 48 realized
  words -- the tight ladder is the O-uniform spine and the only
  integer-adjacent anchor.
  SURVIVING RESIDUAL (named, not a gap): APERIODIC WITHIN-FENCE
  MIXING. TL1 kills every periodic schedule and TL2 tolls
  consecutive same-cell residency; an orbit mixing corridor words
  aperiodically with connector segments is capped by neither --
  that regime is L260's entropy bulk, and the two claims pinch
  the same object from opposite sides.
  S5 REGISTRATION (data, not theory): the shape s5 = R_A1 +
  beta_7 D3_7, with D3_7(x) = max_k (3 v_2(T^k(x) + 7) - 2k) the
  order atom over the second germ, is REGISTERED at this claim;
  its admission-bar verdict is not decided here (it is L323's).
  Every D3_7 computation is HORIZON-CAPPED at 700 -- finiteness
  of the uncapped max is NOT claimed. Data legs: the recursion
  identity D3_7(x) = max(3 v_2(x+7), D3_7(Tx) - 2); on the anchor
  family x_0 = 2^t (2w+1) - 1, t >= 3, every climb point x_j (j <= t/2)
  reads v_2(x_j + 7) = 1 exactly (x_j == -1 mod 2^(t-j) with
  t - j >= 2, so the exclusion pins the +7 read; grid to members
  ~ 2^241), giving the window response formula D3_7(x_0) =
  max(3, D3_7(x_K) - 2K) -- response identically 0 on the grid;
  the even-approach family reads D3_7(x_0) = max(0, D3_7(x_K) -
  2K); on the jump family (K-1 evens + one odd pre-image z) the
  identity is D3_7(x_0) = max(0, 3 v_2(z+7) - 2(K-1), D3_7(x_K) -
  2K) and z's +7 read is UNPINNED -- observed spectrum {2} on the
  grid: the second germ can surface at jump pre-images.
  NOT CLAIMED (load-bearing): (1) every floor here is a
  NECESSARY-CONDITION cylinder floor -- coast conditions at
  interior junctions are NOT imposed, the pinned letters are a
  superset condition, which is what makes every floor sound; no
  existence claim at any cell (L295's fence). (2) TL0 is
  O-uniform over ALL odd O; TL1/TL2 quantify over the REALIZED
  set, which inherits L298's N <= 45 census fence on its
  non-tight branch. (3) TL2 caps CONSECUTIVE SAME-WORD residency
  only; periodic MIXED schedules die via TL1's composite form;
  APERIODIC mixing is not capped -- the named residual. (4)
  interleaved connector dynamics carry no toll from this claim.
  (5) D3_7's uncapped finiteness is NOT claimed (horizon 700,
  stated loud). (6) "Eventually" inherits FR2's exception
  horizon; q = 3 committed domain [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L307
  - L298
  - L260
  - L261
created: 2026-07-24T03:05:00Z
updated: 2026-10-07T20:39:03Z
---

# theory/wall/wallb/d1/L322_reentry_toll

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L322_reentry_toll/_proof|_proof]]: Proof of L322 (the re-entry toll and the second germ): TL0 by
the anchor pair (-28 maps to -10 along the tight word); TL1 by
word rotations + core rigidity (rotations preserve totals, keep
the constant positive, so every composite core is negative);
TL2 by prefix rigidity at the periodic word plus the floor
identity; TL3 by the exact affine bracket and integer power
certificates; SG by the difference-6 exclusion and the forced
-7 congruence at offset 2.

[[theory/wall/wallb/d1/L322_reentry_toll/evidence/_index|evidence/]]: Machine evidence for L322: the closed form c_u = 28*3^O -
10*2^N with the exact anchor image, the 48-word corridor with
every core negative and non-integral (denominators pinned),
the (19, 30) toll ladder m = 1..4 with exact
rungs and the pointwise no-self-funding compares, the 61-letter
double-entry verification, the bit-ledger certificates, the
second-germ reads and exclusion scan, and the horizon-700 D3_7
data legs. Exact arithmetic everywhere. Quick ~0.15 s, full
~0.2 s, exit 0 = green.

***

**Significance.** The endgame question of the M = 2 corridor: a
divergent orbit that uses the corridor must PAY for it -- can it
afford to? This claim makes the price exact and names the datum that
pays it. TL1 closes the periodic road completely: every concatenation
of realized corridor words has a negative core (each single word's core
is moreover non-integral), so no positive integral orbit rides any
periodic corridor schedule -- corridor residency is inherently
intermittent.
TL2 prices the intermittency: consecutive re-entries at the same
tight cell pin the start point ever deeper 2-adically, the floor
multiplying by more than 2^N per re-entry while TL3 caps the
per-segment payback below one bit at every realized tight cell
(below 1/8 bit at the floor cell -- a >= 240x deficit): the corridor
cannot self-fund its own re-entry ladder. SG turns the ledger into an
instrument statement: the datum that reads corridor entries is
v_2(x + 7) -- the second germ, the minus cycle's own odd core --
and the shift exclusion makes every committed germ(-1) instrument
see a corridor entry as the shallowest possible odd arrival. Reading
the corridor is reading the sign of the affine constant
([[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]]'s anchor
made into a measurement); a germ(-1) lane is structurally blind to
it. What survives all four acts is exactly one regime -- aperiodic
within-fence mixing -- and that is
[[research/wall/wallb/d1/schedule_rigidity_l260/doors/aperiodic_bulk/_index|L260's
entropy bulk]]: the two claims pinch the same object from opposite
sides.

**Conventions.** T-steps throughout; segment, funded, ramp-tight,
W*(O), and the affine action as in
[[theory/wall/wallb/d1/L298_floor_word/_index|L298]] and
[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]] (whose WD1
forced word, BR0 cylinder floor, and BR-C surviving set this claim
consumes); the core/realizer machinery (Theorem B display, prefix
rigidity) is [[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]'s and the
rigidity + sign transport (T1/T2) are
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]'s -- consumed as
committed inputs, never re-derived here. FR1(b)/
FR2 are L295's, RC1/RC2 are L296's. The census enumerator in this
claim's evidence is its own re-derivation, checked against L298's
committed counts; the jump-family constructor is likewise inlined as
a re-derivation. Every verdict is an exact integer or rational
comparison; decimals are display only.

**Scope.** q = 3, the door-1 committed domain. All floors are
cylinder floors (necessary-condition prices over a superset of
realizers -- L307's BR0 scoping); nothing here asserts that any cell
is realized. TL1/TL2 quantify over the realized corridor, whose
non-tight branch is fenced at N <= 45 by L298's census; TL0 alone is
O-uniform and unfenced. TL2 caps consecutive same-cell residency;
TL1's composite form covers periodic mixed schedules; aperiodic
mixing is the claim's named residual, and interleaved connector
dynamics carry no toll from this claim (see the door for the one
open consumption question routed here). The s5 shape is registered
with its data legs horizon-capped at 700 -- the admission-bar
verdict on s5 belongs to L323 (bare id), not to this claim.

**Area frame.** [[theory/wall/_index|The wall chapter's toll discipline at the
corridor endgame: periodic corridor residency is killed outright,
intermittent residency cannot self-fund its own re-entry ladder, and the
datum that would pay the toll — the second germ v_2(x + 7) — is
sign-variant under transport, leaving every committed germ(-1)
instrument structurally blind to it]].

**Standing.** Proved (see [_proof.md](_proof.md)); every load-bearing
numeric -- the closed form and its (17, 27) instance, the 48-word
census, the denominator table, the toll rungs r_1..r_4 as exact
integers, the no-self-funding compares, the bit-ledger certificates,
the second-germ reads, and the D3_7 identities -- is exercised by
this claim's evidence in exact arithmetic. Two precision points are
part of the committed surface, both instructive. First, the
greater-than-2^N deepening of the toll floor is an ALGEBRAIC
IDENTITY (a (2^N - 1) > 0), so it is derived in the proof text and
deliberately NOT a machine check -- the machine checks the
falsifiable pointwise form instead (the m-block's end value vs the
(m+1)-block's entry floor), which genuinely could fail and does not.
Second, the jump-family leg originally conjectured the odd
pre-image's +7 read to be pinned at 1; the machine REFUTED that on
first contact, and the honest form -- the full recursion identity
with the read spectrum {2} reported as data -- is itself the
registration's sharpest datum: the second germ surfaces exactly
where the germ(-1) coordinates jump. Author-recorded (tier 0): this
card describes an independent adversarial adjudication charged to
refute the claim that returned NOT REFUTED, with two handoff concerns
confirmed as fidelity defects (the depends_on omission of L260/L261;
a door desc caveat) and folded into the page afterwards; the
reviewer's legs A/B are retained runnable under
[[theory/wall/wallb/d1/L322_reentry_toll/evidence/verify/_index|evidence/verify/]]
as reviewer legs. No report of that adjudication (subject paths and
date, scope, verdict, independence section) and no grade by a
separate grader is retained, and the page was repaired after the
described pass, so the description confers no tier. The consumed
premises L307, L298, L260 and L261 all read tier 0 in the live
ledger (L261 read tier 2 on its own assertion until its lowering on
2026-09-17). On 2026-10-07 the statement's anchor-family clause was
corrected from every climb point x_j (j <= t/2) to the same at t >= 3,
with the matching hypothesis in the proof's S5 data legs: j <= t/2
gives t - j >= 2 only from t = 3, and the +7 pin fails at t = 0, 1, 2
(at t = 2, w = 0: x_1 = T(3) = 5 reads v_2(5 + 7) = 2); the clause is
weakened, and the evidence grid (t >= 31) is unaffected.

## Roadmap

- [x] Proved; the adversarial adjudication described in Standing returned
  NOT REFUTED with the reviewer's legs A/B retained under
  `evidence/verify/`; no report or grade is retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review naming its subject
  paths, date and verdict, graded by a separate grader, with the
  dependencies L307, L298, L260 and L261 reading tier at least 1 at
  filing (all four read tier 0 in the live ledger). The adjudication
  described in Standing left only its legs there.
- [x] Delivered: TL0's closed form c_u = 28 * 3^O - 10 * 2^N; TL1's
  periodic-schedule kill (all 48 realized-corridor cores negative and
  non-integral); TL2's consecutive re-entry toll (floor deepening by
  more than 2^N per re-entry); TL3's payback bracket (below 1/8 bit at
  the floor -- a >= 240x deficit); SG's instrument blindness (the
  corridor-pricing datum is v_2(x + 7), sign-variant under transport).
- [x] Evidence green: exact arithmetic everywhere -- toll rungs
  m = 1..4 pinned, the 61-letter double-entry verification, the
  horizon-700 D3_7 data legs.
- [ ]
  [[research/wall/wallb/d1/reentry_toll_l322/doors/build_heads_p6/_index|build_heads_p6]]
  -- the second-germ consumption read: type the v_2(x + 7) corridor pricing
  CONSUMING or BLIND (a typing/funding verdict, not a mathematical result).
- [ ] Named residual (statement-level scope, not a door): aperiodic
  within-fence mixing -- capped by neither TL1 nor TL2; the s5
  admission-bar verdict belongs to L323, with D3_7's uncapped
  finiteness unclaimed.

**Next:**

1. Run the extended consumption battery for P6: CONSUMING lets
   s5-style corridor pricing feed the corridor-composition road as a
   typed instrument; BLIND is an alarm that must propagate before more
   theory is spent on the s5 lane.
2. Pinch the aperiodic-mixing residual jointly with L260's entropy
   bulk -- the two claims squeeze the same object from opposite sides.

## Research

Approaches and exploratory work concerning L322 are collected in
[[research/wall/wallb/d1/reentry_toll_l322/_index|its research collection]].
