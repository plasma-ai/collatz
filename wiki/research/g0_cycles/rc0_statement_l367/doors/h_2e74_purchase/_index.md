---
name: research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase
desc: |
  Open door: raise the external verification floor from 2^71 to
  2^74 - 1. The claim's dead-test certificate kills R* at 2^74 - 1,
  so this one floor raise retires three targets at once -- the
  k-side singleton {R*} (dead at ratio 4.33), the m-side m = 92
  clearing threshold (L230), and the all-upper subclass through
  m = 98 (L237) -- at roughly half the compute of the recorded
  2^75 - 1 line.
tags: []
sources: []
status: open
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T20:36:21Z
---

# research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase

[[research/g0_cycles/rc0_statement_l367/doors/_index|..]]

***

**The approach.**
[[theory/g0_cycles/L367_rc0_statement/_index|RC-0 clause (C1)]] is the one
external premise:
every element of a residual cycle exceeds the verified convergence
floor. The dead-test criterion ([_proof.md](../../../../../theory/g0_cycles/L367_rc0_statement/_proof.md)
section 4) converts a floor raise into cycle kills: an odd count K
dies at floor V once its diophantine margin delta(K) exceeds
K log2(1 + 1/(3V)). The certificate computed on this claim shows
R* = 72,057,431,991 — the unique live silent-regime odd count at
the current floor — dies at V = 2^74 - 1 with ratio 4.33, and
already at V = 2^72 - 1 with ratio 1.08.

**What one floor raise discharges.** A verified floor at 2^74 - 1
simultaneously (i) retires the k-side singleton {R*}, the sole
certified-live silent-regime odd count at 2^71 (the shortlist's
completeness behind that singleton is carried at recorded standing
on L367's proof, not rebuilt in this tree); (ii) meets the m = 92
clearing threshold of
[[theory/g0_cycles/L230_w92_closing_price/_index|L230's corner-cell closing
map]] (clause (C3) route (a) — the recorded certified threshold lies
in (2^73 - 1, 2^74 - 1]); and (iii) clears the all-upper subclass
through m = 98 by
[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237's exact firing
thresholds]]. The recorded
alternative at 2^75 - 1 reaches the same set at roughly twice the
compute; the 2^74 - 1 floor is the smaller raise that covers all
three.

**Riders on the same floor raise.** The list above is not the whole
of what the raise discharges. In this chapter,
[[theory/g0_cycles/L374_m92_free_kills/_index|L374 certifies every m = 94
spine-window top below the line exactly (X*_j(94) < 2^74 - 1)]], so
the same floor retires the whole m = 94 spine duty its ladder
closures leave open. Across areas,
[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271's
basin-avoidance row form is parametric in a certified basin bound V
throughout]]: its slack-floor row R3 reads 3n + 1 > V * 2^D, it
cites external verification records of exactly this class as its
larger V inputs, and the (C1) semantics pin — falls-below-start
composing to converges-to-1 below the floor — is the reaches-1
reading a certified basin bound needs. The one floor raise therefore
discharges consequences on both sides: the G0 targets above, and
the G2' rows that sharpen with V.

**What it requires.** This is a verified computation (distributed
convergence verification of the class that produced the current
2^71 floor), not new mathematics. It stays open until such a
computation exists in published, semantics-pinned form; the claim's
certificate fixes exactly what the floor raise discharges and at
what margin. The present 2^71 floor is the published coverage below
2^71 recorded on the
[[../library/barina_2025_improved_verification_limit/_index|Barina (2025)
card]]; the
[[../library/barina_2020_convergence_verification/_index|cycles shelf's Barina (2020)
card]] records the class's descent (falls-below-start) semantics for the
earlier report below 2^68 and supplies no 2^71 floor.
