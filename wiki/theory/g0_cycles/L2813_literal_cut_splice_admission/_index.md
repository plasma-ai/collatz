---
name: theory/g0_cycles/L2813_literal_cut_splice_admission
desc: "Complete endpoint divisibility, literal phases and decorated inverses for cuts and reordered source arcs."
tags: []
sources: []
id: L2813
statement: |
  Let X be one odd integer cycle with literal rows mX_i+d=2^e_i X_(i+1),
  where m>=3 and d are odd and every e_i>=1. A nonempty arc u from x to y of
  length l and total a closes at z=x+2^a(y-x)/(2^a-m^l); its whole
  target cycle is integer exactly when 2^a-m^l divides y-x. For any
  nonempty ordered list of nonempty source arcs u_t:i_t->j_t, with total length L, total
  exponent B and cumulative L_t,B_t, put i_(q+1)=i_1 and
  R=sum_t m^(L-L_t)2^B_t(X_j_t-X_i_(t+1)). Its concatenation closes at
  z=X_i_1+R/(2^B-m^L) and is integer exactly when 2^B-m^L divides R.
  Target phases have sign(d/(2^B-m^L)). The full source word and phase
  decoration give an exact inverse. A nonconstant positive admitted
  target with L less than the original primitive source period lowers
  that period; no availability of such a target is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:37:04Z
---

# theory/g0_cycles/L2813_literal_cut_splice_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2813_literal_cut_splice_admission/_proof|_proof]]: Literal endpoint and seam identities with full integer cancellation and primitive-period guards.

***

**Standing.** Author-recorded proof, tier 0, with exact finite controls.
No independent review or Lean warrant. The
[proof](_proof.md) uses the actual endpoints of one integer source orbit,
not only a symbolic itinerary or a rational fixed point.

The [[research/g0_cycles/nonaffine_words/cut_batches/evidence/_index|finite evidence]]
checks cuts, two-arc splices and arbitrary reordered submultisets on the
retained signed, multiplier-five and changed-forcing controls. In particular
the source (1^12,2,3,7) at forcing 13*186793 has the positive proper-cut
target 186793*(227,347,527,797,601). Its normalized conductor is 13, not 1.

## Roadmap

The stated admission and inverse identities are proved at author standing.
The [[research/g0_cycles/nonaffine_words/cut_batches/_index|ordinary-source sketch]]
still needs a nonconstant positive target satisfying full admission.
