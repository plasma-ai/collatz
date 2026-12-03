---
name: theory/wall/wallb/connector/L402_am3_arrival_lock
desc: |
  L402 (Theorem AM-3, the 3-adic arrival-mantissa lock): every
  arrival mantissa is word-determined mod 3^o(s), proved in-tree
  by the plus lane's affine transport and checked exhaustively;
  and past the index (1/(L3 - 1)) log2 y_0, at the exact
  coefficient, the mantissa is the canonical representative of its
  class in [1, 3^o(s)), proved in-tree because an even step
  multiplies y = x + 1 by at most 2/3. Open, not proved in this
  tree (author-recorded): the GRQ-3 widening, and the reading of
  the v3 wall as x2-x3 coset equidistribution. Map: T, plus lane,
  per L336's setting.
tags: []
sources: []
id: L402
statement: |
  Setting as in L336 (the shortcut map T on the plus lane;
  v(x) = v_2(x + 1) at odd x; y := x + 1 = 2^v m with m odd the
  MANTISSA). For an orbit stretch x_0, ..., x_s with parity word W
  (length s, o(s) = number of odd steps), write v_s = v(x_s) and
  m_s = (x_s + 1)/2^{v_s} for the mantissa at index s.
  (i) WORD-DETERMINATION (the lock): there is a word constant
  C_W(s), a function of W alone, with
  m_s == 2^{-(s + v_s)} C_W(s) (mod 3^{o(s)}) for EVERY odd start
  x_0 realizing W -- equivalently, 2^{s + v_s} m_s mod 3^{o(s)} is
  constant on the word class.
  (ii) CANONICALIZATION: write L3 = log2 3 and y_0 = x_0 + 1. For
  every positive start x_0 and every index s with
  (L3 - 1) s + (2 - L3) o(s) + v_s > log2 y_0, the mantissa has
  1 <= m_s < 3^{o(s)}: it is the canonical representative in
  [1, 3^{o(s)}) of its class of (i). In particular this holds for
  every s > (1/(L3 - 1)) log2 y_0, so the threshold s* is at most
  (1/(L3 - 1)) log2 y_0 at the exact coefficient (which obeys the
  strict bracket 1.7095 < 1/(L3 - 1) < 1.7096), and by the term v_s
  deep arrivals canonicalize first. So every mantissa in the tail
  of every positive orbit is canonical.
  OPEN (not proved in this tree; author-recorded, their derivation
  not held here): the sentence recorded with (ii) that riders of
  supercritical words depart exactly at the canonical boundary (why
  finite censuses would be structurally blind to them). (iii)
  GRQ-3: the germ quantum widens from the single mantissa m' = m to
  the whole <3>-ray (recorded as verified exactly over 518,451
  windows whose data are not held here). (iv) TYPING: given (ii),
  the deep-horn v3 residual is read as x2-x3 COSET
  EQUIDISTRIBUTION -- not an effective-irrationality-measure
  question and not a word-statistics question; this is a reading
  of the residual, not a statement with a proof. [map: T, plus
  lane; mantissa, headroom, and window conventions per L336's
  statement]
status: proved
tier: 0
depends_on:
  - L336
created: 2026-07-24T12:15:00Z
updated: 2026-12-02T21:29:29Z
---

# theory/wall/wallb/connector/L402_am3_arrival_lock

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L402_am3_arrival_lock/_proof|_proof]]: Proof of L402 clauses (i) and (ii). The word-determination lock:
the plus lane's affine transport 2^s y_s = 3^o(s) y_0 + K_W with
K_W fixed by the parity word, read mod 3^o(s). Canonicalization:
an even step multiplies y = x + 1 by at most 2/3, so the mantissa
is below 3^o(s) from the index log2(y_0)/(log2 3 - 1) on. Clauses
(iii) and (iv) are the statement's open part and are not proved
here.

[[theory/wall/wallb/connector/L402_am3_arrival_lock/evidence/_index|evidence/]]: Machine evidence for L402 (i) and (ii). The word-determination
congruence -- 2^(s+v_s) m_s mod 3^o(s) constant on every realized
parity-word class -- checked exhaustively over all odd starts
3 <= x_0 < 400000 at s = 12 and 16 (--quick: 3 <= x_0 < 60000,
s = 12). The canonicalization -- the bound on y_s, the mantissa
below 3^o(s) under the condition of the proof, and no mantissa at
or above 3^o(s) past the threshold -- at every index up to 64 of
every odd start below 100000 (--quick: below 10000).

***

**Significance.** This claim TYPES the anchored lane's residual: clause (ii)
proves the canonical tail, and the open clause (iv) reads the residual from it.
The undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]] confines
all net anchor-ladder funding to the pre-repay legs, and its open door
[[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]]
asks whether a deep-cofinal orbit can recur that funding forever. Clause (i)
proves every arrival mantissa word-determined mod 3^o(s); clause (ii)
proves that past an explicit, linear-in-log2 y_0 threshold every arrival
mantissa is the CANONICAL representative of its word-determined 3-adic class,
so that the question is not about exotic mantissas (there are none
in the tail) but about the equidistribution of the canonical <2>x<3> coset
walk -- and the open clause (iv) records the two instrument classes this would
retire
(irrationality-measure bounds; sign-blind word statistics), agreeing with the
ceiling knowledge recorded on that door.

**Statement notes (fidelity).** Clause (ii) is proved in section 4
of the proof page. Clauses (iii) and (iv), and the sentence on riders
of supercritical words, are author-recorded: their derivation and
clause (iii)'s 518,451-window data are not held in this repository,
and the window verification is recorded, not re-run here. The exact
threshold coefficient is
1/(L3 - 1), with L3 = log2 3.
[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_index|L546(a)]]
certifies the strict bracket 1.7095 < 1/(L3 - 1) < 1.7096, and
[[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544(c)]]
records the same reading for the AM-9 complexity-floor slope; the
bracket is unconditional integer arithmetic, so nothing here spends a
certified margin under L544(e)'s standing rider. The decimal label
1.7095 is therefore the coefficient's four-decimal floor, not an
equality.
Because clause (ii) places that label in the upper bound
s* <= c log2 y_0, replacing c by its downward rounding is the unsafe
direction: it would claim canonicalization on a strictly larger
region. Clause (ii) holds at the exact coefficient: section 4 of the
proof page derives the threshold, and the statement names no
rounding. The
coefficient is the same one named for the AM-9 complexity-floor
slope; the coincidence is structural (both are the supercritical
word-supply rate) and is recorded on the v3 door's frontier
paragraph. The same rate is met on the cycle-kill fronts:
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116(C)'s residual window
after any total tower kill has lower edge K > 1.7095 m, the sole
m-growing floor in the SdW range anatomy]], and
[[theory/g1_tower/L379_break_rewrite_dissolved/break_ledger|L379's break
ledger carries the twin mean-depth floor D/W > 1/(L3 - 1), with its
certified 41/24 downward rounding]] — naming edges only, consuming
nothing here.

**How to verify.** Clause (i) is exhaustively checkable:
`evidence/main.py` walks every odd start 3 <= x_0 < 400000 for
s = 12 and 16 shortcut steps (`--quick`: 3 <= x_0 < 60000,
s = 12), groups stretches by parity word, and checks that
2^{s+v_s} m_s mod 3^{o(s)} is a single constant per word class
(2048 realized classes at s = 12; exact integers; exit 0 = green;
under a minute by default, seconds with `--quick`). Clause (ii) is
checked by the same program at every index up to 64 of every odd
start below 100000 (10000 with `--quick`): the bound (8) of the
proof page, the implication from its condition (9), and that every
index with a mantissa at or above 3^{o(s)} lies below the
threshold. Clauses (iii) and (iv) are author-recorded.

**Area frame.** [[theory/wall/_index|The wall chapter's typing claim for
the anchored residual: every arrival mantissa is word-determined
and, past an explicit threshold, canonical; the open clause (iv),
not proved in this tree, then reads the open recurrence question as
x2-x3 coset equidistribution, never exotic mantissas, with two
instrument classes retired]].

**Standing.** Clause (i) is proved in [_proof.md](_proof.md) from
the plus lane's affine transport: with y_k = x_k + 1, an odd step
gives 2 y_{k+1} = 3 y_k and an even step 2 y_{k+1} = y_k + 1, so
2^s y_s = 3^{o(s)} y_0 + K_W with K_W an integer determined by W
alone, and 2^{s+v_s} m_s = 2^s y_s == K_W (mod 3^{o(s)});
evidence/main.py checks the congruence exhaustively at the stated
ranges. Clause (ii) is proved in section 4 of
[_proof.md](_proof.md): at an even step y >= 3, so the step
multiplies y by at most 2/3; hence
y_s <= (3/2)^{o(s)} (2/3)^{s - o(s)} y_0, and m_s = y_s / 2^{v_s}.
It was derived on 2 December 2026 by Claude Fable 5.2. The same
argument was found on the same day, separately, in a study run with
a Claude Opus model; the two derivations are the same two lines.
They are independent as sessions and not by model family, and no
review is filed. Clause (iii) GRQ-3, clause (iv) TYPING and the
sentence on riders of supercritical words are author-recorded:
their derivation and clause (iii)'s window data are not held in
this repository, so they stand in the statement's OPEN part, not as
conclusions; the row's status judges clauses (i) and (ii) only.
Clause (iv) is a reading of the residual given (ii), not a
statement with a proof. Recorded at tier 0; never promoted by its
own filer.

**Disclosure.** Reviews filed on other claims read this card while
clause (ii) stood in the statement's open part. Clause (ii) now
stands in the proved part, in a sharper form: the condition
(L3 - 1) s + (2 - L3) o(s) + v_s > log2 y_0, of which the threshold
at the exact coefficient 1/(L3 - 1) is the case o(s) = v_s = 0.
The sentence on riders of supercritical words, which was recorded
inside clause (ii), stays in the open part, as does clause (iii).
Clause (iv) is as it was, and now says that it is a reading.

## Roadmap

- [x] Clause (i), the word-determination lock, proved in
  [_proof.md](_proof.md) from the plus lane's affine transport and
  verified exhaustively in-tree at the stated ranges.
- [x] Clause (ii), the canonicalization, proved in
  [_proof.md](_proof.md), section 4, at the exact coefficient, and
  checked in-tree at the stated ranges.
- [x] Clauses (iii) and (iv) and the sentence on riders of
  supercritical words held as the statement's open part,
  author-recorded and not proved in this tree; their derivation and
  clause (iii)'s 518,451-window data are not held here, and the
  window verification is recorded, not re-run.
- [x] Consumed: the
  [[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]]
  door cites this claim's open clause (iv) as the typing of its
  residual, not proved in this tree.
- [ ] Clause (iii): regenerate the window data in this repository
  and derive GRQ-3 against them.
- [ ] The sentence on riders of supercritical words: derive it from
  clause (ii) or record why it fails.

**Next:**
1. Regenerate the window data of clause (iii) in this repository
   and derive GRQ-3, moving it onto this tree's own warrant.
2. Derive or refute the sentence that riders of supercritical words
   depart exactly at the canonical boundary.
