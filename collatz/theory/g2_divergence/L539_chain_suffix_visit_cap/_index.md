---
name: theory/g2_divergence/L539_chain_suffix_visit_cap
desc: |
  L539 (the chain-suffix visit cap): on its exact L330/L341(vi)
  import cone, the source registry's chain probe caps the
  short-gap spray channel by 2^{0.9501j+o(j)}, proves that an
  O(j)-strength cross-run counting transplant is impossible, and
  records summable weighted mass on every remaining window class.
  Map: T / Syracuse odd points.
tags: []
sources: []
id: L539
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, and write the odd points of a T-orbit in Syracuse form
  x -> (3x+1)/2^v, v = v_2(3x+1).  Use the dyadic blocks, runs,
  run mass, and corridor-window vocabulary of L330 and L341.
  Registry row L390, quoted here at its recorded standing, proves
  on the exact import cone consisting of L330(a)'s run-mass
  identity and L341(vi)'s Corollary T3a that: (a) the chain-suffix
  visit count in the short-gap spray channel at level j is at most
  2^{0.9501j+o(j)}; (b) an O(j)-strength cross-run counting
  transplant is impossible -- any contraction won at the chain
  door is necessarily weaker than the in-run law; and (c) every
  other window class carries summable weighted mass in the
  corridor-window weighting consumed by L565's closing chain.
  Clause (c) is precisely the registry-row corollary quoted and
  consumed in L565, not a strengthening of that consumer.
  [map: T; odd points in Syracuse form; blocks, runs, and
  corridor windows per L330/L341]
status: proved
tier: 0
depends_on:
  - L330
  - L341
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L539_chain_suffix_visit_cap

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L539_chain_suffix_visit_cap/evidence/_index|evidence/]]: Exact checks for L539's displayed exponent gap and the
geometrically dominated O(j)-charged dyadic series conditional
on the quoted registry cap. Exit 0 means these arithmetic checks
passed; it does not re-prove registry row L390.

***

**Significance.** The claim files the chain component used by
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]].  It is the
window-to-run bridge: the short-gap spray count is subcritical in the block
index, while the remaining window classes are recorded as carrying summable
weighted mass.  The exact import cone is deliberately small -- the run-mass
identity of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) and
Corollary T3a of
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]](vi).  Nothing else
is silently imported.

**Clause-level reconciliation.** L565 consumes this live tier-0
filing of source registry row L390 as a financing input. Clause (c) above is
the same corollary L565 names in its closing chain; it is carried as the filed
source-provenance input, not as a new consequence of L565.  The exponent and cross-run no-go do not occur in any
other filed claim.

**Sign-site.** The \(+1\) enters through L341(i)'s exact return-gap pin
\(2^{E+1}>3^g\), the congruence pinch underneath Corollary T3a and hence the
chain probe's import cone.  The strict exponent gap \(1-0.9501=0.0499\) is
downstream of that \(+1\)-bearing pin.  The evidence leg checks only the
arithmetic consequence of having this gap; it does not pretend that a
sign-blind summability calculation proves the visit cap.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter places the
claim beside the KS-mass consumer whose window-to-run closing chain cites
registry row L390]].

**Standing and provenance.** Recorded by its author; tier 0.  The statement is
relocated from registry row L390 as quoted on the in-tree
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door and in L565.  Those pages themselves quote the source registry at
recorded standing; no proof of L390 was imported, so in this tree the claim's
warrant lives OUTSIDE the tree.  L330 stands at tier 1 and L341 at tier 0;
provisional standing therefore propagates even before the external-warrant
limitation is considered.

**How to verify.** Compare clauses (a)--(c) against the recorded-frontier
paragraph of the `spray_chain_pinning` door and L565's FINANCING/CLOSING CHAIN
clauses.  Then run `python3 evidence/main.py --quick`.  It verifies exactly
that \(9501/10000<1\), fixes an explicit half-margin for the \(o(j)\) term, and
groups the resulting \(O(j)2^{-499j/20000}\) majorant into a rational geometric
series.  This is a check of the displayed arithmetic conditional on the
registry cap, not a verification of the registry theorem.

**What this claim does NOT assert.** No proof of the \(o(j)\) estimate is
present here.  No uniform bound is assigned to its hidden threshold or
sublinear term.  The cross-run clause is an impossibility result for the
quoted \(O(j)\)-strength transplant, not a wall against every coherent
multi-run mechanism.  No financing row other than L390 is refiled here, and
no part of kill(CARRY) is touched.

## Roadmap

- [x] The three L390 clauses, their exact import cone, the L565 recovery, and
  the sign-site are stated without importing an external warrant.
- [ ] Independent fresh-context adversarial verification of registry row L390
  remains open; tier 0 is the only standing warranted by this tree.

**Next:**

1. Reconstruct the chain-suffix proof in-tree, with the quantifiers on the
   \(o(j)\) term and every window class made explicit.
2. Audit that reconstruction against L341(vi)'s provisional analytic clause
   before any consumer spends the cap as more than recorded standing.
