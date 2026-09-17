---
name: theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify
desc: |
  Adopted keeper legs from the fresh-context whole-row Gate B
  verification of L248: the weak slope cone re-derived as polynomial
  identities in c with its own exact power-comparison schedule, the
  power-of-2 scoping and fence-free c < 1 kill rebuilt forward from
  the displayed sufficiency, and the A'' corridor plus pinned text
  fences checked against the frozen bytes. Exit 0 = all legs green.
tags: []
sources: []
created: 2026-07-27T23:30:17Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/_index|..]]

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/l247lib.py|l247lib.py]]: ...

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/l248_corridor_text.py|l248_corridor_text.py]]: ...

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/l248_pow2_scoping.py|l248_pow2_scoping.py]]: ...

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/l248_slope_cone.py|l248_slope_cone.py]]: ...

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/l248lib.py|l248lib.py]]: ...

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/run_all.sh|run_all.sh]]: ...

***

**Provenance.** The legs and both shared cores are adopted byte-for-byte from
the isolated fresh-context verify channel
`presail.collatz.wallb.verify_l247_l248`, commissioned to refute the whole
displayed L248 row frozen at pin
`516e138917a80a8d9eecd321dd40236f87efafa1`, reading committed bytes only
(`git archive` from the pin, never a working tree). Only the runner is new: it
names the three verifier legs at this corpus home. `l247lib.py` is the shared
arithmetic core the L248 legs import; it carries no L248 check of its own.
Revision `516e138917a80a8d9eecd321dd40236f87efafa1` is not in the repository's
history. The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject/`: `_index.md.txt`, `_proof.md.txt`,
`doors__index.md.txt`, `doors_correction_corridor__index.md.txt`,
`evidence__index.md.txt`, `evidence_main.py.txt`, `leads__index.md.txt`,
`leads_chain_supply_entropy_budget__index.md.txt`,
`leads_chain_supply_entropy_budget_evidence__index.md.txt` and
`leads_chain_supply_entropy_budget_evidence_main.py.txt`, each mapped to its
original path in `provenance.json` there; `l248_corridor_text.py` reads the
first two and `evidence_main.py.txt` from that directory.

**Disposition.** The whole-statement verdict is **refutation-failed** and the
commissioning manager graded the report contract-complete. Clause (e) is filed
dual for tier-0 L200 and L558, L196 is classified attributive and
non-load-bearing on this row, L559 is clean at tier 1, and L247 passes in
batch — so the grade removes the obsolete `standing: stale` marker and the row
stays at **tier 0**. These legs warrant no promotion.

**Why this is a second route.** The author evidence computes schedules by a
closed-form exponent recursion, builds the committed power-of-2 chains by a
backward minimal-start recursion, and works only at rational c. Every leg here
computes each window by exact integer power comparison (k is the unique k with
2^(qk) <= x^p), hops by direct big-integer T-iteration on materialized members,
and reconstructs the committed chains FORWARD from the displayed sufficiency
s_1 >= H/(1-c)^r. It reaches c values the author's rational recursion cannot
express, including exact quadratic irrationals via `isqrt` floors, and derives
the weak cone as polynomial identities in c rather than at sampled c.
Agreement of the two routes on the four committed start exponents
(61*2^20, 61*2^40, 61*3^20, 61*3^40 exactly) is itself attack evidence.

**Running it.** From the repository root:

```sh
bash collatz/theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/verify/run_all.sh
```

Verdict arithmetic is integer or `Fraction` only; no float touches a verdict
path. Exit 0 means the keeper legs passed. It does not prove H_Fa, which the
statement's c = 1 quadrant explicitly displays as a hypothesis, and it closes
nothing in the A'' correction corridor, which the statement prices as open.
