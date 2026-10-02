---
name: research/g2_divergence/div/supercritical_count_escape_l581/leads/diagonal_exposure_wall
desc: |
  Lead (wall): the diagonal-exposure species is walled by theorem.
  Statement A (exposure-inertness): past the seed's bitlength the
  diagonal charge is identically zero at every depth, so the
  species' total orbit budget is the constant popcount(n).
  Statement B (Z-floor): anchored cost >= 1 at every deep (d >= 3)
  late anchor, since Z+ = 0 forces 3^{O_a} = -1 mod 2^{d_a} and -1
  is not in <3>. The pinch holds exactly at depth >= 3; the
  unqualified reading is refuted; the wall stands on A alone.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T11:45:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/supercritical_count_escape_l581/leads/diagonal_exposure_wall

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/_index|..]]

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/diagonal_exposure_wall/evidence/_index|evidence/]]: Two legs. The repaired exposure/Z-floor battery: exposure-inertness
at every late anchor and depth, the Z-floor at deep anchors, and
the BW-EXPOSE late-window sweep with zero positive diagonal
charges — the group certificate (-1 not in <3> mod 2^d) computed
constant-memory by reduction mod 8, never by subgroup enumeration.
The pinch scope check: the exact shallow late cells refuting the
unqualified simultaneous-positivity sentence, with the deep
control. Standard library only.

***

**Lead, tier 0 (author-recorded page); negative results that wall a
currency species.** Setting: shortcut map on the plus lane, germ depth
d_a = v_2(x_a + 1); u_a = 3^{-O_a} in Z_2; the anchored predictor
q_a = n + 2^a z_a with z_a = -u_a x_a; the anchored cost Z+[a,b) is
q_a's bit defect against the parity word. The diagonal charge is
defined operationally, on this page: with q_N the length-N
parity-cylinder realizer of the orbit word (q_N = n − 2^N u_N x_N in
Z_2), the exposure sequence is e_N = bit_N(q_N) xor w_N and
Delta+[a,b) = sum_{N=a}^{b-1} e_N. (This durable definition was
missing — the page pointed only at a retired position-aware supplier
design; see the verification record.)

## Statement A — exposure-inertness (the brick)

For every n and every a >= bitlen(n), the diagonal charge of every
window from a is identically zero — at EVERY depth. The exposure
identity is e_N = bit_N(n): all diagonal budget is spent below the
seed's bitlength, and the species' total budget over the whole orbit
is the constant popcount(n).

## Statement B — the Z-floor at deep anchors

For every n, every a >= bitlen(n) with d_a >= 3:
Z+[a, a+d_a) = d_a - popcount(u_a mod 2^{d_a}) >= 1. The descending
run is all-odd of length exactly d_a
([[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] RL1; L334 DL-2), the
predictor agrees with the unit to depth d_a (no carry past a since
n < 2^a), and Z+ = 0 iff 3^{O_a} = -1 mod 2^{d_a}, impossible at
d >= 3 since (Z/2^d)^* = <-1> x <3>. Tight: min Z+ = 1 is attained, so
no depth-proportional floor follows. The hypothesis a >= bitlen(n) is
necessary (the control leg documents failures below it).

## The pinch, correctly scoped

For every n and every a >= bitlen(n) **with d_a >= 3**, A and B hold
simultaneously: the anchored cost over the descending run is >= 1
while the diagonal cost of every window from a is identically zero —
so the transfer implication Z+ > 0 implies Delta+ > 0 is false at
every such cell. The UNQUALIFIED sentence (all late cells, no depth
hypothesis) is REFUTED by exact witnesses — (n, a, d_a, Z+, Delta+) =
(1, 2, 1, 0, 0) and (25, 6, 2, 0, 0), and the shallow late refutation
is generic (thousands of such cells in a small census) — but both
witnesses carry Delta+ = 0 and so witness FOR the wall; the depth-3
scope defect touches no consequence below.

## Consequences (each on Statement A alone)

1. **BW-EXPOSE is a walled route**: it asks for Delta+ >= 1 at
   cofinally late anchors, and Delta+ = 0 there at every depth — its
   only possible proof would require the very theorem it is meant to supply.
2. **BW-FRESH's count mode does not follow from A alone**: a positive
   diagonal charge forces the interval to contain a set bit of n —
   that much A gives — but bounded multiplicity does NOT follow: for
   n = 1 every interval [0, b) has positive charge through the same
   lone set bit, so arbitrarily many intervals can share one anchor.
   The postulated bounded-multiplicity injection needs a separate
   restriction on the allowed interval family (disjointness or the
   like), which neither A nor this page supplies.
3. **Species-level**: any supplier whose currency is the diagonal
   exposure has total budget popcount(n) over the whole orbit and can
   never fund a cofinal floor. A surviving position-aware object needs
   an unbounded currency; B makes Z+ >= 1 per deep late cell, so its
   TOTAL is unbounded exactly on orbits with infinitely many deep
   (d >= 3) late anchors — an inventory statement B does not supply
   (the plus orbit of 1 has no deep cell and total deep-run budget
   zero) — and it is subject to the weight duty recorded on
   [[research/g2_divergence/div/supercritical_count_escape_l581/doors/h2_cap_div/_index|h2_cap_div]]
   (a bounded per-cell currency supplies no leverage on the post-FLOOR
   residual), and the species pair is sign-split — A is sign-blind
   (holds verbatim on 3n-1) while B is plus-only by a proved group
   fact ([[research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/_index|anchored_cost_sign_separation]]).

## What is NOT claimed

No divergence kill; no progress on PF-H2-minus or L528; the separators
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] (tier 0), L261
(tier 0) and
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0) are
untouched and remain the obstacle to be met. Prior art: the y = x + 1 coordinate and
the per-odd-step depth decrement are L334 DL-2 / L265 RL1 / L310 /
L338 F2 on this tree; new here is only the count identity
Z+[a, a+d_a) = d_a - popcount(3^{-O_a} mod 2^{d_a}), its positivity at
depth >= 3, and the exposure-inertness consequences.

## Verification record

Adjudicated **refuted-as-stated** on the report of an independent
fresh-context verification (report commit 2ea1eea7), jointly with
[[research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/_index|anchored_cost_sign_separation]];
this page is repaired to the surviving core. Defects found here:

- the page consumed the diagonal charge without defining it — the
  only durable pointer was a retired supplier design; the operational
  definition (e_N, Delta+) is now stated in the setting;
- BW-FRESH's bounded-multiplicity consequence does not follow from
  Statement A alone (n = 1: every interval [0, b) is positively
  charged through one set bit) — re-scoped above;
- the "unbounded replacement currency" reading of Z+ omitted the
  required infinite deep-anchor inventory (the plus orbit of 1 has
  none) — re-scoped above.

Survives: the exposure identity e_N = bit_N(n) and the popcount(n)
cap under the now-stated operational definition; BW-EXPOSE's wall;
the deep Z-floor, its tightness, and the shallow counterexamples; and
the depth->=3 scoped pinch. Both frozen evidence legs reran
byte-identically for the verifier on a supported interpreter.
