---
name: theory/wall/wallb/d2_d3/L198_coupled_perk_sweep
desc: |
  L198 (the per-K duty row, coupled reading): the anchor family's
  coupled sequence (t, K = k(x_0)) evaluated against each traversed
  K's kill cone, K <= 24 exact and symbolic beyond. c = 1/2: every K
  traversed twice, deep, realizing the fixed-K climb base exactly —
  FAIL. c = 1: every K traversed once at the shallow edge t = K+1,
  response = C1 base + LTE reads — survival satisfiable inside the
  forced alpha = 0 cone. c = 2: overshoot, no coupled instantiation
  exists. Proved; map: T, q = 3.
tags: []
sources: []
id: L198
statement: |
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build); m = 4
  profiles. DUTY READING (the wall-area F-D2-1 ruling, whose text
  the corpus does not hold; the reading is stated in full here): the
  per-K restriction sweep evaluates the ANCHOR FAMILY's
  coupled sequence (t, K = k(x_0)) against each traversed K's kill
  cone — survival must hold ALONG THE COUPLED SEQUENCE;
  bounded-range fixed-K validity is NEITHER pass NOR fail evidence
  (the "delta-valid above n0" reading auto-passes vacuously since
  growing schedules have bounded fixed-K ranges; the "on its range"
  reading over-kills innocent bounded-range validity). CLAIM (K in
  [4, 24] exact, symbolic beyond; anchor members x_0 = 2^t - 1 with
  k(x_0) = K evaluated on their K-window): (c = 1/2) every K is
  traversed exactly twice (t = 2K+1, 2K+2), the endpoint depth
  t - K >= K + 1 is DEEP, and the response is the fixed-K CLIMB base
  vector EXACTLY (o = K, D_{x+1} = -K, all other reads 0, gamma
  classes equal) — the kill's binding face; with the other three
  families class-realized at schedule scale (L196) the four-family
  closure fires: FAIL confirmed under the coupled reading. (c = 1)
  every K is traversed exactly once, at the shallow edge t = K + 1
  (endpoint depth exactly 1; the fixed-K kill's climb lemma needs
  t >= K + m + 6, and deeper anchors are never scheduled at window
  K); the response is the C1 base MODIFIED by LTE endpoint reads —
  endpoint literally 2 3^K - 1, D_{x-1} = nu2(3^K - 1),
  D_{x+3} = nu2(3^K + 1), D_{3x+1} = nu2(3^(K+1) - 1) — plus the
  gamma transition 15 -> (2 3^K - 1) mod 16; SURVIVAL holds along
  the coupled sequence inside the forced alpha = 0 cone (L301,
  refuted as stated; the forcing is part (ii) of its successor
  L558): the survival side is an EXISTENCE (satisfiability) claim,
  not a validity theorem — with B1 > 0 the -K B1 term dominates the
  bounded LTE/gamma terms for all large K (n0 clears the finitely
  many small members), and with B1 = 0, beta_{3x+1} < 0 also
  suffices since nu2(3^(K+1) - 1) >= 1 at every K; symbolic beyond
  K = 24 (the LTE reads are bounded by 2 + log2(K+1)). (c = 2) only
  odd K are traversed (K = 2t - 1) and the K-window overshoots the
  member's entire climb (K > t - 1): the word is not 1^K, the tail
  is orbit-determined, and NO coupled C1 instantiation exists to
  survive or fail — the beyond-horizon verdict at member level
  (L200). SUPPORTING DATA, excluded from the statement: the s1
  fixed-K fibers are bounded intervals with exact endpoints per
  K <= 24 (c = 1/2: [2^(2K), 2^(2K+2) - 1]; c = 1:
  [2^K, 2^(K+1) - 1]; c = 2 short, some EMPTY), symbolic beyond
  (x_max(K) < 2^((K+1)q'/p') for c = p'/q', monotone), so no kill
  family recesses inside a fixed-K fiber; by contrast the s2a fibers
  {x : nu2(x+1) = s} are UNBOUNDED residue classes and fixed-window
  recession families live INSIDE single fibers (fiber s = 0 alone
  carries L197's legs B, C, D) — why s2a dies through this axis and
  s1 does not [map: T, q = 3]
status: proved
tier: 0
depends_on: [L196, L200, L195]
created: 2026-07-24T03:40:00Z
updated: 2026-10-07T20:39:11Z
---

# theory/wall/wallb/d2_d3/L198_coupled_perk_sweep

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_proof|_proof]]: Proof of L198: the coupled duty reading and why both naive
readings fail, the exact traversal arithmetic and responses at
c = 1/2 (deep, C1 base, FAIL), c = 1 (shallow edge, LTE deltas,
survival by satisfiability), c = 2 (overshoot, empty
instantiation), and the fiber tables as supporting contrast.

[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/_index|evidence/]]: Machine evidence for L198: LTE closed forms to j = 200, the
c = 1/2 deep traversal realizing the exact C1 base at every K in
[4, 24], the c = 1 shallow-edge traversal with LTE deltas and two
exact interior points of the survival cone, the c = 2 overshoot
with its empty instantiation table, and the fiber endpoints.
Exact arithmetic; quick = full, < 1 s.

***

**Significance.** The door's duty row: door 2's registration owed a
sweep showing how the growing schedule stands against the fixed-K
kill at every window value it actually traverses. The correct
reading of that duty is itself a ruled matter (the wall-area F-D2-1
ruling, whose text the corpus does not hold): both naive readings
are broken, and the sweep must follow the anchor family's COUPLED
sequence — the pair (t, K = k(x_0)) — through each traversed K's
kill cone. The three
schedules then separate cleanly: at c = 1/2 the coupled sequence
lands deep and realizes the kill's binding face exactly (FAIL, the
machine half of
[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index|L196]]'s verdict);
at c = 1 it lands only on the
shallow edge, where LTE endpoint reads modify the base and the
coupled constraints are satisfiable inside the forced alpha = 0 cone
(survival — the schedule genuinely escapes the fixed-K kill's
per-window geometry); at c = 2 there is nothing to evaluate
([[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]]).

**Conventions.** Window data and reads as on
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]]; C1 base
means the fixed-K climb response of L167's kill (o = K,
D_{x+1} = -K, all other reads 0, gamma classes equal). LTE denotes
the standard lifting-the-exponent identities nu2(3^j - 1) = 1 for j
odd and 2 + nu2(j) for j even, nu2(3^j + 1) = 2 for j odd and 1 for
j even. An earlier form of this row led with the vacuous
"delta-valid above n0" reading; it is superseded by the coupled
form, and the fiber tables it produced are retained as supporting
data only — the exclusion of that subsection from the statement is
part of the statement.

**Scope.** The survival side at c = 1 is a satisfiability claim
about the coupled constraint system inside the forced alpha = 0 cone
(the cone forcing is cited from L301, refuted as stated, whose
part (ii) survived as a fragment and is re-established as part (ii)
of its successor
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]];
the satisfiability facts need only the cone region, a finite list of
sign constraints), not a validity theorem for any concrete
certificate over all x >= n0 — what validity would further cost is
the sibling closure story (L246, refuted as stated, with successor
L559; L247; L248). The sweep is exact at K <= 24 and symbolic beyond
through the LTE closed forms; nothing is claimed about non-anchor
coupled families, and the c = 2 leg asserts non-instantiation, not a
verdict.

**Area frame.** [[theory/wall/_index|The wall chapter's duty discipline: even
the sweep's correct reading is a ruled matter, and the row separates the
three schedules cleanly — realizing the kill's binding face exactly,
surviving satisfiably on the shallow edge, admitting no instantiation at
all — without ever inflating satisfiability into validity]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence re-derives the LTE closed forms exhaustively to j = 200,
the c = 1/2 traversal with the exact C1 base at every K in [4, 24],
the c = 1 shallow-edge traversal with its LTE deltas, endpoint, and
gamma transition, two interior points of the survival cone checked
exactly along the whole traversed sequence, the c = 2 overshoot with
its empty instantiation table, and the fiber endpoints (quick =
full, < 1 s). An earlier record names a batch fresh-context
verification shared with L195/L196/L197/L199 as this row's report
of record; no report of it is held in the repository, the sibling
pages name that batch without this row, and the whole-row report
below finds the narrative not reproducible (its F-2) and the F-D2-1
ruling's text absent from the corpus (its F-1), so that batch
carries no verification warrant here. The row's retained scrutiny is
the whole-row fresh-context verification charged to refute it at the pin
frozen for the review of 2026-07-27 (a revision outside
this repository's history; the reviewed pages are preserved as plain
files under `evidence/assets/frozen_subject/` and the record states
what was read): verdict refutation-failed on the mathematics, five
real findings (F-1..F-5: provenance, narrative, a proof-page erratum,
the refuted-row "(L301)" descriptor, a notation collision), all
textual and none felling; the verifier's keeper harness and graded
report are adopted at
[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/_index|evidence/verify]],
and its audit files the c = 1/2 consumption of L196 (tier 0) as the
edge on which the row's (e) audit does not pass at the current
ledger, and files the "(L301)" citation as a second such edge under
the stricter reading. No promotion ceremony was executed for
this row; tier is 0 as filed: authored here; verification
ceremonies belong to the area manager. On 2026-10-07 the
statement's "(L301)" gloss was marked refuted as stated and pointed
to its successor L558's part (ii), and its F-D2-1 provenance gloss
was corrected to say the ruling's text is not held; the mathematics
of the reviewed statement is unchanged. The proof page carries the
F-3 correction of the c = 1/2 anchor formula to floor((t - 1)/2). On
2026-10-07 the statement's supporting-data bound was corrected from
x_max(K) < 2^((K+1)q/p) to x_max(K) < 2^((K+1)q'/p') for c = p'/q', the
whole-row report's F-5 (the bare q collided with q = 3; L195 names the rate
p'/q', as the proof page's supporting-data section already does).

## Roadmap

- [x] Proved: the coupled per-K duty sweep under the F-D2-1 reading —
  c = 1/2 realizes the fixed-K climb base exactly at every traversed K
  (FAIL), c = 1 lands only on the shallow edge with survival
  satisfiable inside the forced alpha = 0 cone, c = 2 admits no
  coupled instantiation at all.
- [x] Evidence green: LTE closed forms to j = 200, exact traversals at
  every K in [4, 24], two interior points of the survival cone checked
  along the whole coupled sequence; quick = full, < 1 s.
- [x] Whole-row fresh-context verification charged to refute:
  refutation-failed at the pin frozen for the review of
  2026-07-27; findings F-1..F-5 textual only, none felling;
  keeper harness and graded report adopted under
  `evidence/verify/`; tier stays 0 through the L196
  tier-0 consumption edge under the audit's (e).
- [ ] Area-manager verification ceremony against the whole-row report;
  tier stands 0 as filed until then.

**Next:**

1. Nothing mathematical remains on this row: the c = 1 survival is
   deliberately satisfiability, and what validity would further cost
   is the sibling closure story (L246, refuted as stated, with
   successor L559; L247; L248), not this duty
   sweep's terrain.

## Research

Approaches and exploratory work concerning L198 are collected in
[[research/wall/wallb/d2_d3/coupled_perk_sweep_l198/_index|its research collection]].
