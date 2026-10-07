---
name: theory/wall/wallb/connector/L402_am3_arrival_lock
desc: |
  L402 (Theorem AM-3, the 3-adic arrival-mantissa lock): every
  arrival mantissa is word-determined mod 3^o(s), proved in-tree
  by the plus lane's affine transport and checked exhaustively.
  Open, not proved in this tree (author-recorded): past the
  threshold s* <= (1/(L3 - 1)) log2 y_0 (1.7095 is only its
  four-decimal floor) the mantissa equals the canonical
  representative in [1, 3^o(s)), the GRQ-3 widening, and the
  typing of the v3 wall as x2-x3 coset equidistribution. Map: T,
  plus lane, per L336's setting.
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
  OPEN (not proved in this tree; author-recorded, their derivation
  not held here): (ii) CANONICALIZATION: writing L3 = log2 3, past
  the explicit threshold s* <= (1/(L3 - 1)) log2 y_0, the arrival
  mantissa equals the canonical representative of its class in
  [1, 3^{o(s)}), deep arrivals canonicalizing first (the
  coefficient obeys the strict bracket
  1.7095 < 1/(L3 - 1) < 1.7096, so 1.7095 is its four-decimal
  floor, not an equality); with (ii), the infinite tail of any
  hypothetical deep-horn orbit would be 100% canonical, and riders
  of supercritical words would depart exactly at the canonical
  boundary (why finite censuses would be structurally blind to
  them). (iii) GRQ-3: the germ quantum widens from the single
  mantissa m' = m to the whole <3>-ray (recorded as verified
  exactly over 518,451 windows whose data are not held here).
  (iv) TYPING: with (ii), the deep-horn v3 residual is typed as
  x2-x3 COSET EQUIDISTRIBUTION -- not an
  effective-irrationality-measure question and not a
  word-statistics question. [map: T, plus lane;
  mantissa, headroom, and window conventions per L336's statement]
status: proved
tier: 0
depends_on:
  - L336
created: 2026-07-24T12:15:00Z
updated: 2026-10-07T22:21:06Z
---

# theory/wall/wallb/connector/L402_am3_arrival_lock

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L402_am3_arrival_lock/_proof|_proof]]: Proof of L402 clause (i), the word-determination lock: the plus
lane's affine transport 2^s y_s = 3^o(s) y_0 + K_W with K_W fixed
by the parity word, read mod 3^o(s). Clauses (ii)-(iv) are the
statement's open part and are not proved here.

[[theory/wall/wallb/connector/L402_am3_arrival_lock/evidence/_index|evidence/]]: Machine evidence for L402 (i): the word-determination
congruence -- 2^(s+v_s) m_s mod 3^o(s) constant on every realized
parity-word class -- checked exhaustively over all odd starts
3 <= x_0 < 60000 at s = 12 (--full: 3 <= x_0 < 400000, s = 12 and
16).

***

**Significance.** This claim's open part TYPES the anchored lane's residual.
The undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]] confines
all net anchor-ladder funding to the pre-repay legs, and its open door
[[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]]
asks whether a deep-cofinal orbit can recur that funding forever. Clause (i)
proves every arrival mantissa word-determined mod 3^o(s); the open clause (ii)
asserts that past an explicit, linear-in-log2 y_0 threshold every arrival
mantissa is the CANONICAL representative of its word-determined 3-adic class,
so that the question would not be about exotic mantissas (there would be none
in the tail) but about the equidistribution of the canonical <2>x<3> coset
walk -- and the open clause (iv) records the two instrument classes this would
retire
(irrationality-measure bounds; sign-blind word statistics), agreeing with the
ceiling knowledge recorded on that door.

**Statement notes (fidelity).** Clauses (ii)-(iv) are
author-recorded: their derivation and clause (iii)'s 518,451-window
data are not held in this repository, and the window verification
is recorded, not re-run here. The exact threshold coefficient is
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
region. Whether clause (ii) holds at the exact coefficient, or at any
particular rounding, depends on the derivation of the threshold,
which is not held in this repository. This filing corrects the
label's arithmetic; it does not re-derive the threshold. The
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
`evidence/main.py` walks every odd start 3 <= x_0 < 60000 for s = 12
shortcut steps (`--full`: 3 <= x_0 < 400000, s = 12 and 16), groups
stretches by parity word, and checks that 2^{s+v_s} m_s mod
3^{o(s)} is a single constant per word class (2048 realized
classes at the quick setting; exact integers; exit 0 = green;
seconds quick, under a minute full). Clauses (ii)-(iv) are
author-recorded; re-proving (ii) here means re-deriving the
canonicalization threshold against window data regenerated and
held in this repository -- the promotion path, deliberately not
claimed by this filing.

**Area frame.** [[theory/wall/_index|The wall chapter's typing claim for
the anchored residual: every arrival mantissa is word-determined,
and the open clauses (ii)-(iv), not proved in this tree, make it
canonical past an explicit threshold — so the open recurrence
question would be x2-x3 coset equidistribution, never exotic
mantissas, with two instrument classes retired]].

**Standing.** Clause (i) is proved in [_proof.md](_proof.md) from
the plus lane's affine transport: with y_k = x_k + 1, an odd step
gives 2 y_{k+1} = 3 y_k and an even step 2 y_{k+1} = y_k + 1, so
2^s y_s = 3^{o(s)} y_0 + K_W with K_W an integer determined by W
alone, and 2^{s+v_s} m_s = 2^s y_s == K_W (mod 3^{o(s)});
evidence/main.py checks the congruence exhaustively at the stated
ranges. Clauses (ii) CANONICALIZATION, (iii) GRQ-3 and (iv) TYPING
are author-recorded: their derivation and clause (iii)'s window
data are not held in this repository, so they stand in the
statement's OPEN part, not as conclusions; the row's status judges
clause (i) only. Recorded by the filing author (tier 0); never
promoted by its own filer. On 2026-10-07 the statement was
re-scoped to what this tree proves, moving (ii)-(iv) to its open
part.

## Roadmap

- [x] Clause (i), the word-determination lock, proved in
  [_proof.md](_proof.md) from the plus lane's affine transport and
  verified exhaustively in-tree at the stated ranges.
- [x] Clauses (ii)-(iv) held as the statement's open part,
  author-recorded and not proved in this tree; their derivation and
  clause (iii)'s 518,451-window data are not held here, and the
  window verification is recorded, not re-run.
- [x] Consumed: the
  [[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]]
  door cites this claim's open clause (iv) as the typing of its
  residual, not proved in this tree.
- [ ] The promotion path, deliberately not claimed by this filing:
  re-derive the canonicalization threshold (ii) against window data
  regenerated and held in this repository.

**Next:**
1. Re-derive clause (ii) in-tree against window data regenerated and
   held in this repository, moving the canonicalization and typing
   clauses onto this tree's own warrant.
