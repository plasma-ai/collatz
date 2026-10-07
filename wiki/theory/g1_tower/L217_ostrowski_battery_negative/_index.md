---
name: theory/g1_tower/L217_ostrowski_battery_negative
desc: |
  L217 (the area's dead end): the pre-registered Ostrowski
  digit-lattice battery executed exactly as frozen -- 98 target + 404
  control digit tables over the straggler/witness threshold offsets
  of the one-generation cuts -- VERDICT NEGATIVE: no
  low-complexity Ostrowski structure at window scale (0 fires on
  C1/C2/C3/C4/C6, C5 z = 0.406). Side yields: exactly on-lattice
  composite offsets (log2(9/8) = 2 alpha - 3) and a C6
  neighbor-clustered calibration datum. Proved as a computational
  verdict.
tags: []
sources: []
id: L217
statement: |
  The pre-registered Ostrowski structure battery (protocol frozen
  before any digit computation; interpretation notes fixed all
  ambiguities pre-digit) executed exactly as frozen over the
  straggler/witness threshold offsets of the one-generation cuts:
  98 target + 404 control digit tables, windows W(d) = [k1, k1 + 80]
  in the greedy Ostrowski expansion against the continued fraction of
  alpha = log2(3), every digit certified by exact arithmetic.
  RESULT: NO criterion fired on any target offset -- C1 (eventual
  periodicity), C2 (zero-run >= 25), C3 (alternating-maximal), C4
  (cross-offset first-12 alignment): 0 fires on all admissible
  tables; C6 (record-parameter alignment, >= 6 distinct bases at
  d-ratio >= 4): 0 target groups, not even a >= 6-base near group;
  C5 (pooled digit-0 bias, examine-only): z = 0.406, far from the
  pre-registered |z| > 4 bar. Twin table: all 49 sign-twin pairs
  resolve, first-diff/k1 in [1, 17/8] with both ends realized (the
  exact maximum 17/8 = 2.125 was reported truncated as 2.12 in the
  frozen record) -- the ~2 k1 magnitude-split prediction realized at
  small d. VERDICT (per the
  frozen rule): NEGATIVE -- no low-complexity Ostrowski structure in
  the straggler/witness threshold offsets at window scale. Side
  discoveries: composite generation-2 offsets CAN be exactly
  on-lattice -- delta2_-(7, 1, 2) = log2(9/8) = 2 alpha - 3 = beta_2
  exactly, collapsing that cut to a constant (simple offsets NEVER,
  by a one-line parity argument; the one on-lattice row is a control,
  excluded under the strict admissibility rule); C6 fires on the
  4x-larger, deliberately neighbor-clustered control ensemble (8
  groups; a calibration datum with no verdict weight: C6-sharing at
  threshold 6 is not straggler-distinctive). [map: Ostrowski digit
  lattice over one-generation cuts; alpha = log2(3), threshold
  offsets delta_eps(u, m) = log2(1 - eps 2^-m / u) and their
  generation-2 composites]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:29:23Z
updated: 2026-10-07T20:08:24Z
---

# theory/g1_tower/L217_ostrowski_battery_negative

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L217_ostrowski_battery_negative/evidence/_index|evidence/]]: Machine evidence for L217: the frozen battery re-executed from
first principles -- certified CF of alpha, certified greedy digit
engine with an exact on-lattice path, first-entrance record walk,
exact-rational criterion evaluators (C1-C6), twin table, control
manifest from the frozen rule, and the geography headline facts
(sign covariance, anchor-shadow depths).

[[theory/g1_tower/L217_ostrowski_battery_negative/geography|geography]]: The rotation-coordinate geography of the straggler threshold
offsets (the battery's companion slice): three-distance necessity
of first entrances (every observed n* on the record family
q_k* + t* q_{k*+1}), sign covariance realized as a CF parity split
(+1 offsets approached by odd-k* records, -1 by even-k*), and the
anchor-shadow regime -- no straggler-deciding simple cut separates
from its anchor before depth 53, while generation-2 composites
separate at depth 3.

[[theory/g1_tower/L217_ostrowski_battery_negative/protocol|protocol]]: The frozen battery protocol behind L217: objects and conventions
(offsets, the Ostrowski digit scheme, twin disjointness), the
target-set extraction, the six pre-registered criteria C1-C6 with
their exact parameters, the deterministic control-ensemble rule
with deficits, the twin table, and the verdict rule. Restated
self-containedly; the evidence implements exactly this.

***

**Significance -- why this dead end is load-bearing.** The
one-generation cuts of the tower's threshold calculus sit at circle
positions frac(j0 alpha + delta) with tiny offsets
delta = log2(1 - eps 2^-m / u) off the lattice
{frac(j alpha) : j in Z}. If those offsets carried low-complexity
structure against the continued fraction of alpha -- periodic
Ostrowski digits, near-lattice approach, cross-offset alignment, or
alignment between straggler parameters and convergent data -- the
straggler census's stubborn collisions would have an arithmetic
explanation and a compression route. This claim is the closed door:
a battery of six pre-registered criteria, frozen before any digit
was computed, fired on nothing. The straggler offsets are, at window
scale, generic points of the digit lattice. Any future attack
premised on hidden Ostrowski structure in these offsets must first
explain how it evaded this battery: the criteria were chosen
a priori from magnitude information only, both digit legs agreed
exactly everywhere admissible, and the controls calibrated every
firing rate. What the geography DOES pin -- and why the census
plateau is a shadow effect, not structure -- is on
[geography.md](geography.md): every straggler-deciding simple cut is
anchor-shadowed to depth >= 53, so small-depth censuses cannot
separate cuts from their anchors, while generation-2 composites
separate at depth as small as 3.

**Protocol.** The full frozen battery -- objects and conventions,
the digit scheme, the six criteria, the control-ensemble rule, the
twin table, and the verdict rule -- is restated on
[protocol.md](protocol.md). The target lists (the deciding cuts of
the straggler census's colliding states, the generation-2 witnesses,
and the pivot ladder) are pinned as extraction data under
`evidence/assets/` (their provenance is the upstream census sweep;
the offsets they name are recomputed from scratch here, the lists
themselves are the pre-registered extraction output). The battery is
deterministic end to end: the verdict is a re-runnable computation,
which is the sense in which this claim is proved.

**How to verify.** Read [protocol.md](protocol.md) against the
statement, then run `python3 evidence/main.py --quick` (~1 s:
the full 98-table target battery, twin table, on-lattice discovery,
and geography spot checks) or in full mode (no flag, ~5 s: adds
the 404-table control ensemble, the exact C5 counts and z, the C6
neighbor-clustered control groups, and the control-manifest counts and
deficits). The evidence recomputes everything from first principles
on certified enclosures: its own continued fraction of alpha
(interval floor-agreement extraction, cross-checked against the
charter denominators), its own greedy digit engine (every digit
certified by adaptive-precision interval sign decisions with an
exact integer path for on-lattice values, fail-loud precision cap),
its own first-entrance record walk, and exact-rational criterion
evaluators; nothing is read from committed output.

**Standing.** Proved as a computational verdict, author-recorded at
tier 0: the battery re-executes exactly as frozen and reproduces
VERDICT NEGATIVE --
zero fires on every target criterion, the exact pooled C5 counts
(2076/4018 target zeros vs 8478/16523 control zeros, z = 0.406), the
49/49 twin resolutions inside the predicted magnitude-split band,
the single on-lattice control (7, 1, 2, -1) with
log2(9/8) = 2 alpha - 3 detected by the exact path and excluded
under the strict admissibility rule, and the 8 C6 control groups
that make the calibration datum. The claim consumes nothing from
this corpus (the threshold-offset conventions are restated
self-containedly on [protocol.md](protocol.md)); the negative is a
verdict about these offsets at this window scale under these frozen
criteria -- it does not exclude structure at other scales or under
criteria not in the battery, and the examine-only C5 statistic never
had verdict weight. One provenance ceiling is permanent and recorded
here honestly: the original pre-registration discipline (protocol
frozen before any digit computation) was attested by its author and
audited, but never independently executed, and the public commit
history that would prove the freeze ordering was squashed -- so the
pre-registration ordering can no longer be independently verified
from history, only the battery's content and its re-execution can.
What this page warrants is therefore the re-runnable computation and
the frozen criteria as stated; the freeze ORDERING is carried as
attested provenance. A second historical repair is carried in its
corrected form: the originally frozen reconstruction certificate
overstated its bound (a tighter tail index that fails on most real
tables); the correct certificate -- the greedy remainder lies in
[0, beta_Kmax), i.e. the digit sum reconstructs d to within
beta_Kmax -- is the form stated on [protocol.md](protocol.md) and
the form the evidence enforces. A third, smaller repair of the same
kind: the frozen record reported the twin-table ratio band as
[1.00, 2.12], but the exact maximum over the 49 pairs is
17/8 = 2.125, realized at base (5, 12) (k1 = 8, first diff 17) --
the 2.12 was a truncation, and the statement here carries the exact
band. The textbook summary: this cannot work because
the straggler offsets are Ostrowski-generic -- the census plateau
they were suspected of explaining is fully accounted for by
anchor shadowing ([geography.md](geography.md)), which is exact
geometry, not hidden digit structure.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim as the area's dead end: the pre-registered negative verdict
that closed the Ostrowski lane, kept readable so no successor
re-prices it blind]].

## Roadmap

The verdict stands closed -- a pre-registered battery executed
exactly as designed returned VERDICT NEGATIVE, and the census plateau
it was suspected of explaining is fully accounted for by anchor
shadowing; one hardening item remains open below.

- [x] Proved as a computational verdict, author-recorded at tier 0: the
  verdict reproduces end to end on re-execution -- zero fires on every
  target criterion, C5 z = 0.406 far from the bar, 49/49 twin
  resolutions inside the predicted band. Re-execution of the author's
  own battery is author evidence and warrants no tier.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  paths and examination date, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; no such review of this claim is described or
  recorded here.
- [x] Side yields recorded: exactly on-lattice composite offsets
  (log2(9/8) = 2 alpha - 3) and the C6 neighbor-clustered calibration
  datum.
- [x] Three historical repairs carried in corrected form (the
  reconstruction certificate, the exact twin-band maximum 17/8, the
  on-lattice control's exclusion); the freeze-ordering provenance
  ceiling is permanent and stated.
- [x] The scope fence stands: the negative covers these offsets at this
  window scale under the frozen criteria -- structure at other scales
  or under criteria not in the battery is not excluded.
- [ ] Strengthen the evidence: re-derive the three target-extraction
  lists (assets/) from the upstream straggler census inside the leg,
  so the pre-registration is recomputed rather than read -- their
  provenance is the upstream census sweep's extraction output.

**Next:**

1. The in-leg re-derivation of the target lists (the open box above)
   -- cheap hardening, prices at one evidence-leg edit.
