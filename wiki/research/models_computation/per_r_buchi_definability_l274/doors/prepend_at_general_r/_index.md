---
name: research/models_computation/per_r_buchi_definability_l274/doors/prepend_at_general_r
desc: |
  OPEN, owned elsewhere: PREPEND(r) at general r — Real_{r+1}^c =
  Phi(Real_r^c) cap {X == c rho mod 3^(r+1)} for all r, with
  Phi(L) = {(2^k X, 3^r + 2^k rho) : k >= 1} — is a named
  conjecture routed to the area holding the r >= 7 residual. The
  r <= 4 instances (8/8, both signs) are machine-proved language
  equalities on this row; the derivation sketch is essentially a
  complete general-r proof, so the conjecture is low-risk.
tags: []
sources: []
status: open
created: 2026-07-23T17:54:11Z
updated: 2026-10-07T21:10:46Z
---

# research/models_computation/per_r_buchi_definability_l274/doors/prepend_at_general_r

[[research/models_computation/per_r_buchi_definability_l274/doors/_index|..]]

***

**Status: open — a named conjecture owned by another area; the
instances are proved here.**

**Conjecture PREPEND(r), all r >= 1, both signs.** With
Phi(L) := {(2^k X, 3^r + 2^k rho) : (X, rho) in L, k >= 1} (a
fixed synchronized construction — same-shift pair closure plus
addition of the constant 3^r on the rho track):
Real_{r+1}^c = Phi(Real_r^c) INTERSECT {X == c rho (mod 3^(r+1))}.

What
[[theory/models_computation/L274_per_r_buchi_definability/_index|L274]]
proves: the r = 1, 2, 3 and r = 4 -> 5 instances, both signs —
8/8 exact automaton-level language equalities, decided by complete
product reachability with no length caps or sampling; the
minimized sides are isomorphic canonical automata, 547 / 544
states at the r = 4 -> 5 probe (_proof.md sec. 8). The general-r
derivation sketch on the proof page (prepending at the v_0 end;
the new backward step's integrality is exactly the level-0
congruence lift mod 3^(r+1)) is essentially a complete proof as
mathematics — the conjecture status is scope conservatism, since
general-r uniformity statements belong to the area holding the
r >= 7 residual, not to this row. The transported picture:
uniformity lives at the CONSTRUCTION level (one functor, one
sentence template) while the moduli 3^r and minimized state counts
(5/13/46/158/547, ratios drifting toward ~3.46; no asymptotic law
claimed) grow without bound.

Companion instance data on this row: the trailing-one ladder
shadow tau(X, rho) = (2X, 3 rho + X) has
tau(Real_r^-) SUBSET Real_{r+1}^- at r = 1..4 by complete
emptiness (the inclusion also has a one-line proof: appending the
tail letter 1 at c = -1 sends (X, rho) to (2X, 3 rho + X)). The
fixture figures that follow are data recorded from claims owned
elsewhere, not carried by L274's evidence:
tau maps every fixture mu-witness (43 classes, r <= 3)
to a realized partner-class pair; minima equality holds on exactly
the 14 of 41 in-cap partners whose class minimum is inherited —
the image value 3 mu + 2^E is always realized in the partner
class, so equality holds iff no new word undercuts it. (This
14/41 is a statistic on image cells, not to be conflated with
superficially similar counts on other cell sets elsewhere in the
corpus.)

**Reopening/closure path:** whoever owns the general-r mint
formalizes the sketch; nothing further is needed from this claim.
A proof of PREPEND(r) would make the per-r automata family
inductively generated from Real_1^c by one fixed operation.
