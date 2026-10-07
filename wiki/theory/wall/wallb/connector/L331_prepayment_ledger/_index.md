---
name: theory/wall/wallb/connector/L331_prepayment_ledger
desc: |
  L331 (the pre-payment ledger): the first theory act on the
  admitted pair s5. Corridor entries are pre-paid at slope
  2 beta_7 along the whole approach (the ramp), pre-payments are
  value-funded (the ceiling), and residency depth is invisible to
  every fixed integer shift at the (19, 30) residency ladder (the
  one ladder machine-run): s5 taxes entries, not residency. The
  residency reader is the cell core's own rational shift, a
  countdown; 27/17 is the canonical pivot separating L3 from c.
  Open program result; map: T.
tags: []
sources: []
id: L331
statement: |
  Setting (the shortcut map T; the shared tools package fixes the
  definitions): T(x) = (3x + 1)/2 at odd x, x/2 at even x; q = 3
  committed domain, plus sign. For an integer shift s >= 1 the
  shift-s order germ is
  D3_s(x) := max_{k >= 0} (3 v_2(T^k(x) + s) - 2k), an exact sup by
  the certified stopping rule of the admission verdict's Lemma V1,
  which is shift-generic (bare row L323); D3 := D3_1, L3 := log2 3,
  and s5 = R_A1 + beta_7 D3_7 is the admitted two-germ pair with
  its certified absorption window 0 < beta_7 <= 5/272. The
  connector corridor's realized floor cell is (O, N) = (19, 30)
  (bare row L307; the subcritical cell (17, 27) is killed there),
  with cycle core x_per = -a/b, a = 21805902836,
  b = 3^19 - 2^30 = 88519643, gcd(a, b) = 1; corridor entries are
  x_tau == -28 mod 2^{N+1} (entry price 2^{N+1} - 28), the odd core
  two halvings in reads v_2(x_{tau+2} + 7) >= N - 1, and the
  residency ladder's rungs are r_m == x_per mod 2^{mN+1} with odd
  cores core_m = r_m / 4 == x_per/4 mod 2^{mN-1} (bare row L322).

  LEMMA CP1 (the approach ramp). For every positive integer x,
  every g >= 0 and every shift s >= 1: D3_s(x) >=
  3 v_2(T^g(x) + s) - 2g (the k = g term of the defining max). In
  particular, ahead of every realized-cell corridor entry, for
  every 0 <= g <= tau + 2: D3_7(x_{tau+2-g}) >= 3(N - 1) - 2g, so
  s5 PRE-PAYS the entry along the whole approach — the D3_7
  channel sits at or above its universal odd floor (D3_7 >= 3 at
  every odd point) at every point within (3N - 6)/2 steps of the
  core, 42 steps at N = 30 (strictly above within fewer). The
  slope is exactly 2 in the sharp regime: the slope-1 ramp fails
  at interior indices i = 9..28 of the committed double-entry
  witness, while ramp EQUALITY holds on the doubling-ray approach
  at g = 0..11.

  LEMMA CP2 (the value ceiling). For every positive integer x and
  every shift s >= 1: D3_s(x) <= 3 log2(x + s), exact integer form
  2^{D3_s(x)} <= (x + s)^3, with EQUALITY at the class floors:
  D3_7(2^v - 7) = 3v exactly (machine v = 5..40). COROLLARY (the
  funnel): g steps before a depth-(N-1) core,
  log2(x + 7) >= (N - 1) - (2/3)g — deep entries are visible only
  from already-large values. HONESTY REMARK: from below the funnel
  adds nothing beyond raw growth — odd steps multiply x + s by
  <= 3/2 and 3(L3 - 1) < 2 by the same certificate 3^3 < 2^5 — so
  the funnel's content is instrument-side (what s5 does on the
  approach), not an orbit wall.

  THEOREM FS (fixed-shift constancy at the residency ladder). At
  the (19, 30) ladder, for EVERY fixed integer shift s >= 1:
  v_2(core_m + s) = v_2(4sb - a) - 2, an m-INDEPENDENT constant,
  for every m with mN - 1 exceeding it. At s = 7 the constant is
  29 = N - 1 (28b - a = -2^31 * 9: the deep column is the second
  germ's entry read at the core); at every other odd s <= 15 the
  constant is <= 3 (machine table: s = 1, 3, 5, 9, 11, 13, 15 read
  1, 2, 1, 1, 2, 1, 3). CONSEQUENCE: the residency index m is
  INVISIBLE to every fixed-integer-shift germ — D3_7 and every
  fixed-shift enrichment read the SAME 3(N - 1) entry bump at
  every rung of a ladder whose value floor grows by more than 2^N
  per rung.

  COROLLARY TG (the third germ — the countdown; proved at the
  committed ladder). The residency datum lives one level up: the
  RATIONAL-shift germ v_2(4bx + a) (the shift is -x_per/4 =
  a/(4b), the cell core's own class) reads REMAINING RESIDENCY as
  a countdown along the orbit: on the r_m orbit, at the i-th core
  (i = 0..m-1), v_2(4b x_{2+iN} + a) >= N(m - i) + 1 (machine, on
  computed orbit points: exact reads 61/31 at m = 2, 92/62/32 at
  m = 3, 121/91/61/31 at m = 4). The instrument that prices
  residency carries the realized-core rational shift menu
  {a_cell / (4 b_cell)}, sign-variant (minus-side) at the rational
  level. NOT REGISTERED as a shape: any instrument built on
  rational-shift germs runs the full admission bar before theory.

  THEOREM CC (the pre-payment ledger). On every positive integral
  T-orbit, at every realized-cell corridor entry (realized cells
  within the N <= 45 fence, bare row L298):
  (i) PRE-PAYMENT: D3_7(x_{tau+2-g}) >= 3(N-1) - 2g on the whole
  approach (CP1), while the committed germ(-1) stack reads the
  same approach as generic shallow data (machine contrast on the
  witness: D3 = 3 at both cores while D3_7 = 87 and 90).
  (ii) FUNDING: every pre-payment is value-funded pointwise —
  log2(x + 7) >= D3_7(x)/3 (CP2); from below the funnel is
  growth-dominated (CP2's remark, same certificate).
  (iii) RESIDENCY SPLIT: the entry bump does NOT deepen with
  consecutive residency — at the ladder rungs the +7 read is the
  constant 3(N-1) while the residency pin deepens as mN + 1 (FS):
  s5 taxes ENTRIES, not residency; the residency ledger is
  readable only at the cell-core rational shifts (TG countdown).
  (iv) CYCLE LEDGER at the committed witness: over r_2's
  double-entry cycle (core to core, N = 30 steps):
  Delta log2 x in (1/9, 1/8) exact (x_32^72 > x_2^72 2^8 and
  x_32^8 < x_2^8 2^1), Delta D3 = 0, Delta D3_7 = +3, and the s5
  response at beta_7 = 5/272 is POSITIVE (816-LCD integer compare;
  ledger shift 170 dD3 + 15 dD3_7 = +45 LCD units): a same-cell
  corridor cycle moves s5 UP by its raw value gain plus the small
  ledger shift — no residency tax, consistent with (iii).
  NAMED CONSEQUENCE: corridor-resident divergence pays the s5
  pre-payment at every entry and is residency-taxed by NO
  fixed-integer-shift functional; what closes the corridor lane
  must read the realized-core rational shift menu
  {a_cell / (4 b_cell)}, and that menu is minus-side
  (sign-consuming) at the rational level.

  ADDENDUM PV (the 27/17 pivot). 27/17 is the MINIMAL-DENOMINATOR
  rational strictly between L3 and c = log2(124/41), the rate
  constant of the corridor mean-lag wall (bare rows L310-L312): no
  p/q with q < 17 separates, and 27/17 is the first upper
  semiconvergent of L3 past 8/5 on the certified CF spine
  [1; 1, 1, 2, 2, 3, ...]. The tight ladder N/O = 3/2 + 3/(2O)
  crosses L3 exactly there: (17, 27) subcritical and dead as a
  realizer (3^17 < 2^27), (19, 30) supercritical and realized
  (3^19 > 2^30). The bracket 30/19 < L3 < 27/17 < c holds by three
  integer power compares. Consequences: (a) the admission
  verdict's absorption margin K(L3 - 27/17) measures s5's
  deep-face response against the dead cell's ratio from below;
  (b) the mean-lag threshold identity 27(2c - 3) - 3c =
  3(17c - 27) measures the re-certification rate against the same
  rational from above; (c) the mean-lag certificate
  124^17 > 41^17 2^27 is pure integer arithmetic needing no
  realizer at (17, 27), so the (17, 27) kill does not touch it.
  46/29 and 65/41 also separate L3 from c; 27/17 is canonical by
  minimality.

  NOT claimed: no descent or delta-validity claim for s5, and no
  cap on corridor-entry frequency or orbit kill — the ramp and
  funnel are instrument-side; FS and TG are proved AT the (19, 30)
  ladder (other cells' ladders carry the same congruence argument
  via their own (a, b) but only (19, 30) is machine-run); census
  data inherit the N <= 45 fence; the third-germ instrument is
  NAMED, not registered (no bar exemption implied); CC(iv) is ONE
  committed witness, and its D3_7 values include the second core's
  own depth-30 read (the congruence class pins >= 29 only; the
  witness reads 30, so D3_7(x_32) = 90 = 3 * 30 is witness data);
  the CP1/CP2 statements quantify over integer shifts s >= 1;
  q = 3 committed domain; every quoted decimal is display-only.
  [map: T, q = 3 committed domain]
status: open
depends_on: [L323]
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T22:43:22Z
---

# theory/wall/wallb/connector/L331_prepayment_ledger

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L331_prepayment_ledger/_proof|_proof]]: Proofs of L331's components: the entry read by one congruence,
the ramp CP1 as the k = g term of the defining max, the ceiling
CP2 by a one-step contraction of the shifted value (3^3 < 2^5),
fixed-shift constancy FS by valuation algebra at the core
(v_2(core_m + s) = v_2(4sb - a) - 2), the countdown TG from the
distance identity v_2(4bx + a) = 2 + v_2(x - x_per/4), the ledger
CC assembled with its exact witness cycle, and the 27/17 pivot
by CF spine, three-compare bracket, and minimality sweep.

[[theory/wall/wallb/connector/L331_prepayment_ledger/evidence/_index|evidence/]]: Machine evidence for L331: the cell constants and certificates,
the ladder rebuilt from (a, b) with the double-entry return
executed, both witness core pins and D3_7 reads, the ramp with
the full slope-1 failure set and shift-5 control, the ceiling
with tightness and the 510-class funnel, the constancy table
with the spectrum sweep, the countdown reads, the
816-LCD cycle ledger double-routed, and the pivot spine,
bracket, and minimality sweep. Exact arithmetic; ~0.1 s --quick,
~0.3 s full.

***

**Significance.** Admission is a license, not a use: the s5 verdict
([[theory/wall/wallb/connector/L323_s5_bar_verdict/_index|L323]]) settles
that the shift-7 coordinate escapes the standing kill and that its
climb gain is absorbed, and says nothing about what the instrument
does on the corridor it was built for. This row is the first theory
act — an exact ledger of what a positive orbit pays s5 to use the
connector corridor. The answer is a split: entries are PRE-PAID
(the ramp is definition-direct once the entry read names the core),
residency is FREE (the fixed-shift constancy theorem — found by
asking why every rung of the residency ladder reads the same entry
bump), and the residency datum migrates one level up, to the cell
core's own rational shift, where it becomes a remaining-residency
countdown. That third germ is the sharp form of the lane's shift-set
thesis: what prices the corridor's residency ladder is not any fixed
integer shift set but the realized cores' rational menu, minus-side.
The 27/17 pivot closes the row by identifying the corridor's two
threshold walls — the absorption margin from below, the mean-lag
rate from above — as meters of one object: the minimal-denominator
rational separating L3 from the mean-lag constant c, sitting exactly
at the tight ladder's criticality crossing between the dead cell
(17, 27) and the realized cell (19, 30).

**Conventions.** The map is the shortcut T (the shared tools package
fixes charter C, shortcut T, and Syracuse; step counts are never
compared across maps). The domain constant q = 3 marks the committed
domain of the corridor lane. The evaluator behind every D3_s value
is the certified stopping rule of Lemma V1 on
[[theory/wall/wallb/connector/L323_s5_bar_verdict/_index|L323]], which is
shift-generic; every D3_s value quoted here is an exact sup. The
cell constants (a, b) of the (19, 30) floor are fixed by the cycle
core x_per = -a/b with b = 3^19 - 2^30 > 0 and gcd(a, b) = 1; the
rung and core congruences are the residency-ladder data of bare row
L322. Every sign verdict is an exact integer power comparison;
decimal displays are never load-bearing. Machine values quoted in
prose are transcribed verbatim from the evidence output, never
paraphrased — the discipline that keeps display slips out of
statements.

**Scope.** CP1 and CP2 are universal over positive integers and
integer shifts s >= 1 — two lines of arithmetic each — but their
corridor content enters only through the entry read, which is the
(19, 30) cell's. FS and TG are proved at the committed (19, 30)
ladder: the congruence argument is cell-generic, the machine run is
not, and no other cell's constants are certified here. CC quantifies
over realized-cell entries within the N <= 45 fence and its (iv) is
one committed witness, r_2's double-entry cycle. PV is unconditional
integer arithmetic throughout — its minimality sweep, bracket, and
certificates need no orbit and no realizer.

**Area frame.** [[theory/wall/_index|The wall chapter's exact price sheet
for corridor use: entries pre-pay the shift-7 channel at slope 2
while residency at the committed ladder is provably invisible to
every fixed integer shift — the residency datum migrates to the
realized core's own rational shift as a countdown, and the
corridor's two threshold walls resolve as meters of one pivot
object]].

**Standing.** Open. The proved components — CP1, CP2, FS, TG, CC, PV — are
rewritten in full on
[[theory/wall/wallb/connector/L331_prepayment_ledger/_proof|_proof]]; the row stays an
open program result: the ledger prices the instrument's use of the corridor and
moves no validity question, and the program it points at — a residency-reading
instrument built on the rational shift menu — is the content of the
[[research/wall/wallb/connector/prepayment_ledger_l331/doors/s6_residency_reader/_index|s6_residency_reader]]
door. The structure of FS's constant as the shift varies — which fixed shifts
read deep constants and why no fixed family reads m — is the
[[research/wall/wallb/connector/prepayment_ledger_l331/doors/fixed_shift_universality/_index|fixed_shift_universality]]
door. Machine evidence re-derives every load-bearing numeric fresh: the ladder
from its (a, b) definition with the double-entry return executed, both witness
cores' +7 reads and D3_7 values, the full slope-1 interior failure set, the
fixed-shift constancy table, the countdown reads on computed orbits, the 816-LCD
cycle ledger double-routed, and the pivot's spine, bracket, and minimality
sweep. On 2026-10-07 the statement's CP1 floor clause was corrected from "sits
above its universal odd floor ... within (3N - 6)/2 steps" to "sits at or above
... (strictly above within fewer)": the ramp floor 3(N - 1) - 2g meets the
floor 3 at g = (3N - 6)/2, as [_proof.md](_proof.md) "Lemma CP1" states. On
2026-10-07 the proof's TG distance identity was corrected from
4b x_per + a = 0 and v_2(4bx + a) = 2 + v_2(x - x_per) to b x_per + a = 0 and
v_2(4bx + a) = 2 + v_2(x - x_per/4), the distance to the odd core x_per/4
(with x_per = -a/b, 4b x_per + a = -3a; at the r_2 first core the three
valuations read 61, 59 and 0), with the perturbation control's reading
(x_per/4 - 1 for x_per/4) and the proof's description corrected to match; the
countdown bounds and the statement's shift -x_per/4 are unchanged.

## Roadmap

- [x] The ledger delivered: pre-payment (CP1), the value ceiling
  (CP2), fixed-shift constancy at the residency ladder (FS), the
  countdown third germ (TG), Theorem CC with its committed witness
  cycle, and the 27/17 pivot (PV), rewritten in full on
  [[theory/wall/wallb/connector/L331_prepayment_ledger/_proof|_proof]].
- [x] Machine evidence green — every load-bearing numeric re-derived
  fresh (the ladder from (a, b), the constancy table with the
  spectrum sweep, the 816-LCD cycle ledger double-routed).
- [ ] The s6 residency reader — the staged admission protocol on the cell-core
  rational shift menu, gate first, full bar before theory:
  [[research/wall/wallb/connector/prepayment_ledger_l331/doors/s6_residency_reader/_index|s6_residency_reader]].
- [ ] The fixed-shift spectrum — which fixed shifts read deep constants:
  [[research/wall/wallb/connector/prepayment_ledger_l331/doors/fixed_shift_universality/_index|fixed_shift_universality]].

**Next:**
1. Run the s6 gate: the composition-draft reading deciding whether
   the corridor lane's surviving wall needs the residency countdown
   at all — a negative reading re-closes the door at zero further
   spend.
2. On fire only: registration at the (19, 30) floor cell and the
   full admission bar, kill-first, with the anchor-family null
   v_2(a - 4b) = 3 pre-registered.
3. FS and TG beyond the committed ladder: the congruence argument
   is cell-generic but only (19, 30) is machine-run — certify
   another realized cell's (a, b) before any consumer needs it.

## Research

Approaches and exploratory work concerning L331 are collected in
[[research/wall/wallb/connector/prepayment_ledger_l331/_index|its research collection]].
