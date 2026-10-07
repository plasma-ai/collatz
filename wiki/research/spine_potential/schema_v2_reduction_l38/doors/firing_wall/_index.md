---
name: research/spine_potential/schema_v2_reduction_l38/doors/firing_wall
desc: |
  Door (open): discharge the firing obligation (O1) for some
  concrete symbol-reading rule and partition -- the localized
  arithmetic wall of the schema-v2 reduction. Congruence-based
  give-back discharges are killed within the finite-residue fragment
  (L39) and the parametric give-back case is closed at the capstone
  (L62); L39 also kills prefix-density discharges for the give-back
  rule in that fragment, conditionally on L31; genuinely new
  arithmetic remains open.
tags: []
sources: []
status: open
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T22:36:03Z
---

# research/spine_potential/schema_v2_reduction_l38/doors/firing_wall

[[research/spine_potential/schema_v2_reduction_l38/doors/_index|..]]

***

**The question.** The reduction
([[theory/spine_potential/L38_schema_v2_reduction/_proof|L38's _proof.md]])
converts the conjecture
into producing one valid certificate, and localizes all unbounded
arithmetic into (O1): prove that a symbol-reading stopping rule fires
from every point of every class of the real Syracuse orbit. (O2) and
(O3) are finite exact-arithmetic checks per instantiation. Is there a
rule-and-partition pair whose (O1) is provable?

**State of the openings.** The known candidate routes, and what
stands against each:

- *Give-back rules on residue classes.* The natural first candidate
  -- stop at the first t = 1 iterate reached by a block with
  v >= 2 -- cannot have its (O1) discharged by congruence arguments
  within the finite-residue fragment of (K):
  [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]'s
  negative-cycle
  shadows force arbitrarily deep positive residue classes on which
  the rule provably does not fire for the class-determined depth.
  The kill is scoped exactly: it applies to finitely many residue
  classes, not to parametric families.
- *Give-back rules on parametric families.* Closed at the capstone:
  [[theory/spine_potential/L62_t_gauge_capstone/_index|L62]]'s case (I.b)
  disposes of every memoryless global rule, give-back included, over
  any admitted partition scope including parametric families, and of
  any global rule whose family-side firing data is uniform in the
  parameter. What survives of the family direction is the capstone's
  two residual gaps -- class-adaptive rules over unbounded parametric
  families, and history-reading rules against per-member-bounded
  families, the latter genuine by the convention settlement (L38's
  _proof.md Remark 4) -- owned by L62's ledger, not this door.
- *Density-floor discharges.* For the give-back rule within the
  finite-residue fragment, L39 also kills discharges by prefix-density
  input, but that half of its kill is conditional on L31 and inherits
  its standing: both shadow cycles' block densities lie inside L31's
  divergence window, so no density floor excludes the shadow prefixes.
  The density envelope is an import, not a route this claim can close.
- *New arithmetic.* A discharge that reads neither congruences nor
  density -- for instance, exact-covering systems over symbol space,
  or transcendence-flavored input on the orbit's 2-adic expansion --
  is not excluded by anything in this area. No candidate has been
  written down that survives contact with the L37 partition fact
  (every recharge transition (v >= 2, t' >= 1) is realized on a full
  residue class, so a rule must fire through recharges, not around
  them).

**Why this door is the claim's frontier.** The reduction is proved;
this door is not a defect in it but the exact interface the schema
hands the rest of the route: L62 walks the certificate space from the
other side (no certificate exists in the scopes it covers), and the
gap between L62's kill scopes and this door's open routes is where
the mathematical action stands.
