---
name: research/wall/wallb/d4_d5/terras_instrument_l205/leads/m5_survival_supply
desc: |-
  Open lead: the infinite_never_descend door's named candidate --
  the exact DP's class refinement -- already stands word-level in
  models_computation, unreferenced from either side: the host's
  D_12 and D_24 are exactly 1 - N5(k)/2^k on L47's cocycle DP, and
  L493 floors f(k) >= c5 (~0.17319 display) all-k, non-increasing,
  so the limit exists. L492's criticality dichotomy is the host's
  one multiplier port renamed. Gaps: the carry boundary correction
  and the infinite-horizon density transfer.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:15:19Z
---

# research/wall/wallb/d4_d5/terras_instrument_l205/leads/m5_survival_supply

[[research/wall/wallb/d4_d5/terras_instrument_l205/leads/_index|..]]

***

**Status: open.**

**Where it points.** The host claim's open
[[research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend/_index|infinite_never_descend
door asks whether {n : T_5^j(n) >= n for all j >= 1} has positive
lower density, and names as its natural candidate the exact DP's
class refinement, whose per-level structure is fully explicit]]. The
exact DP is the host's own value-level descent DP -- the D_k table of
the K1 leg. Its word-level counterpart already stands in
models_computation, and the two chapters compute complementary counts
of the same object: the host's pinned D_12 = 193/256 and
D_24 = 6601963/8388608 at q = 5 are exactly 1 - N_5(k)/2^k for the
never-dip counts N_5(k) of the survival chapter (checked by rebuilding
both DPs from their statements; exact match at both pinned values).
Neither side cites the other.

**What it rests on.**
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47 is the
per-level explicit class structure the door's candidate asks for:
the never-dip count N_m(k) is a two-matrix integer cocycle driven by
the Sturmian word of slope log_m 2, classes mod 2^k biject with
length-k parity words, and the never-dip decay is exactly the
boundary mass g_j(0) shed at jump levels]].
[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493 holds
the floor, at tier 0 on its live page: f(k) = N_5(k)/2^k is
non-increasing and >= c5, an explicit positive rational (display
~0.17319), for every k >= 1 -- so the limit exists and is >= c5;
its verifier's deep-k estimates place the limit near 0.176026]].
[[theory/models_computation/L492_survival_spectral_gap/_index|L492's
criticality dichotomy -- the m = 5 floor mechanism runs on
log_5 2 < 13/30 < 1/2, and provably cannot run at m = 3 (for weights
c > 1 because log_3 2 > 1/2, for 0 < c <= 1 because L498's decay
blocks the certifying gate), with no general "iff" over rigs
claimed -- reads the same multiplier condition as the host's "one
port" sign(L_q - 2) = sign(q - 4), since log_q 2 < 1/2 iff q > 4]].

**The two gaps.** The survival chapter's classes are word-level --
coefficient dip, m^{a_i} versus 2^i -- while the door's set is
value-level. The host's own statement records the favorable
direction at (5, +1): descent of n within j steps requires
q^{o_j} < 2^j (c_w >= 0), so a never-dip word class never
value-descends and the finite-k floor transfers whole -- the
descend-by-k complement has density >= f(k) >= c5 at every k, with
exact equality 1 - D_k = f(k) checked at both pinned values. What
remains is (1) the carry boundary correction: a dipped
class value-descends only past a threshold set by its window carry
(the c_w term, the rho of the models_computation vocabulary), so an
equicontinuity argument run through the class structure must
account for finitely many small never-descending n per dipped
class; and (2) the infinite-horizon transfer: the door's set is the
nested intersection of the never-descend-by-k class unions, and the
monotone per-level limit >= c5 does not by itself give lower
natural density -- exactly the missing exchange the door names.

**What it chains toward.** [[theory/wall/wallb/d4_d5/_index|The d4_d5 door
program tests every candidate against the two-leg verdict, the K1
family leg first: does the mechanism provably fail on the 5x+1
family?]] A positive-density never-descend theorem at q = 5 would
harden that gate: the K1 kill upgrades from "no vanishing-budget
certificate schedule" to a structural obstruction -- a fixed
positive-density set that no proposed divergence-kill instrument
(the G2'/G1 discipline) can decrease -- which any candidate must
break at, not merely fail against.

**Upgrade.** Prove the infinite-horizon transfer on the nested
never-dip class unions at m = 5 -- uniform equicontinuity across k,
the door's own candidate, converting the monotone limit >= c5 into
lower natural density -- together with the
coefficient-dip-to-value-descent carry correction; that lands the
door's statement directly on top of L493's floor. Navigation only:
the neighbors' tiers are read off their live pages, and no standing
moves along these edges.
