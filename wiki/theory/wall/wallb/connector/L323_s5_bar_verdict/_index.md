---
name: theory/wall/wallb/connector/L323_s5_bar_verdict
desc: |
  L323 (the s5 bar verdict): the two-germ pair s5 = R_A1 +
  beta_7 D3_7 is admitted on the corridor lane. The +7 anchor
  response takes 0 and 2K at the same (t, K) (two-face theorem,
  with a same-(t, K) class-exit pair whose fixed-atom data and
  shift-1 responses are identical), the jump-side +7 reads are
  pinned constants, and the coordinate's gain is absorbed for
  every beta_7 <= 5/272 (27/17 exact; 3^17 < 2^27). Open program
  result; map: T.
tags: []
sources: []
id: L323
statement: |
  Setting (the shortcut map T; the shared tools package fixes the
  definitions): T(x) = (3x + 1)/2 at odd x, x/2 at even x; q = 3
  committed domain, plus sign. For an integer shift s >= 1 the
  shift-s order germ is
  D3_s(x) := max_{k >= 0} (3 v_2(T^k(x) + s) - 2k) (the sup is
  attained: Lemma V1's certified stopping rule, resting on
  3^19 < 2^31, decides it by integer comparison with no Collatz
  assumption); D3 := D3_1, L3 := log2 3, and
  R_A1(x) := log2 x + (5/24) D3(x) is the lane's first-germ signed
  order instrument (bare row content of the corridor bar terrain).
  The shape under verdict is the two-germ pair

  s5(x) = R_A1(x) + beta_7 D3_7(x),

  beta_7 rational, its sign c-dependent by design (the +7 shift on
  3n + 1 transports to -7 on 3n - 1; the transport is cited, not
  re-proved). The CLIMB ANCHOR FAMILY is x_0 = 2^t m - 1 with
  m = 2w + 1 odd and parity word 1^K (so x_j = 2^{t-j} 3^j m - 1),
  t >= K + 8 throughout; an instrument's ANCHOR RESPONSE is its
  increment over the K-window. Every +7 window read below the
  exhaustion slot is pinned (v_2(x_j + 7) = 1 for j <= t - 2), and
  on this family Delta D3_7 = min(D3_7(x_K) - 3, 2K).

  VERDICT (open program result): s5 is admitted — its new
  coordinate is non-constant on the realized anchor family in a
  way no fixed finite observable menu of the forms TQ7(c) pins
  reproduces, while the coordinate's climb gain is absorbed
  throughout the certified window 0 < beta_7 <= 5/272 — by the
  following proved components.

  (Lemma TQ7a, the exhaustion read.) For t >= 2,
  v_2(x_{t-1} + 7) = 1 + v_2(3^{t-2} m + 1): the read at the one
  window slot with v_2(x + 1) = 1 is m-dependent and unbounded
  over w at fixed t, while every earlier window read is pinned = 1.

  (THEOREM TQ7, the two-face anchor response.)
  (a) DEEP FACE, unconditional: for every (K, t) with t >= K + 8,
  every m in the class m == -3^{-(t-2)} mod 2^{v_ex} with
  v_ex = ceil((2t - 2)/3) has exhaustion term
  3 (1 + v_2(3^{t-2} m + 1)) - 2 (t - 1 - K) >= 2K + 3 inside
  D3_7(x_K), hence D3_7(x_K) >= 2K + 3 and Delta D3_7 = 2K
  EXACTLY — saturation needs no tail control.
  (b) GENERIC FACE, exact on the committed grids: on the anchor
  grid t in {31, 61, 121, 181, 241} x w in
  {0, 1, 2, 5, 17, 2^40 + 3} at K = t//2 (30 members, to ~2^283)
  and on the deep grid K in {2, 4, 8} with t to 600 (members to
  ~2^600), D3_7(x_K) = 3 and Delta D3_7 = 0 EXACTLY, every value a
  certified sup.
  (c) CLASS-EXIT PAIR: at (K, t) = (4, 300) there are two members
  — the generic m = 3 and a lift of the deep-face class — with
  identical reads on every fixed linear nu_2-form c x + a with
  a = c or v_2(a - c) < t - K at both window endpoints (on both
  members x_0 == -1 mod 2^t and x_K == -1 mod 2^{t-K}, so such a
  form's read is pinned by its coefficients and (t, K); a form with
  a != c and v_2(a - c) >= t - K can separate the pair), identical
  shift-1 responses Delta D3 = -3K, and +7 responses 0 versus 2K.
  Increment-vector constancy over any fixed finite observable set
  U of such forms therefore FAILS on the anchor family, and no
  coefficient family (alpha, beta, gamma) over any such U
  reproduces both s5 responses (the standing kill's constancy and
  linear-realization hypotheses — bare row L167 — both fail for
  s5's class on such U).

  (Lemma JP, the jump pins.) The JUMP_X odd pre-image
  z = (2^{t+1} w~ - 1)/3 satisfies z + 7 = 4 (2^{t-1} w~ + 5)/3
  with odd inner factor, so v_2(z + 7) = 2 IDENTICALLY for
  t >= 2; even points read v_2(x + 7) = 0. The jump window
  identities close: D3_7(x_0) = max(0, 8 - 2K, D3_7(x_K) - 2K) on
  JUMP_X and D3_7(x_0) = max(0, D3_7(x_K) - 2K) on JUMP_X1. The
  jump-side +7 reads are pinned constants: the non-constancy that
  escapes the kill lives on the climb family itself.

  (Lemma AB, the absorption window.) The total anchor response is
  the first germ's committed response plus beta_7 {0, 2K} (faces
  (b)/(a)). For 0 < beta_7 <= 5/272 the deep-face response is
  <= K (L3 - 13/8 + 5/136) + eps = K (L3 - 27/17) + eps, with the
  per-member climb correction eps = log2(1 + (1 - (2/3)^K)/x_0) > 0
  and K (L3 - 27/17) < 0 by the exact identity 13/8 - 5/136 = 27/17
  and the certificate 3^17 < 2^27; the generic face is the first
  germ's committed negative response (certificate 3^8 < 2^13).
  End-to-end signs are certified at beta_7 = 5/272 by exponent-816
  integer power comparisons on realized members of both faces. The
  control beta_7 = 1/2 fails: it needs L3 < 5/8 and 3^8 > 2^5 kills
  it.

  (Kill-only budget.) On every anchor-climb window the +7 reads
  are pinned = 1 and |Delta D3_7| <= 2K, so at beta_7 = 5/272 the
  s5 window ledger sits within (5/136) K of R_A1's — the
  excursion-terrain kill-only gate of the corridor lane does not
  fire on s5.

  Admission is not validity: no descent or delta-validity claim is
  made for s5 and no certificate is emitted; the deep face is a
  measure-2^{-v_ex} 2-adic class per (t, K) (constructive
  membership, no density or recurrence claim on orbits); D3_7
  finiteness is certified only per evaluated member. [map: T,
  q = 3 committed domain]
status: open
depends_on: []
created: 2026-07-23T23:50:00Z
updated: 2026-10-07T20:42:36Z
---

# theory/wall/wallb/connector/L323_s5_bar_verdict

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L323_s5_bar_verdict/_proof|_proof]]: Proofs of L323's components: the D3_7 recursion and window pins
by two lines of 2-adic arithmetic, the certified evaluator V1 by
a decaying-ceiling argument on 3^19 < 2^31, the exhaustion read
TQ7a by one factorization, the deep face by engineering the
exhaustion term past the response cap, the class-exit pair by
the mod-2^t pinning of every fixed form, the jump pins JP by one
more factorization, and absorption AB by the exact identity
13/8 - 5/136 = 27/17 with 3^17 < 2^27.

[[theory/wall/wallb/connector/L323_s5_bar_verdict/evidence/_index|evidence/]]: Machine evidence for L323: the margin and window certificates,
the certified shift-7 evaluator with its executed falsifier, the
exhaustion closed form with shift-5 and perturbation controls,
both TQ7 faces on the full grids (members to ~2^600), the
class-exit pair probe-for-probe, the jump pins, the exponent-816
absorption signs double-routed, and the kill-only budget. Exact
integer arithmetic; ~0.15 s --quick, ~0.2 s full; exit 0 =
green.

***

**Significance.** The corridor lane's admission discipline is
kill-first: a candidate signed order instrument earns theory only by
first exhibiting, in exact arithmetic, that it escapes the standing
kill — the increment-vector constancy that walls every instrument
reading a fixed finite menu of linear nu_2-forms (bare row L167) —
and that its new coordinate's climb gain is absorbed rather than
merely postulated away. This row is that exhibit for s5, the second
instrument through the lane's bar after the first germ R_A1 and the
first whose data signature is the door's named object: a
sign-dependent shift set. The two-face theorem TQ7 resolves what a
tail-quiet recession analog at the -7 shift would have to be — not
a universal law but a constructive dichotomy: tail-quiet is the
generic face, its failure locus is an explicit 2-adic class, and the
failure is exactly the sign-reading. The class-exit pair makes the
escape visible in the arithmetic of a single (t, K) cell. Theory on
s5 proper begins with the connector-lane pre-payment ledger
([[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]]).

**Conventions.** The map is the shortcut T (the shared tools package
fixes charter C, shortcut T, and Syracuse; step counts are never
compared across maps). The domain constant q = 3 marks the committed
domain of the admission-bar lane. Depth at shift s is v_2(x + s);
the first-germ objects D3, pd, and the instrument R_A1 =
log2 x + (5/24) D3 are the committed stack of the corridor bar
terrain, cited in prose and re-evaluated exactly in evidence. The
absorption lemma is labeled AB on this page, keeping the name AW for
the anchored depth law
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]
of the same lane. Every sign verdict on this page is an exact
integer power comparison; decimal displays are never load-bearing.
Machine values quoted in prose are transcribed verbatim from the
evidence output, never paraphrased — the discipline that keeps
display slips out of statements.

**Scope.** The verdict quantifies over the climb anchor family and
the two jump families only — the lane's realized admission terrain —
with responses computed symbolically in (t, w) where the pins allow
and as certified sups on grids reaching ~2^600 elsewhere. TQ7(b) is
a grid statement: the generic face's exactness is certified on the
committed grids, member by member, not claimed for all generic m.
The deep face (a) is a theorem for every class member at every
admissible (t, K). The pair in (c) is one realized cell; its force
is categorical (a single pair defeats every fixed-finite-U
representation whose forms TQ7(c) pins, at once). Lemma AB
certifies absorption of the +7 coordinate's gain against the first
germ's committed response; it prices no orbit and moves no validity
question.

**Area frame.** [[theory/wall/_index|The wall chapter's admission
discipline run kill-first: the s5 instrument earns its seat by
exhibiting, in exact arithmetic, escape from the standing
increment-constancy kill and absorption of its climb gain — what is
admitted is an instrument, never a theorem about orbits, with the
theory program and the two-face spectrum held open as doors]].

**Standing.** Open. The proved components — V1, TQ7a, TQ7, JP, AB, and the
kill-only budget — are rewritten in full on
[[theory/wall/wallb/connector/L323_s5_bar_verdict/_proof|_proof]]; the row itself stays
an open program result: what is admitted is an instrument, not a theorem about
orbits, and the program it opens (descent, validity, connector re-acquisition)
is the content of the
[[research/wall/wallb/connector/s5_bar_verdict_l323/doors/s5_theory/_index|s5_theory]]
door. The two-face spectrum question — what lives strictly between the faces —
is the
[[research/wall/wallb/connector/s5_bar_verdict_l323/doors/tq7_intermediate_face/_index|tq7_intermediate_face]]
door. Machine evidence re-derives every load-bearing numeric fresh: the
certified evaluator with its executed falsifier, the exhaustion closed form with
shift-5 and perturbation controls, both faces on the full grids, the class-exit
pair probe-for-probe, the jump pins with the refuted draft pin exhibited
failing, the absorption signs at exponent 816 double-routed, and the kill-only
budget. On 2026-10-07 the statement's TQ7(c) was corrected from identical reads
on every fixed linear nu_2-form (both members == -1 mod 2^t at both endpoints)
to identical reads on the forms c x + a with a = c or v_2(a - c) < t - K, since
x_K is == -1 mod 2^{t-K} only and x + 1 + 2^296 reads 298 versus 299 at x_K,
with its no-fixed-finite-U consequence, the verdict's menu clause, this page's
Scope sentence and _proof.md's TQ7(c) restricted to such forms (source:
_proof.md TQ7(c) item 1). On 2026-10-07 the statement's Lemma AB deep-face
bound was corrected from <= K (L3 - 27/17) < 0 to <= K (L3 - 27/17) + eps with
the per-member correction eps = log2(1 + (1 - (2/3)^K)/x_0) > 0, its sign
resting on the per-member exponent-816 certificates (source: _proof.md Lemma
AB). On 2026-10-07 _proof.md's preliminaries were corrected from D3_s never
falling faster than 2 per step to the one-sided bound
D3_s(x_K) <= D3_s(x_0) + 2K, the anchor family's lower bound
Delta D3_7 >= 0 coming from the response formula, and the kill-only budget's
citation likewise (source: the one-step recursion).

## Roadmap

- [x] Admission delivered: the +7 coordinate escapes the standing
  kill (TQ7's two faces and the class-exit pair) and its climb gain
  is absorbed throughout 0 < beta_7 <= 5/272; the proved components
  V1, TQ7a, TQ7, JP, AB, and the kill-only budget are rewritten in
  full on
  [[theory/wall/wallb/connector/L323_s5_bar_verdict/_proof|_proof]].
- [x] Machine evidence green — every load-bearing numeric re-derived
  fresh, grids to ~2^600, the absorption signs at exponent 816
  double-routed.
- [x] The first theory act on s5 is filed:
  [[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]].
- [ ] The s5 theory program — descent, delta-validity, connector
  re-acquisition:
  [[research/wall/wallb/connector/s5_bar_verdict_l323/doors/s5_theory/_index|s5_theory]].
- [ ] The spectrum strictly between TQ7's faces — the graded staircase:
  [[research/wall/wallb/connector/s5_bar_verdict_l323/doors/tq7_intermediate_face/_index|tq7_intermediate_face]].

**Next:**
1. Continue the s5_theory lane past the pre-payment ledger: descent
   or delta-validity statements, and whether the shift-7 channel
   reads the corridor's realized cells in a way the first germ
   provably cannot; the door closes downward if a
   constancy-restoring representation of s5's class lands.
2. Pin the intermediate face's tail slots — the per-class response
   bound rides the exhaustion slot alone, so no full-spectrum claim
   exists yet.

## Research

Approaches and exploratory work concerning L323 are collected in
[[research/wall/wallb/connector/s5_bar_verdict_l323/_index|its research collection]].
