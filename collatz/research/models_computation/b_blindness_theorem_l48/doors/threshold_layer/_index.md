---
name: research/models_computation/b_blindness_theorem_l48/doors/threshold_layer
desc: |
  Dormant door: the sign-consuming layer. The additive constant
  lives in the prefix remainder rho and the descent thresholds
  built from it, not in the survival structure; any convergence
  argument that consumes survival data must inject b there and say
  where. Holds the hidden-sign audit design a verifier runs against
  claims wearing the b-blind tag.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/b_blindness_theorem_l48/doors/threshold_layer

[[research/models_computation/b_blindness_theorem_l48/doors/_index|..]]

***

**Dormant** (the layer boundary is a theorem on the claim
page; the audit program below has no current target).

**The layer map.** Survival data (words, excesses, counts) is
b-blind by clause (i). The first place the sign genuinely enters is
the prefix remainder rho_p (recursion
rho_{i+1} = m^{v_i} rho_i + v_i b 2^i) and the descent thresholds
built from it
([[theory/models_computation/L20_dk_exactly_regular/_index|L20]]): for
b = -1, rho_p <= 0 makes
every threshold vacuous -- dip implies descent is a theorem there --
while for b = +1 the thresholds are live and carry the entire
difficulty. Any future claim that upgrades survival structure into a
convergence statement must consume threshold data, and its proof
must point at the exact step where b enters.

**The hidden-sign audit** (the design an adversarial verifier runs
against any claim wearing the b-blind reading): (1) list every
object the proof consumes; (2) for each, decide from its definition
whether b occurs -- syntactically, not by testing values; (3) if the
claim's conclusion mentions convergence, divergence, or orbit
reachability for a specific sign, find the consuming step or reject
the tag; (4) as a semantic control, re-run the claim's machine legs
with the sign flipped and require identical survival-layer numbers.
Step (4) is realized for this page's own objects by the evidence's
four-rig set construction. It also has a standalone form one area
over: [[theory/wall/wallb/excursion/L333_consumption_battery/_index|the
wall's consumption battery runs exactly this control as its
invariance harness -- the conclusion objects compared for equality
at both signs -- paired with a flip harness and planted cross-fed
controls that catch a failing detector]]; an audit charged against a
b-blind-tagged claim can feed the claim's reads through those
harnesses at finite window as its semantic leg.

**Why the door stays on this page.** The claim page binds the label
discipline for the cluster; this door is where the discipline's
enforcement procedure lives, so that a verifier charged against any
downstream b-blind claim finds the audit next to the theorem that
justifies it.
