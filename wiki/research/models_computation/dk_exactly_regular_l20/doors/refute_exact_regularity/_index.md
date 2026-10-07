---
name: research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity
desc: |
  Walled door: the refutation program against exact regularity and
  the exact minimal counts — hunt a semantic mismatch in the
  comparator via complete per-class threshold-straddling sweeps
  (past the exhaustive segment only at k = 18), an independent
  DFA from different comparator semantics, and
  independent minimization with a distinguishability certificate.
  Walled by the exactness of the threshold decomposition
  (_proof.md steps 1-2); every probe agrees with the orbit oracle.
tags: []
sources: []
status: walled
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T21:09:24Z
---

# research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity

[[research/models_computation/dk_exactly_regular_l20/doors/_index|..]]

***

**Walled** (by the claim's own
[_proof](../../../../../theory/models_computation/L20_dk_exactly_regular/_proof.md), steps 1-2: the threshold
decomposition is an equality of sets, so there is no approximation
error for a probe to find).

**The attack design.** Refute "exactly regular / exact minimal
sizes" by finding a semantic mismatch where the construction is
weakest, in three prongs. (i) The comparator regime: LSB-first
comparison against a constant, newest-bit-most-significant, is the
step an implementation most plausibly gets wrong, and exhaustive
verification stops at 2^18 — so sweep EVERY residue class c mod 2^k
at its first members m = 0, 1, 2 and at the members straddling its
threshold N_c, where any off-by-one in N_c, any ceil/floor slip,
any comparator drift must show up; since every M_c is 0 or 1, these
members lie beyond the exhaustive segment only at k = 18 (m >= 1),
while at k = 16 exhaustion to 2^18 already covers them. (ii)
Independent semantics: build a second DFA from a different
comparator formulation (the clamped ceil-halving law
t' = max(0, ceil((t - b)/2)) instead of relation states) and
require both machines to minimize to identical automata. (iii)
Independent minimality: certify the minimal counts by a different
algorithm — build the quotient machine, assert transition and
acceptance consistency, and verify every pair of quotient states
distinguishable by backward fixpoint — with the
complete-DFA-with-dead-state convention pinned by a hand
Myhill-Nerode computation at k = 2 (exactly 5 residual classes).

**Why it is walled.** Every probe of prong (i) agrees with the
direct orbit oracle; prongs (ii) and (iii) reproduce every minimal
count at every even k <= 18. The reason is structural, not
fortunate: _proof.md step 1 is an equivalence (multiply by 2^j and
clear denominators — no rounding), and step 2 is a set equality, so
both comparator semantics implement the same residual structure and
there is no boundary regime where the language and the set can
disagree. The claim's own evidence absorbs prong (i) as a permanent
deterministic leg, adds every class at the deep high-part members
m in {3, 5, 17, 1000} at k = 16 and 18 (beyond both exhaustion and
the sweep), and keeps mutation probes (a bumped threshold, a
comparator demanding strict inequality) proving the sweep would
catch a false machine. Prongs (ii) and (iii) are not retained as
designed; the retained independent routes are the second-route
harness under the claim's evidence/verify/ (a third comparator
semantics with its own Moore minimization) and the 2026-09-18
refutation review, whose grader certified pairwise
distinguishability of the minimized states. This page is not a
verification record; the claim's tier 1 rests on that review.
Reopening this door requires an ingredient outside the
decomposition — none is known.
