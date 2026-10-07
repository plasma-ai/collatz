---
name: research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor
desc: |
  The +1-side missing floor: prove
  r_min(L, B) >= 2^{eps L} for some width B >= L3/2 (weakest useful
  form: r_min -> infinity, i.e. no positive integer's 3n+1 word
  rides STRIP(B) or any narrower strip forever). Obligations: the
  positivity floor goes vacuous past a horizon, Erdos-Turan/Weyl
  bounds the wrong side, sign-blind floors transport to the capped
  twin, and integers populate +1 strips at the counting rate — the
  floor must read sign data at unbounded germ scales. Open.
tags: []
sources: []
status: open
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T20:57:33Z
---

# research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor

[[research/wall/strips/twin_strip_finiteness_l321/doors/_index|..]]

***

**The target.** Let r_min(L, B) be the least odd x_0 whose
T_+-word survives STRIP(B) to length L. The missing floor is:
there exist B >= L3/2, eps > 0, and L_0 with
r_min(L, B) >= 2^{eps L} for all L >= L_0. The weakest useful form
is r_min(L, B) -> infinity for some width B — equivalently, no
positive integer's 3n+1 word lies in STRIP(B), hence in any narrower
centered strip, forever.
This is the exact bottom-shell content of the near-critical pinch
on the +1 sign:
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] settles the
face on the twin, and this door is everything the face still owes
on +1.

**The obligation inventory.** Four walls stand between the
committed instruments and any positive eps.

1. THE POSITIVITY FLOOR IS VACUOUS. The only committed value floor
   on this face is the ledger's own positivity, which on +1 reads
   x_0 >= 2^{-delta_L} - Lambda_L at an in-strip time L, a bound
   never above 2^B - Lambda_L; since the in-strip increments (each
   >= 2^{-B}/3) put Lambda_L past 2^B once O_L > 3 * 2^{2B}, the
   floor says nothing past L ~ 3 * 2^{2B} L3 + B (at B = 2:
   L ~ 78). The +1 obstruction is literally the sign flip of the
   Lambda stream inside the only floor the ledger owns.
2. ERDOS-TURAN/WEYL BOUNDS THE WRONG SIDE. Fourier decay of the
   strip-residue set over Z/2^L converts, via Erdos-Turan, into
   discrepancy UPPER bounds — statements that short intervals must
   contain strip residues, i.e. r_min(L, B) <= 2^{(1-h)L + o(L)}.
   A floor is an anti-concentration statement near 0, structurally
   outside that machinery.
3. THE SIGN-BLINDNESS BAR. Any floor derived from word counting or
   spread alone would transport verbatim to the twin below its cap
   horizon, where the twin populates strips at the same counting
   rate — contradicting the L321 cap's linear staircase. A true
   floor must read the sign of the additive stream at unbounded
   scales, i.e. unbounded germ data.
4. THE MEASURED EXPONENT DECAYS. The true exponent, measured, is
   eps = 1 - h(B) = 0.74 / 0.25 / 0.146 at B = 1 / 2 / 3, decaying
   toward 1 - H(1/L3) = 0.05004 as the width grows; the full pinch
   face lives at width O(log N), where even the true floor exponent
   sits near 0.05. Calibration: integers populate +1 strips at the
   counting-model rate times a stable constant 1.0-1.3 at every
   measured scale — no extra 2-adic thinning, no enrichment —
   so there is nothing left for spread arguments to extract; the
   floor's content is genuinely arithmetic, not statistical.

**Literature frame.** The rotation-discrepancy terrain of obligation 2 is
shelved: [[../library/kesten_1966_bounded_remainder/kesten_1966_bounded_remainder.pdf|the
symbolic shelf's held Kesten card (the one-dimensional bounded-remainder
characterization)]] and
[[../library/grepstad_lev_2014_bounded_discrepancy_rotation/grepstad_lev_2014_bounded_discrepancy_rotation.pdf|its
held Grepstad-Lev extension to the d-torus]] characterize which address sets
admit uniform drift control under the log2(3)-rotation — reference-only: they
chart the rotation-discrepancy terrain of the obligation, and no leg of this
door consumes them.

**What consuming this door looks like.** An instrument reading
sign-indexed germ data at unbounded scales, measured against the
counting-rate calibration; anything sign-blind is ruled out before it
starts, by obligation 3.
