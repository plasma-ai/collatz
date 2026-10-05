---
name: theory/g1_tower/L426_sqrt_recycling_cost
desc: |
  L426 (sqrt-height cost law for u = 1 recycling): below the corpus
  fences, every u = 1 mantissa return with window floor X_f
  satisfies both the SQ leg (O above ~sqrt(X_f)/11.4165) and the
  PW leg (O*E > 2^F ln2/57), hence window length N > c*sqrt(X_f)
  with c in [0.11, 0.22] — u = 1 recycling costs a
  square-root-of-height window. Open composition claim on the two
  proved u = 1 rows; the
  AM-GM join and the c pin are the gaps. Map: T.
tags: []
sources: []
id: L426
statement: |
  Below the corpus fences (O < q_217 ~ 1.31e106; X_f within the
  kappa = 57 horizon ~2.2e214), every u = 1 mantissa return of a
  positive T-orbit with window floor X_f — G1 tower currency: odd x,
  y = x + 1, d = v_2(y), m = y/2^d; window A -> B with N steps, O
  odd, E = N - O even, u = m_B/m_A — satisfies BOTH the SQ leg
  O > sqrt((X_f + 1) - 1.443)/11.4165 (THEOREM SQ of L377, in its
  O-threshold form) and the PW leg O*E > 2^F * ln2/57 at floor 2^F
  (L376's exact coverage law; kappa = 57 integer-optimal), hence
  window length N = O + E > c*sqrt(X_f) with c in [0.11, 0.22]:
  u = 1 recycling costs square-root-of-height window length. The two
  kill regions are complementary in E at fixed O; AM-GM gives
  N > 2*sqrt(O*E) > 0.2205*2^{F/2} in the E-form, ~0.11 in the
  N+2-form. COROLLARY: THEOREM GU's zero census at floor 2^88 below
  O = 10^12 (L377) is a theorem consequence, not a bare scan — the
  law covers all O <= 1.541e12 there, and the realized 485-row
  minimum at 2^71 sits ~17x above threshold. u = 1 only; above the
  fences only GU's fixed 2^88/10^12 leg persists. [map: T]
status: open
depends_on: [L376, L377]
created: 2026-07-23T23:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L426_sqrt_recycling_cost

[[theory/g1_tower/_index|..]]

***

## Significance

The cost law is the u = 1 lane's synthesis row: it composes
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] (the PW coverage leg, kappa = 57)
and [[theory/g1_tower/L377_u1_residual_collapse/_index|L377]] (THEOREM SQ in its
honest O-threshold form, THEOREM GU) into a single price — any u = 1
mantissa return below the fences needs a window at least on the order
of the square root of its floor height. It upgrades L377's 2^88 zero
census from a scan fact to a theorem consequence, and it is the u = 1
input the recycling funnel (L427) consumes.

## How to verify

Both legs are proved on their home claims; what this row adds is the
join. Check that the SQ and PW kill regions are complementary in E at
fixed O below the fences, then the AM-GM step N = O + E >=
2*sqrt(O*E) against the PW product bound, and the numeric enclosures
2*sqrt(ln2/57) > 0.2205 and the N+2-form constant ~0.11 — exact
one-line arithmetic from the home claims' certified constants; the
join itself is prose.

## Current standing

Open. This is a composition claim: both inputs are proved claims of
this area, but the AM-GM join is this row's own glue and has had no
adversarial pass as one statement. The constant c is not yet pinned:
the E-form and the N+2-form of the hyperbola differ by ~2x
(0.2205 vs ~0.11), and any consumer must take c from ONE named form —
the statement carries the bracket [0.11, 0.22] until the pin is
ruled. Both gaps and the shape of the proof are doored at
[doors/c_pin_and_join](../../../research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join/_index.md) — the row's
one promotion path. The row carries no evidence subtree of its own,
deliberately: every consumed constant is machine-checked on its home
claim, and the row's own content (the covering split and the AM-GM
line) is prose-auditable one-line arithmetic; an evidence directory
would re-run other claims' warrants and warrant nothing new. The
corollary reading of the 2^88 census and the O <= 1.541e12
coverage bound follow by the same one-line arithmetic from L377's
certified constants.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this row
inside the return-side collapse: the u = 1 channel's
square-root-of-height price, composed from the L376/L377 legs and
consumed by the recycling funnel as its u = 1 input]].

## Roadmap

- [x] Both legs proved on their home claims (L376's PW coverage law;
  L377's THEOREM SQ in O-threshold form and THEOREM GU); every
  consumed constant machine-checked there.
- [x] The corollary reading — the 2^88 zero census as a theorem
  consequence, coverage to O <= 1.541e12 — follows by the same
  one-line arithmetic.
- [ ]
  [[research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join/_index|c_pin_and_join]]
  — pin c to one named hyperbola form (E-form 0.2205 vs N+2-form ~0.11) and
  write the AM-GM join as one auditable statement; the row's whole promotion
  path.
- [ ] The join has had no adversarial pass as one statement; the
  bracket [0.11, 0.22] stands until the pin is ruled.

**Next:**

1. Rule the c pin (a naming ruling plus one-line arithmetic, not new
   mathematics), write the joined statement, and submit it to a
   hostile pass — the door's route end to end.

## Research

Approaches and exploratory work concerning L426 are collected in
[[research/g1_tower/sqrt_recycling_cost_l426/_index|its research collection]].
