---
name: theory/wall/wallb/d4_d5/L205_terras_instrument
desc: |
  L205 (Terras certificate family): the door-4 measure instrument --
  per-window-K decrease certificates R = log2, valid above
  n0_3(K) = 2^(2K+6) off heavy-word classes at exact budget
  eps_3(K) -> 0; forcing theorem with exact exceptional-block
  frequency floor; two-leg verdict: the measure half fails at
  q in {5, 9} (budget explosion + uniform descend-by-k cap), the
  construction transports verbatim to 3x-1 (sigma-blind proven) --
  an instrument, never the wall. Proved; map: shortcut T_{q,c}.
tags: []
sources: []
id: L205
statement: |
  Map convention: the shortcut map T_{q,c}(n) = n/2 for n even,
  (q n + c)/2 for n odd, with q odd and c = +-1; the committed
  instance is (q, c) = (3, +1), the twin is (3, -1); L_q = log2 q.
  A length-K parity word w has odd-letter count o(w) and window
  affine data (o, c_w) with T^K(x) 2^K = q^o x + c_w on the word's
  residue class mod 2^K; sign(c_w) = c. (i) CERTIFICATE FAMILY
  (exact, per window K; committed K = 1..12 at (3, +1)). Put
  o*_3(K) = max{o <= K : 3^o < 2^K} (pure integer compares);
  delta_3(K) = (K - o*_3(K) L_3)/2 > 0, sign certified by the
  integer witness 3^(o*) < 2^K; n0_3(K) = 2^(2K+6) (no admitted
  class needs a raise); heavy words H_3(K) = {w : o(w) > o*_3(K)};
  exceptional set E_3(K) = the union of the H-classes mod 2^K;
  budget eps_3(K) = 2^-K sum_{j > o*_3(K)} C(K, j) exactly --
  eps_3(12) = 794/4096 = 397/2048,
  eps_3(64) = 302210786238405829/2^64 (~0.0164 display) -- and
  eps_3(K) -> 0 non-monotonically (eps_3(2) = 1/4 < eps_3(3) =
  1/2). Validity: for all x >= n0_3(K) with word_K(x) not in
  H_3(K), log2 T^K(x) - log2 x <= -delta_3(K); each class is
  decided by the ONE squared big-integer inequality
  (3^o x + c_w)^2 <= 2^K 3^(o*) x^2 at its binding member -- at
  c = +1 the ratio decreases in x so the first member >= n0
  covers the class tail; at the twin the ratio increases toward
  the limit 3^(2o) < 2^K 3^(o*), which covers the class. (ii) BAR
  EXHIBIT (escape coordinate: everywhere-above-n0 validity). The
  anchor family x_0 = 2^t (2w + 1) - 1 carries word 1^K for every
  t > K and o = K > o*_3(K): it lies wholly in E_3(K), at exact
  budget share 2^-K of eps_3(K) -- the CLIMB-realization
  hypothesis fails INSIDE the validity relaxation, and (C1) for
  this candidate, K(L_3 - 1) <= -delta_3(K), is refuted by exact
  signs. Both jump words 0^K and 0^(K-1)1 are ADMITTED for K >= 2
  with genuine exact decrease (o*_3(1) = 0, so the exhibit is
  stated for K >= 2). (iii) FORCING THEOREM (per K, constants
  exact; s_K = 2^-(2K+4) the finite-x slack). Along any T-orbit
  read in K-blocks, either some block start is < n0_3(K), or for
  every N: log2 x_NK - log2 x_0 <= -delta_3(K) G_N +
  (K(L_3 - 1) + s_K) B_N, with G_N + B_N = N counting
  admitted/exceptional block starts. Consequence: every orbit
  attains a value below n0_3(K) or carries exceptional-block
  frequency liminf B_N/N >= p*_3(K) =
  delta_3(K)/(K(L_3 - 1) + s_K + delta_3(K)); p*_3(8) lies in
  [615915520/77288201481, 615956480/77288111369] (~0.00797
  display). The K -> infinity reading -- divergent orbits have
  upper odd-step density >= 1/L_3 -- is classical (Terras era), no
  novelty claimed; the union over K of certificate complements
  re-derives Terras's density-1 finite-stopping-time statement
  constructively (density >= 1 - eps_3(K) of x satisfy
  T^K(x) < x). (iv) VERDICT STRUCTURE (two legs, both kill-only).
  K1 leg (family axis) PASSES -- the measure half provably fails
  at q in {5, 9}, two exact sub-legs. (1) Budget explosion: the
  admitted threshold o*_q(K)/K < 1/L_q < 1/2 sits below the
  binomial mean, so eps_q(K) -> 1; exact values eps_5(12) =
  1255/2048, eps_5(48) = 118759443140415/140737488355328 (~0.844
  display), eps_9(12) = 3797/4096. (2) THEOREM (uniform
  descend-by-k cap): descent of n within j steps at (q, +1)
  requires q^(o_j) < 2^j (c_w >= 0), parity prefixes are exactly
  uniform mod 2^j, and at q = 5 the witness 5^13 > 2^30 converts
  descent to the integer-walk event 30 o_j - 13 j <= -1 (iid
  steps +17/-13); u = 983/1000 satisfies (u^17 + u^-13)/2 <= 1 as
  a cleared-denominator big-integer inequality, so u^(W_j) is a
  nonnegative supermartingale and optional stopping from
  W_1 = +17 caps the odd dippers: for EVERY k the descend-by-k
  set has exact density D_k <= (1 + (983/1000)^18)/2 < 87/100,
  uniformly in k. Same scheme at q = 9 (9^12 > 2^38, steps
  +13/-6, u = 459/500, cap (1 + u^14)/2 < 2/3). Cross-check
  against the exact descent DP: D_12 = 193/256 and
  D_24 = 6601963/8388608 at q = 5, versus D_12 = 1935/2048 at
  q = 3. Kill force: a q in {5, 9} certificate schedule with
  eps_K -> 0 whose decrease implies below-start descent on the
  valid set would force D_K >= 1 - eps_K -> 1: contradiction.
  CONTROL: at q = 3 (either sign) NO admissible u exists
  (exhaustive exact grid plus u + u^-2 > 2 on (0, 1)); the
  discriminator is sign(L_q - 2) = sign(q - 4) -- a MULTIPLIER
  port, never a sign port. SIGMA leg (wall axis): the
  construction transports VERBATIM to (3, -1) -- H is o-defined
  hence identical (machine-asserted), budgets sign-identical,
  twin validity by the limit decision, the descend walk reads
  only the multiplier, the forcing telescoping is
  sign-independent -- and it exhibits NO sigma-variant reader:
  SIGMA-BLIND, PROVEN. Sign content: NONE in word-defined
  budgets. DISPOSITION: live as the door's measure instrument
  and bar exhibit only; sigma-blindness disqualifies it as the
  sign-consuming wall object, and family discrimination enters
  only through the sign-blind drift port, so a sign-consuming
  measure statement must put sign-variant content into the
  exceptional-set STRUCTURE. The infinite-time never-descend
  refinement at q in {5, 9} is NOT claimed (named open door)
  [map: shortcut T_{q,c}; committed instance (3, +1)]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T03:00:00Z
updated: 2026-10-07T20:09:01Z
---

# theory/wall/wallb/d4_d5/L205_terras_instrument

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L205_terras_instrument/_proof|_proof]]: Proof of L205: the per-class validity equivalence via one squared
big-integer inequality with monotone binding members both signs,
the exact budget combinatorics, the forcing theorem by per-block
telescoping with exact constants, the uniform descend-by-k caps at
q in {5, 9} by integer-walk supermartingales with optional
stopping, the q = 3 control, and the verbatim twin transport.

[[theory/wall/wallb/d4_d5/L205_terras_instrument/evidence/_index|evidence/]]: Machine evidence for L205: per-class certificates rebuilt at
K <= 12 with no threshold raise, twin word-set identity, exact
budget tables to K = 64 with all pinned values, the bar exhibit
at members ~2^186, forcing constants and the telescoped endpoint
inequality, both supermartingale caps in integer form, the exact
descent DP, and the q = 3 control grid.

***

**Significance.** The constructive half of the measure-relaxed
decrease program (door 4 of the wallb build): where
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]] prices what an
exceptional set must contain to escape the kill of record, this row
exhibits the escape actually purchased -- a family of decrease
certificates for R = log2, one per window length K, valid everywhere
above an explicit threshold off an explicit positive-budget
exceptional set, with the budget eps_3(K) tending to 0. It is the
realization of L204's positive-budget frontier at its upper endpoint,
and the door's standing measure instrument: the forcing theorem turns
each certificate into an exact dichotomy -- every orbit either attains
an explicitly small value or spends an exact positive frequency of its
blocks in the exceptional classes. The same construction run at
q in {5, 9} fails provably, in both possible ways at once, which is
what gives the family its calibration force: the instrument reads the
multiplier and nothing else.

**Conventions.** Parity words, window affine data (o, c_w), and the
word<->class bijection (length-K words biject with residue classes mod
2^K) are the shared word calculus of this lane; the evidence here
re-derives and verifies what it consumes. The heavy-word cut is by
odd-letter count alone: H_3(K) = {w : o(w) > o*_3(K)}. Certificates
are per-class exact records in this row's own format (word, (o, c_w),
verdict, and the two integer inequality sides at the binding member),
and the verdicts are decided by this row's own squared-inequality
test; the canonical certificate checker of the L167 subtree is only
ever a cross-check on overlapping orbit windows, never the per-class
verdict engine. No display decimal participates in any arithmetic; decimals
appear only in annotations marked "display". The killer families named
in the bar exhibit are those of L167 (bare id), re-derived in this
row's evidence at the family level; L204 is the ledger context for
what their containment costs, cited in prose only.

**Scope and what is NOT claimed.** The certificate family is an instrument, not
a completion candidate: the SIGMA leg proves the whole construction -- word
sets, budgets, validity decisions, walk minorant, forcing telescoping --
transports verbatim to the twin, so it carries no consumable sign content and
cannot be the wall object of a sign-consuming completion. The K -> infinity
orbit reading (divergent orbits have upper odd-step density >= 1/L_3) is
classical and carries no family content by itself
([[../library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|the
stochastic-models shelf's held Terras primary text carries the density-1
finite-stopping-time statement that clause (iii) re-derives constructively]] —
attribution only; nothing is consumed from the paper); the committed novelty is
the per-K exact form. The forcing statement holds verbatim at q = 5 with L_5
constants -- the orbit-level corollary discriminates nothing; discrimination
lives entirely in the measure half. And the K1 kill's uniform cap is a FINITE-k
statement: the infinite-time form -- positive lower density for the set of n
whose q = 5 orbit never goes below n -- does not follow, because an increasing
union of residue-class sets with densities bounded by c < 1 need not keep upper
density <= c; only density-1 limits transfer for free, which is exactly why the
q = 3 Terras re-derivation in clause (iii) stands while the q = 5 infinite-form
refinement stays open. That refinement is the
[[research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend/_index|infinite_never_descend]]
door; the uniform finite-k cap carries the full kill force without it.

**The one port.** Family discrimination enters this row through a
single arithmetic fact: sign(L_q - 2) = sign(q - 4). The
supermartingale certificate exists exactly on the positive-drift side
(q > 4), the budget explosion happens exactly when the admitted
threshold 1/L_q drops below the binomial mean, and both read the
multiplier only. This is the same port as the drift fuel of
[[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302]]'s mechanism
classification and the "3 < 2^2 < 5" margin of the divergence bench
(L174/L180 terrain) -- three independent measure-type instruments, one
port, and it is a multiplier port, not a sign port. The door
conclusion this row feeds: a measure statement that consumes the sign
must put sign-variant content into the exceptional-set structure
itself -- word-defined exceptional sets provably cannot carry it.
That demanded shape now stands realized in the kernel strata lane
(L548, tier 0 in the live ledger; as of 2026-09-18 it read tier 1):
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's
NPT/BTF floors are sign-blind after an absolute-value carry repair,
with every sign-variant fact in the exceptional-set structure -- the
realized-cycle exception inventory, {1} on the plus map against
(1), (5, 7), (17, 25, 37, 55, 41, 61, 91) on the minus map in its
bounded census]] -- an exception set indexed by realized cycles, not
by words, so the sign sits exactly where this row's disposition
routes it. The census stratum states the same routing law one
instrument over:
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273's blindness
corollary -- uncoupled reads of the anchored censuses transport to
the mirror map with equal soundness, so sign-variance must live in
coupled or integer-grade reads]].

**How to verify.** [_proof.md](_proof.md) carries the validity
equivalence, the budget combinatorics, the forcing telescoping, both
supermartingale caps in cleared-denominator integer form, and the
control. `evidence/main.py` rebuilds every per-class certificate at
K = 1..12 from scratch (no admitted class needs a raise of n0),
recomputes the budget tables to K = 64 with the pinned exact values,
asserts the twin word-set identity and limit decision, replays the bar
exhibit at members ~2^186, checks the forcing constants (the p*_3(8)
display bracket certified against rational enclosures of log2 3
obtained by integer power comparison) and the telescoped endpoint
inequality on an explicit orbit segment, and runs the whole K1 leg --
budget explosion values, both supermartingale certificates, the
descent DP cross-checks, and the q = 3 control grid -- in exact
integer and Fraction arithmetic; exit 0 = green.

**Area frame.** [[theory/wall/_index|The wall chapter's instrument honesty:
the strongest constructive decrease machinery in the door-4 program is
proved sigma-blind — the same certificates that work at q = 3 die
twice at q in {5, 9} and transport untouched to the twin — so the
measure relaxation's escape budget is realized exactly while the wall
object is routed away, into exceptional-set structure]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. Machine evidence green in quick and full modes,
exact arithmetic throughout. The claim descends from a row of the
prior corpus that survived two independent adversarial audits, both
charged to refute it and both failing: a fresh-context door-program
verification (independent full enumeration of the K = 2
certificate, two hundred literal member checks per class, and the
budget arithmetic recomputed), and a second independent
re-verification (the K = 6 and K = 10 certificates rebuilt
from scratch, certificate records audited row by row, and both
supermartingale inequalities verified in cleared-denominator integer
form; nothing found). The precise finite-k phrasing of the K1 cap --
with the infinite-time strengthening explicitly withdrawn to a named
open door rather than asserted -- predates both audits and is part of
the audited surface. The two-leg verdict structure (K1 family leg and
SIGMA wall leg, run together, both kill-only) is stated as content in
the statement's verdict clause; it is the door's standing discipline,
and this row is the door's proof that the discipline bites in both
directions at once: the same construction that works at q = 3 dies
twice at q in {5, 9} and transports untouched to the twin. On
2026-10-07 two forcing-theorem steps of the proof were corrected:
the telescoping from "exactly the committed inequality" (read off
the squared product) to the committed inequality as the sum of the
per-block log bounds, the squared product giving the weaker slack-1
form the evidence replays; and the dichotomy's hypothesis from
limsup B_N/N < p*_3(K) to liminf B_N/N < p*_3(K), argued along a
subsequence, which the stated liminf conclusion needs. The
statement is unchanged.

**L204 citation boundary.**
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]] is refuted as
stated at one locus: clause (i)'s compound K = 1 EVEN3X1 parenthetical
prices the member set at its z-parameter figures. This row consumes no
L204 result. Its five L204 references are prose context -- the
significance comparison, the conventions sentence that fences the read
as "in prose only", and the roadmap relation -- or they identify this
row as the construction that supplies clause (iv)'s constructive upper
endpoint eps_3(K), which is the direction L204's own proof records at
its constructive half. No L204 figure enters this row's statement,
proof, or evidence: the killer families named in the bar exhibit are
L167's, re-derived here at the family level, and the heavy-word cut,
the class shares and the budgets are derived in-row. Because the
logical edge runs from this row to L204(iv) and not back,
`depends_on: []` is exact, and declaring L204 would misdescribe the
direction of support. The refutation of L204 therefore leaves this
row's standing untouched. The K = 1 endpoint is unaffected in
particular: o*_3(1) = 0 makes the single odd-letter word the only
exceptional class, eps_3(1) = 1/2 follows from the row's own binomial
budget, and the admitted word (0) satisfies the row's squared
certificate test as x^2 <= 2 x^2; the K >= 2 scoping on the bar
exhibit attaches to the jump-word admission item alone.
Author-recorded, tier 0.

## Roadmap

- [x] Proved: the per-window certificate family (K = 1..12
  committed, budgets exact to K = 64), valid above n0_3(K) off
  H_3(K) at budget eps_3(K) -> 0, each class decided by one squared
  big-integer inequality.
- [x] Forcing theorem with exact constants delivered: every orbit
  attains a value below n0_3(K) or carries exceptional-block
  frequency >= p*_3(K).
- [x] Two-leg verdict proved: the measure half fails at q in {5, 9}
  (budget explosion + the uniform descend-by-k supermartingale
  caps), the construction transports verbatim to the twin --
  sigma-blind, an instrument, never the wall.
- [x] Evidence leg green: certificates rebuilt from scratch, budget
  tables pinned, bar exhibit at ~2^186, both caps in integer form,
  the q = 3 control grid.
- [x] Descends from a row that survived two independent adversarial
  audits (both failing to refute) -- history that does not transfer
  as tier.
- [ ]
  [[research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend/_index|infinite_never_descend]]
  -- positive lower density of the infinite-time never-descend set at q in {5,
  9}: deliberately not asserted; the finite-k cap carries the full kill force
  without it.
- [ ] Tier re-grade: filed tier 0; the door program reads this row
  as its measure instrument and L204's frontier realization.

**Next:**

1. Area verification ceremony -- the minimal_budget bracket on L204
   consumes eps_3(K) as its upper endpoint, so the instrument is
   load-bearing for the door's frontier.
2. Attack infinite_never_descend via the exact DP's class
   refinement (uniform equicontinuity across k would let the limit
   density inherit the cap) or by converting the positive-probability
   never-negative walk event into integer density -- the missing
   exchange is exactly the infinite-horizon transfer.
3. Any sign-consuming successor shape routes through
   exceptional-set STRUCTURE, not word-defined budgets -- the SIGMA
   disclosure here is the routing fact; record such work on the
   door program, not this row.

## Research

Approaches and exploratory work concerning L205 are collected in
[[research/wall/wallb/d4_d5/terras_instrument_l205/_index|its research collection]].
