---
name: theory/wall/wallb/d4_d5/L255_f2_bar_verdict
desc: |
  L255 (f2 bar verdict): on realized fixed data of the (q, c) map
  the pole choice c is a COORDINATE of the data — recoverable
  one-step-linearly as c = 2^{e_0} v_1 - q v_0 and in aggregate as
  sign(2^E v_r - q^r v_0) — so no (v_0, word) tuple is realized at
  both signs, and every named residual-identity observable class
  (six classes) fails the flip-atom admission bar at leg (iii) or
  (iv). Proved; map: charter family.
tags: []
sources: []
id: L255
statement: |
  Charter family conventions (map M_{q,c}: odd v -> (q v + c)/2^e,
  e = nu_2(q v + c) >= 1, ORBIT letters; INTO-a anchoring where
  stated; s := c*a per L250). The flip-atom question — does any
  exact statement about FIXED integers conclude differently for
  c = +1 vs c = -1 on the SAME integer data, beyond congruence
  bookkeeping, forced one-bit skeleton, and localization signature —
  is answered NO for the residual-identity shape on every named
  observable class, under the five-leg admission bar and leg-(iii)
  protocol stated on the program page (L258). STRUCTURAL LEMMAS
  (exact, uncapped). F2-C (sign confinement free): |q v| >= 3 > |c|,
  so sign(q v + c) = sign(v) — the anchor a = sign(v_0) is PART of
  any fixed data. F2-R (reparametrization): the c-swap at fixed
  data is extensionally the s-swap; the negation involution mu
  (v -> -v, letters preserved) conjugates (q, c, a)-chains to
  (q, -c, -a)-chains and fixes s, so every intrinsic (mu-covariant)
  observable factors through (s, unsigned data). F2-D (determinacy,
  the row's center): on ANY realized r-step segment, c = 2^{e_0}
  v_1 - q v_0 (one step, LINEAR) and c = sign(2^E v_r - q^r v_0)
  (aggregate; rho > 0, the argument odd, never zero); on INTO-a
  chains s = sign(2^E - q^r |v_0|). COROLLARY: no tuple (v_0, word)
  is realized at both c — the pole choice is not a hidden variable
  of realized chain data, it is a coordinate of it. F2-S
  (first-letter separation): q v + 1 and q v - 1 are consecutive
  evens, so exactly one has nu_2 = 1 — the forced first letters at
  c and -c ALWAYS differ; same-word membership flips are decided at
  letter zero by pole geometry. M0-SPLIT: L252's identity
  rearranges to rho = s*(2^E - q^r |v_0|) — the unsigned residual
  magnitude is c-FREE word data; the entire c-dependence is the
  label s. THEOREM F2 (named-class NO). Each of the six named
  classes fails the bar with its killing leg named: f2-a
  residual-sign SGN = sign(rho - s*2^E) — bar-FAIL leg (iii)
  (T1+T3: mu-transport-exact, factors through (q, word, s),
  anchor-relative labeling of the L250 s-law genre; the only
  beyond-skeleton bit is a = sign(v_0)); f2-b residual-order RO —
  bar-FAIL leg (iii) (T2: the own slot is data-determined by F2-D;
  the flip lives on the counterfactual slot; order content c-free
  by M0-SPLIT); f2-c residual-congruence CONG_k(c; V) =
  [rho == -c q^r v_0 mod 2^k], domain k <= E — bar-FAIL leg (iv)
  (C2'a-genre congruence bookkeeping: at k <= E the own slot holds
  since rho + c q^r v_0 = s 2^E == 0 mod 2^k, the swapped slot
  fails for 2 <= k <= E since nu_2(2 q^r v_0) = 1; k > E neither
  claimed nor tested); f2-d realization membership REAL — bar-FAIL
  leg (iv) (the swapped slot dies at letter index 0 every time by
  F2-S; flip content = one-bit pole-separation skeleton plus the
  congruence tower); f2-e fenced point attainment ATT (wordless;
  step cap 200, value cap 2^100, verdicts REACHED/CYCLE/CAP, CAP
  rows fence data) — bar-FAIL leg (iii) (T3/regeneration: the
  c-swap regenerates the letter stream diverging at index 0; the
  flip is localization signature; census 678 flip pairs of 1026
  decided, 1974 fence pairs all at q in {5, 9}, q = 3 fully decided
  in range); f2-f point-coordinate PC_k(c; v) = [nu_2(q v + c) = k]
  — bar-FAIL legs (iii)+(iv) (exact reconstruction from
  depth-to-nearer-pole times the pole-ownership bit; the {1, >= 2}
  split is the one-bit skeleton). Valuation-reader absorption: rho
  is ODD on every chain, so the residual's 2-adic face is c-BLIND
  (nu_2(rho -+ 2^E) = 0 at both slots identically — no observable
  exists); its q-adic face is L252's P-C prong verbatim. FENCE
  (loud): a verdict on the SIX NAMED CLASSES under the
  intrinsicness (mu-covariance) hypothesis; enumeration caps q in
  {3, 5, 9}, r <= 4, letters <= 10 (1256 chains, per-cell counts
  equal to L252's table); sweeps odd |v| <= 999 plus 2^40/2^60-
  scale spot points; segment battery 4896 = 204 x 24 forced
  segments (starts: odd 3 <= |v_0| <= 201 both signs plus four
  large-scale starts; 204 excludes the units +-1). The lemmas are
  exact and uncapped; a fence-bounded not-found outside the named
  classes is a fence datum, never a non-existence datum. [map:
  charter family, INTO-a odd nonzero domain, ORBIT words]
status: proved
tier: 0
depends_on: [L250, L252]
created: 2026-07-24T03:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L255_f2_bar_verdict

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L255_f2_bar_verdict/_proof|_proof]]: Proof of L255: the structural lemmas F2-C/R/D/S and M0-SPLIT
(exact, uncapped), the six named-class kills with killing legs
named, the valuation-reader absorption, and Theorem F2 — on
realized fixed data the pole choice is a coordinate of the data,
so every named flip is counterfactual bookkeeping or a location
read.

[[theory/wall/wallb/d4_d5/L255_f2_bar_verdict/evidence/_index|evidence/]]: Machine evidence for L255: the 1256-chain enumeration with M0 and
the frozen per-cell table; F2-C/R/D/S and M0-SPLIT legs incl. the
4896-segment battery (204 starts x 24); the six class kills with
the 678/1026/1974 attainment census; the 144-window mechanical
gate. ~1.5 s both modes.

***

**Significance.** The first of the three shape post-mortems of the
flip-atom program (the program charge, five-leg admission bar, and
leg-(iii) T1/T2/T3 protocol are stated once on the program page,
[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]], and
bind here). The f2 shape asked whether the
residual-identity terrain of L252 carries pole-choice consumption
at fixed integers. The answer is structural: Lemma F2-D shows the
pole choice is recoverable from any realized segment — linearly
from one step — so it is a coordinate of realized data, and every
way to manufacture a flip either compares a realized read against
counterfactual bookkeeping (leg iv) or reads the point's location
relative to the two poles (leg iii). The determinacy framing and
its kill application are this row's contribution; the corollary
fact itself is entailed by F2-S with recoveries via the step
equation and L252's M0 — a provenance bracket carried on every
F2-D citation (an independent absorption review confirmed the
corollary not-new at theorem grade while crediting the
coordinate/determinacy framing as genuinely new).

**Conventions.** The door-5 conventions block and order-coupling
line are stated once on L206 and bind here; s = c*a and the
anchor-product conventions are L250's; the exact identity M0 is
L252's. Verdict words are spelled in full: bar-PASS / bar-FAIL(leg).

**Order-coupling compliance.** No congruence coordinate enters any
certificate anywhere on this row (no certificates exist); f2-c is
classified AGAINST the order-coupling line and dies there; the
order-side classes die by M0-SPLIT's factorization, which is order
arithmetic, not congruence stacking.

**Scope and fences (loud).** The verdict is a NAMED-CLASS no under
the intrinsicness hypothesis — the residual outside the six classes
is OPEN, probed by the sibling shape verdicts
([[theory/wall/wallb/d4_d5/L256_f1_bar_verdict/_index|L256]],
[[theory/wall/wallb/d4_d5/L257_f3_bar_verdict/_index|L257]]) and
priced on the program page. Enumeration and sweep caps as in the
statement. The attainment census's 1974 fence pairs (CAP verdicts)
are fence data, excluded from flip claims, and lie entirely at
q in {5, 9}: q = 3 is fully decided in range with zero CAP
verdicts. The segment battery's start count is 204 — the odd values
3 <= |v_0| <= 201 both signs plus four large-scale starts,
EXCLUDING the units +-1 (the count 4896 = 204 x 24 pins the recipe;
a prior prose print was loose by the two unit starts, corrected
here as primary).

**BS-3 floor compliance.** No class resolves beyond (shell, phase)
in a consuming direction: the two classes with genuine
beyond-skeleton resolution carry it in the anchor bit a = sign(v_0)
(one bit) or in depth-to-nearer-pole (location data). The BS-3
fence (the atlas floor: candidates need MORE than (shell, phase)
resolution) remains the floor any successor candidate must clear.

**Mechanical gate.** No class emits certificates. Per the gate's
rule for non-certificate candidates, this row's independent
T-window evaluator is cross-checked against the canonical window
evaluator maintained in L167's evidence (runtime import from its
committed home — cited, never copied, per the custody rule) on 144
overlapping windows: exact match on odd counts, increment vectors
over three affine forms, and boundary classes mod 2^8.

**What would refute this row.** (1) An exact observable inside a
named class flipping with both sides realized at fixed (integers,
word) — by F2-D this would exhibit a chain violating L252's M0
itself. (2) A named exact observable outside the six classes (or
violating intrinsicness other than by label hard-coding) passing
all five legs — exactly the open residual the sibling shapes probe;
nothing here forecloses it. (3) A failure of any machine leg on
re-run of this folder's evidence.

**Area frame.** [[theory/wall/_index|The wall chapter's coordinate exposure
for the f2 shape: the pole choice is recoverable one-step-linearly
from any realized segment, so no fixed (v_0, word) data realizes both
signs and all six named residual-identity classes fail the admission
bar — a named-class no, with the outside-the-classes residual held
open rather than overstated]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The prior corpus carried this claim at its
highest non-kernel scrutiny tier after an independent fresh-context
adversarial verification: the verifier's own backward tree matched
the 12-cell counts exactly; both F2-D recovery forms were re-run on
all 4896 forced segments; and a decided-pair count difference
against the verifier's own attainment sweep was reconciled as
different predicates, not an error. The one finding was cosmetic
(the segment-battery start-count prose, corrected above as
primary). The refutation attempt failed. No tier transfers: the
machine evidence of this folder re-establishes every load-bearing
numeric from scratch on this tree. In-cluster inputs:
[[theory/wall/wallb/d4_d5/L250_anchor_product_law/_index|L250]] (s-law,
anchor-product convention),
[[theory/wall/wallb/d4_d5/L252_margin_residual_identity/_index|L252]] (the
M0 identity). Cited in prose, outside this cluster: L234 (open-face
framing), the BS-3 atlas fence; the program page
[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]]
carries the shared preamble. No tiered mathematical input is
consumed by the
verdict itself.

## Roadmap

- [x] Proved: the structural lemmas F2-C/R/D/S and M0-SPLIT (exact,
  uncapped) and Theorem F2 — all six named classes fail the
  admission bar with killing legs named; the pole choice is a
  coordinate of realized data.
- [x] Evidence green: 1256-chain enumeration matching L252's per-cell
  table, both F2-D recovery forms on all 4896 forced segments, the
  678/1026/1974 attainment census, and the 144-window mechanical
  gate.
- [x] Provenance bracket carried: the F2-D corollary is not-new at
  theorem grade (entailed by F2-S plus the step equation and M0);
  the coordinate/determinacy framing is this row's contribution.
- [ ]
  [[research/wall/wallb/d4_d5/f2_bar_verdict_l255/doors/outside_named_classes/_index|outside_named_classes]]
  open: exact observables beyond the six named classes (or non-intrinsic short
  of label hard-coding) are not foreclosed — priced jointly on the program page
  (L258), probed by the sibling verdicts L256/L257.
- [ ] Tier 0: author-recorded; the prior corpus's adversarial
  verification does not transfer, so the tier must be re-earned on
  this tree before the claim goes load-bearing.

**Next:**

1. Any candidate on the open residual must clear the exact lemmas
   first — F2-D forces a surviving flip onto non-realized
   evaluations — and the BS-3 floor (more than (shell, phase)
   resolution).
2. Independent fresh-context verification to re-earn the tier; the
   recorded attack surfaces are the 12-cell counts, the F2-D
   recovery forms, and the attainment-census predicates.
3. Decide the 1974 CAP fence pairs at q in {5, 9} if the census is
   ever pushed — q = 3 is already fully decided in range.

## Research

Approaches and exploratory work concerning L255 are collected in
[[research/wall/wallb/d4_d5/f2_bar_verdict_l255/_index|its research collection]].
