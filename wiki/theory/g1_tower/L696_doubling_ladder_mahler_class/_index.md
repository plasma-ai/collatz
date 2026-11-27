---
name: theory/g1_tower/L696_doubling_ladder_mahler_class
desc: |
  L696 (the doubled-pair Mahler class): every constant-gap word
  W_{D,g}=product_m(1^(D2^m)0^g)^2 is aperiodic, H1-TENDING,
  DIV*, strictly sub-critical, and has irrational 2-adic seed by an
  exact one-variable Mahler collapse and L697's degree-one pinch.
  Thus its binary digit support is unbounded.  The g=1 [4/4] proof is
  retained as the first route. Author-recorded tier 0; no claim of
  priority.
tags: []
sources: []
id: L696
statement: |
  THEOREM W (DOUBLED-PAIR MAHLER CLASS). Use the shortcut map
  `T(x)=(3x+1)/2` for odd `x`, `T(x)=x/2` for even `x`, with parity
  recorded before each step. For integers `D,g>=1`, define

      W_{D,g}=product_{m>=0}(1^(D2^m)0^g)(1^(D2^m)0^g).

  Then `W_{D,g}` is aperiodic, satisfies positional H1 in L577's
  eventually-always TENDING form, satisfies L601's DIV*, and lies
  strictly in the digit-forcing bridge's sub-critical region: its
  exact deficit `delta` tends to `+infinity` on every cofinal
  all-one window, so `limsup(-delta)=-infinity`.

  Put `q=(2/3)^D` and

      F_g(x)=sum_{m>=0}4^(gm)x^(2^m),
      H_g(x)=F_g(x^2)+2^g F_g(x^3).

  Exact block telescoping of the L601 seed gives

      H_g(x)=x^2+2^g x^3+4^g H_g(x^2),
      nu(W_{D,g})=-2^(-g)-(1-2^(-g))H_g(q)/q^2.

  Although the two displayed summands can separately have negative
  2-adic valuation, their combined numerator is integral. By L697,
  `H_g(q)` and hence `nu(W_{D,g})` are irrational. Therefore the
  2-adic seed has infinitely many nonzero binary digits; equivalently,
  if `beta(N)` counts its nonzero digits below place `N`, then
  `beta(N)->infinity`.

  CORE FIRST ROUTE. At `g=1`, writing `H=H_1`, the retained auxiliary
  pair

      B=5+4x-6x^2-4x^3-8x^4,
      A=5x^2+14x^3+22x^4

  satisfies `BH-A=32x^9+O(x^10)`. Its exact cleared denominator is
  `3^(11D2^(n-1))`, and `2^18>3^11` gives an independent elementary
  irrationality proof for the core word `W_D=W_{D,1}`. This is the
  recorded first route; L697 is the wider degree-one route used for
  every `g`.

  SCOPE AND HONESTY. This row proves only the displayed constant-gap
  doubled-pair family; it does not prove the universal sub-critical
  statement, does not cover nonconstant gaps, and does not decide the
  concentrated tower word `w*`. The `+1` sign-site is the
  inhomogeneous polynomial `x^2+2^g x^3`; deleting the `+1` rebuilds
  the zero carry and homogeneous equation, and the nonzero remainder
  predicates fail. The ordinary-height bounds use finite rational
  expressions only and never identify a 2-adic series value with its
  real sum. This is an author-recorded tier-0 statement on its own
  chain and makes no novelty or priority assertion. [map: T]
status: proved
tier: 0
depends_on: [L577, L601, L697]
created: 2026-07-31T23:25:09Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L696_doubling_ladder_mahler_class

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L696_doubling_ladder_mahler_class/_proof|_proof]]: Proof of L696: doubled-pair schedule membership, exact one-value
collapse, the retained [4/4] core irrationality route, and the
widening to every constant gap through L697.

[[theory/g1_tower/L696_doubling_ladder_mahler_class/audit|audit]]: Refutation-first author audit of the doubled-pair candidate: the
p-adic/real-value fallacy found and excluded, denominator clearing,
valuation and height legs, H1 quantifiers, sub-criticality, and the
sign-site mutation controls.

[[theory/g1_tower/L696_doubling_ladder_mahler_class/evidence/_index|evidence/]]: Two byte-preserved filed drivers for L696: main.py covers the g=1
spine with sixteen checks; widened.py covers the W_{D,g}, P1 and K
package with thirteen checks. Exact finite support, not a substitute
for the quantified proofs.

***

## Significance

This is the digit-forcing door's bar-meeting family at claim rung: for every
`D,g>=1` it lies on the required sub-critical side while H1 and DIV* hold,
and its 2-adic seed has unbounded digit support. It is disjoint from the
bridge lead's banked super-critical wedge. The companion
[[theory/g1_tower/L698_pair_multiplicity_threshold/_index|L698]] records why two
copies are minimal; it is relevance context rather than a dependency of this
theorem.

The theorem consumes [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
at tier 1 for the H1 anchor dictionary,
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] at tier 0 for the seed and
DIV* vocabulary, and [[theory/g1_tower/L697_degree_one_mahler_pinch/_index|L697]]
at tier 0 for the irrationality pinch. Provisional standing propagates.

## How to verify

The proof is `_proof.md`. From this claim directory, run both preserved legs:

```sh
python evidence/main.py evidence/output/report.json
python evidence/widened.py evidence/output/widened_report.json
```

The drivers check exact identities and finite parameter grids; the quantified
theorem rests on the proof.

## Current standing

**Candidate proof awaiting adversarial audit**, author-recorded at tier 0 on
the digit-forcing door's own chain. The two drivers are preserved
byte-for-byte from the filed lead. This page makes no claim of priority.
Prior-art relations for the whole W/P1/K/NT package are recorded in
[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]]'s prior-art
section; for this row's word-to-seed half the nearest located art computes
suggestive examples without proof (Lopez-Stoll, Integers 9 (2009)), and no
published proven instance of an explicit aperiodic parity word with
irrational 2-adic seed is located.

## Known consumers

- [[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/_index|The
  digit-forcing door]] — the forcing horn of its fixed bar, at this row's live
  tier.
- [[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]] — the positive
  instance showing that finite Mahler grammar collapse occurs on a genuine
  sub-critical H1-and-DIV* family.

## Roadmap

- [x] Statement, proof, and preserved evidence promoted from the door ladder.
- [ ] Independent fresh-context verification of the full W/P1/K/NT package.
- [ ] Decide the unrelated `w*` grammar-collapse instance; this row supplies
  no answer.

**Next:**

1. Audit the exact denominator exponents and real/2-adic place separation in
   the staged batch pass.
2. Consume the result externally only at the tier returned by that pass.
