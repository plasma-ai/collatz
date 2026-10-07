---
name: research/spine_potential/schema_v1_impossibility_l27/doors/statement_scope
desc: |
  Refutation approach to L27: read the claim as overstated -- an
  emptiness assertion for n^alpha at every alpha proved only at
  alpha = 1. Walled by the two-part statement of record and by the
  every-member forcing under the generalized reading.
tags: []
sources: []
status: walled
created: 2026-07-23T12:35:00Z
updated: 2026-10-07T21:12:35Z
---

# research/spine_potential/schema_v1_impossibility_l27/doors/statement_scope

[[research/spine_potential/schema_v1_impossibility_l27/doors/_index|..]]

***

**The approach.** Attack the statement rather than the proof: a one-line
reading "no certificate exists for Phi = n^alpha * gamma(n mod 2^tau)"
promises emptiness for every alpha, while the certificate schema of
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] pins its
potential to the alpha = 1 form -- so the claim might assert more than
part (ii) proves, and an alpha-adapted certificate might exist for some
alpha != 1.

The wall is two bricks, one of them the statement itself. First,
the statement of record is the explicit two-part scope: (i) is the
pointwise theorem for every alpha > 0 and (ii) is emptiness exactly at
alpha = 1, the only alpha at which "schema-v1 certificate for
n^alpha * gamma" has content, because L26's (C4) is stated for the
alpha = 1 potential. There is no gap between what is claimed and what is
proved. Second, even under a generalized reading -- an alpha-adapted
(C4) comparing Phi at the window's endpoints for arbitrary alpha --
emptiness still follows from part (i) plus the same forcing: every
member of the pinned all-ones class has first-L valuations all ones and
both gauge factors equal (t >= d >= tau and t - L >= d - L >= tau hold
at EVERY member, not just deep ones), so the obligation fails at every
member for every alpha > 0, and no threshold rescues the class. The
generalized reading makes the theorem stronger, not weaker. Honest
judgment: this wall is definitional bookkeeping backed by a genuine
proof step, not a fragile convention -- but any future restatement of
L27 that collapses the two parts back into one line reopens this door
immediately.

**Machine leg.** L27's `evidence/main.py` (scope leg) checks the generalized
reading directly: at several rational alphas including alpha < 1 and
alpha > 1, the alpha-adapted obligation fails at every sampled member of
the all-ones classes -- shallow members included -- with the gauge
factors verified equal by exact arithmetic.
