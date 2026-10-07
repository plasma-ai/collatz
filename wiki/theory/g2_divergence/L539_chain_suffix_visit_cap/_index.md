---
name: theory/g2_divergence/L539_chain_suffix_visit_cap
desc: |
  L539 (the chain-suffix visit cap): on its exact L330/L341(vi)
  import cone, the recorded chain probe caps the short-gap spray
  channel by 2^{0.9501j+o(j)}, records that an O(j)-strength
  cross-run counting transplant is impossible, and records
  summable weighted mass on every remaining window class.
  Open; no proof of any clause in this tree. Map: T / Syracuse
  odd points.
tags: []
sources: []
id: L539
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, and write the odd points of a T-orbit in Syracuse form
  x -> (3x+1)/2^v, v = v_2(3x+1).  Use the dyadic blocks, runs,
  run mass, and corridor-window vocabulary of L330 and L341.
  The chain-suffix visit cap, quoted here at author-recorded
  standing, gives on the exact import cone consisting of L330(a)'s
  run-mass identity and L341(vi)'s Corollary T3a that: (a) the
  chain-suffix visit count in the short-gap spray channel at level
  j is at most 2^{0.9501j+o(j)}; (b) an O(j)-strength cross-run
  counting transplant is impossible -- any contraction won at the
  chain door is necessarily weaker than the in-run law; and (c)
  every other window class carries summable weighted mass in the
  corridor-window weighting of the closing chain in L565's
  superseded statement. Clause (c) is precisely the corollary that
  superseded statement quoted, not a strengthening of it.
  [map: T; odd points in Syracuse form; blocks, runs, and
  corridor windows per L330/L341]
status: open
depends_on:
  - L330
  - L341
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:11:43Z
---

# theory/g2_divergence/L539_chain_suffix_visit_cap

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L539_chain_suffix_visit_cap/evidence/_index|evidence/]]: Exact checks for L539's displayed exponent gap and the
geometrically dominated O(j)-charged dyadic series conditional
on the relocated cap. Exit 0 means these arithmetic checks
passed; it does not re-prove the cap L539 states at recorded
standing.

***

**Significance.** The claim files the chain component that the superseded
statement of
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]] used;
L565's re-scoped conditional statement consumes none of the financing caps.
It is the window-to-run bridge: the short-gap spray count is subcritical in
the block index, while the remaining window classes are recorded as carrying
summable weighted mass.  The exact import cone is deliberately small -- the run-mass
identity of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) and
Corollary T3a of
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]](vi).  Nothing else
is silently imported.

**Clause-level reconciliation.** L565's superseded unconditional statement
consumed this filing of the chain-suffix visit cap, an open row quoted with
no proof in this tree, as a financing input; the batch verification report that refuted it (L565's
`evidence/verify/report.md`) records that L539(c) merely quotes the
every-other-window-class conclusion (defect G1), and the re-scoped L565
consumes none of L536--L539.  Clause (c) above is the same corollary that
superseded statement named in its closing chain; it is carried as the filed
quoted input, not as a new consequence of L565.  The exponent and cross-run
no-go do not occur in any other filed claim.

**Sign-site.** The \(+1\) enters through L341(i)'s exact return-gap pin
\(2^{E+1}>3^g\), the congruence pinch underneath Corollary T3a and hence the
chain probe's import cone.  The strict exponent gap \(1-0.9501=0.0499\) is
downstream of that \(+1\)-bearing pin.  The evidence leg checks only the
arithmetic consequence of having this gap; it does not pretend that a
sign-blind summability calculation proves the visit cap.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter places the
claim beside the KS-mass consumer whose superseded window-to-run closing
chain cited the chain-suffix visit cap]].

**Standing and provenance.** Open: on 2026-10-07 the row was set to open,
because the tree holds its statement and no proof of any of its clauses;
the import cone does not supply one, L341(vi) itself being an analytic
clause recorded at source standing and not re-derived in-tree.  What the
tree does verify is recorded without inflating it: `evidence/main.py`
certifies the exponent margin \(1-9501/10000=499/10000\) and the grouped
geometric majorant of the \(O(j)\)-charged series, both conditional on
the quoted cap; neither is a clause of the statement.  Clauses (a)
and (b) are quoted from the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door, which records the cap at author-recorded standing, and clause (c)
from L565's superseded statement as its verification report restates it; no
proof of the cap is filed in this repository.  L330 stands at tier 1 and
L341 at tier 0.  The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification.  On 2026-10-07 the statement's glosses on L565 were
corrected to name L565's superseded statement, since the re-scoped L565
consumes no financing cap; clauses (a)--(c) are unchanged.

**How to verify.** Compare clauses (a)--(c) against the recorded-frontier
paragraph of the `spray_chain_pinning` door and the restatement of L565's
superseded statement in L565's `evidence/verify/report.md` ("Subject 1
(L565) — restatement").  Then run `python3 evidence/main.py --quick`.  It
verifies exactly that \(9501/10000<1\), fixes an explicit half-margin for the \(o(j)\) term, and
groups the resulting \(O(j)2^{-499j/20000}\) majorant into a rational geometric
series.  This is a check of the displayed arithmetic conditional on the
quoted cap, not a verification of the cap itself.

**What this claim does NOT assert.** No proof of the \(o(j)\) estimate is
present here.  No uniform bound is assigned to its hidden threshold or
sublinear term.  The cross-run clause is an impossibility result for the
quoted \(O(j)\)-strength transplant, not a wall against every coherent
multi-run mechanism.  No financing input other than the chain-suffix visit
cap is filed here, and no part of kill(CARRY) is touched.

## Roadmap

- [x] The cap's three clauses, their exact import cone, the L565 recovery, and
  the sign-site are stated without claiming a proof this repository lacks.
- [ ] Clauses (a)--(c) are open: no proof of the visit cap, the cross-run
  impossibility or the window-class summability is filed in this repository.

**Next:**

1. Reconstruct the chain-suffix proof in-tree, with the quantifiers on the
   \(o(j)\) term and every window class made explicit.
2. Audit that reconstruction against L341(vi)'s provisional analytic clause
   before any consumer spends the cap as more than author-recorded standing.
